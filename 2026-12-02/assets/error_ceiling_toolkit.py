#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
error_ceiling_toolkit.py
========================
预测任务的「误差上限（不可约误差 / 贝叶斯误差）」与「可信度」的可运行工具箱。

对应报告：2026-12-02/00-prediction-error-ceiling-credibility.md
依赖：仅标准库（numpy / sklearn / lightgbm 都不需要）。

内容
----
  1. 分类：Cover-Hart 1NN 下界（贝叶斯误差估计）+ 标签噪声率闭式修正
  2. 回归：1NN 残差均方 -> 条件方差 E[Var(y|x)] 的估计（可乘一致性修正）
  3. 学习曲线幂律外推：E[n] = c + a n^{-b}
  4. 重复观测（同键组）方差 -> 条件方差的最直接估计
  5. Conformal 保形预测区间（split conformal，含覆盖率自检）
  6. 自适应 conformal（ACI，Gibbs & Candès 2021）：分布漂移下的在线区间
  7. 删失/选择偏差：Heckman 两步法与 IPW 的示意实现
  8. 时间漂移检测：CUSUM 与「训练截止日 -> 误差」曲线
  9. 综合演示：用合成数据把上面全部串起来，输出一份可直接抄进报告的文本

运行
----
    python3 error_ceiling_toolkit.py            # 完整演示
    python3 error_ceiling_toolkit.py --quick     # 小样本快速演示

所有函数都可被 import 后直接用在真实数据上；docstring 里给出输入输出契约。
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Sequence, Tuple


# ============================================================================
# 0. 基础工具
# ============================================================================

def _mean(xs: Sequence[float]) -> float:
    return sum(xs) / len(xs) if xs else float("nan")


def _var(xs: Sequence[float]) -> float:
    """无偏样本方差（n-1）。"""
    n = len(xs)
    if n < 2:
        return float("nan")
    m = _mean(xs)
    return sum((x - m) ** 2 for x in xs) / (n - 1)


def _quantile(xs: Sequence[float], q: float) -> float:
    """线性插值分位数（与 numpy.percentile 默认一致）。"""
    if not xs:
        return float("nan")
    s = sorted(xs)
    if len(s) == 1:
        return s[0]
    pos = (len(s) - 1) * q
    lo = math.floor(pos)
    hi = math.ceil(pos)
    if lo == hi:
        return s[lo]
    return s[lo] + (s[hi] - s[lo]) * (pos - lo)


def _dist(a: Sequence[float], b: Sequence[float], metric: str = "euclidean") -> float:
    if metric == "euclidean":
        return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))
    if metric == "manhattan":
        return sum(abs(x - y) for x, y in zip(a, b))
    raise ValueError(metric)


# ============================================================================
# 1. 分类：Cover-Hart 1NN 下界 + 标签噪声率修正
# ============================================================================

@dataclass
class BayesErrorEstimate:
    r1nn: float            # 1NN 在留出集上的错误率
    stderr: float          # 二项标准误
    lower: float           # Cover-Hart 下界
    upper: Optional[float] # 若给出噪声率，给出闭式上界；否则 None
    noise_rate: Optional[float]
    C: int


def cover_hart_lower(r1: float, C: int) -> float:
    """Cover & Hart (1967) 的 1NN 下界：

        R* >= R1 / (1 + sqrt(1 - C * R1 / (C - 1)))

    当 R1 <= (C-1)/C 时有定义；R1 越接近 1/C 越好用（高质量特征上）。"""
    if C < 2:
        raise ValueError("C 必须 >= 2")
    denom_sq = 1.0 - C * r1 / (C - 1)
    if denom_sq < 0:  # R1 过大（>= (C-1)/C），下界退化
        return 0.0
    return r1 / (1.0 + math.sqrt(denom_sq))


def bayes_error_upper_from_noise(r1: float, noise_rate: float, C: int) -> float:
    """均匀（对称）标签噪声 ρ 下的闭式修正（Renggli et al. 2020, Lemma 2.1 反解）：

        R*_{Y_ρ} = R*_Y + ρ (1 - 1/C - R*_Y)
        =>  R*_Y  = (R*_{Y_ρ} - ρ (1 - 1/C)) / (1 - ρ)

    其中 R*_{Y_ρ} 用 1NN 下界近似替代，得到「去噪后」的真实误差估计（上界性质见报告 §4.3）。"""
    if not (0.0 <= noise_rate < 1.0):
        raise ValueError("noise_rate 必须在 [0,1) 内")
    num = r1 - noise_rate * (1.0 - 1.0 / C)
    return max(0.0, num / (1.0 - noise_rate))


def estimate_bayes_error(
    X_train: Sequence[Sequence[float]],
    y_train: Sequence[int],
    X_eval: Sequence[Sequence[float]],
    y_eval: Sequence[int],
    C: int,
    metric: str = "euclidean",
    noise_rate: Optional[float] = None,
) -> BayesErrorEstimate:
    """用 1NN 在 *独立* 评估集上的错误率估计贝叶斯误差。

    - 评估集必须与训练集独立（否则 1NN 错误率偏低，下界会失效）。
    - noise_rate：同一批评估样本的标签噪声率估计（人工抽检或 cleanlab 估计），
      若给出则额外返回闭式上界（更适合「报告误差上限」）。
    """
    assert len(X_eval) == len(y_eval)
    errs = []
    for x, y in zip(X_eval, y_eval):
        best_i, best_d = -1, float("inf")
        for i, xt in enumerate(X_train):
            d = _dist(x, xt, metric)
            if d < best_d:
                best_d, best_i = d, i
        errs.append(0.0 if y_train[best_i] == y else 1.0)
    r1 = _mean(errs)
    se = math.sqrt(max(r1 * (1 - r1), 1e-12) / len(errs))
    lo = cover_hart_lower(r1, C)
    upper = None
    if noise_rate is not None:
        upper = bayes_error_upper_from_noise(r1, noise_rate, C)
    return BayesErrorEstimate(r1, se, lo, upper, noise_rate, C)


# ============================================================================
# 2. 回归：1NN 残差 -> 条件方差估计
# ============================================================================

@dataclass
class CondVarEstimate:
    mse: float                  # 1NN 残差均方
    empirical_var: float        # 留出标签的总体方差（基线）
    ratio: float                # mse / empirical_var，越接近 1 说明特征几乎不解释噪声
    mse_corrected: float        # 乘一致性修正后的估计（d 维）
    relative_sigma: float       # 修正后 sigma / 标签标准差 -> 相对不可约误差


def estimate_conditional_variance(
    X_train: Sequence[Sequence[float]],
    y_train: Sequence[float],
    X_eval: Sequence[Sequence[float]],
    y_eval: Sequence[float],
    metric: str = "euclidean",
    dim: Optional[int] = None,
) -> CondVarEstimate:
    """1NN 估计 E[Var(y|x)]。

    原理：若 x_eval 的最近邻在特征空间足够近，则 E[(y_eval - y_nearest)^2|x]
          约等于 2 Var(y|x)。因此 mse/2 是条件方差的估计。
    一致性修正：最近邻平均距离随 n^{-1/d} 收缩，残差方差额外乘 (1-1/2)^{2/d}。
    """
    d = dim or len(X_train[0])
    res2 = []
    for x, y in zip(X_eval, y_eval):
        best_i, best_d = -1, float("inf")
        for i, xt in enumerate(X_train):
            dd = _dist(x, xt, metric)
            if dd < best_d:
                best_d, best_i = dd, i
        res2.append((y - y_train[best_i]) ** 2)
    mse = _mean(res2)
    ev = _var(y_eval)
    shrink = (1.0 - 0.5) ** (2.0 / d)
    corrected = mse / 2.0 / (1.0 - shrink) if shrink < 1 else mse / 2.0
    return CondVarEstimate(
        mse=mse,
        empirical_var=ev,
        ratio=mse / ev if ev else float("nan"),
        mse_corrected=corrected,
        relative_sigma=math.sqrt(max(corrected, 0.0)) / math.sqrt(ev) if ev else float("nan"),
    )


# ============================================================================
# 3. 学习曲线幂律外推
# ============================================================================

@dataclass
class FittedPowerLaw:
    c: float       # 极限值（数据量 -> 无穷时的误差）
    a: float
    b: float       # 衰减指数
    points: List[Tuple[int, float]]

    def predict(self, n: float) -> float:
        return self.c + self.a * n ** (-self.b)

    def __str__(self) -> str:
        sign = "-" if self.b >= 0 else "+"
        return f"E(n) = {self.c:.4f} + {self.a:.4f} * n^({sign}{abs(self.b):.3f})"


def _linreg(xs: Sequence[float], ys: Sequence[float]) -> Tuple[float, float]:
    n = len(xs)
    mx, my = _mean(xs), _mean(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    slope = sxy / sxx if sxx else 0.0
    return my - slope * mx, slope


def fit_power_law(ns: Sequence[int], errs: Sequence[float]) -> FittedPowerLaw:
    """固定 c 的网格 + 对 log(a), -b 做线性最小二乘，网格搜索 c。

    模型：E(n) = c + a * n^{-b}。先用最小误差作为 c 的起点，确保 a>0。"""
    assert len(ns) == len(errs) >= 3
    lo = min(errs)
    best: Optional[FittedPowerLaw] = None
    best_sse = float("inf")
    grid = [lo * f for f in (0.05, 0.30, 0.45, 0.60, 0.75, 0.85, 0.92, 0.96, 0.98)]
    for c in grid:
        ys = [e - c for e in errs]
        if any(y <= 0 for y in ys):
            continue
        xs = [math.log(n) for n in ns]
        lys = [math.log(y) for y in ys]
        k, slope = _linreg(xs, lys)
        a = math.exp(k)
        b = -slope
        sse = sum((e - (c + a * n ** (-b))) ** 2 for e, n in zip(errs, ns))
        if sse < best_sse:
            best_sse, best = sse, FittedPowerLaw(c, a, b, list(zip(ns, errs)))
    assert best is not None, "幂律拟合失败，检查数据点数量与单调性"
    return best


# ============================================================================
# 4. 重复观测方差
# ============================================================================

@dataclass
class RepeatVarEstimate:
    n_groups: int
    n_obs: int
    pooled_var: float          # 合并组内方差（条件方差的无偏估计）
    pooled_sigma: float
    relative_sigma: Optional[float]  # 除以全局标签标准差
    groups_used: List[float]
    relative_to_mean: Optional[float] = None  # sigma / 均值，报告里通常用这个


def repeated_variance(
    keys: Sequence,
    values: Sequence[float],
    max_group_raw: int = 50,
    drop_outliers: bool = True,
) -> RepeatVarEstimate:
    """同一 (slot, hour) 或同一 (区域, 户型, 面积档) 等「近似重复组」内的标签方差。

    合并方差 = sum_g (n_g - 1) s_g^2 / sum_g (n_g - 1)
    这是 E[Var(y|x)] 在「同组同分布」假设下的无偏估计，也是回归版贝叶斯误差最直接的估计。
    """
    groups: Dict[object, List[float]] = {}
    for k, v in zip(keys, values):
        groups.setdefault(k, []).append(v)
    used, sse, dof, n_obs = [], 0.0, 0, 0
    for k, vs in groups.items():
        if len(vs) < 2 or len(vs) > max_group_raw:
            continue
        if drop_outliers and len(vs) >= 4:
            q1, q3 = _quantile(vs, 0.25), _quantile(vs, 0.75)
            iqr = q3 - q1
            vs = [v for v in vs if q1 - 3 * iqr <= v <= q3 + 3 * iqr]
            if len(vs) < 2:
                continue
        sd = _var(vs)
        sse += sd * (len(vs) - 1)
        dof += len(vs) - 1
        n_obs += len(vs)
        used.append(sd)
    pv = sse / dof if dof > 0 else float("nan")
    gsd = math.sqrt(_var(values)) if len(values) > 1 else float("nan")
    return RepeatVarEstimate(
        n_groups=len(used),
        n_obs=n_obs,
        pooled_var=pv,
        pooled_sigma=math.sqrt(pv) if pv == pv else float("nan"),
        relative_sigma=(math.sqrt(pv) / gsd) if (pv == pv and gsd) else None,
        groups_used=used,
        relative_to_mean=(math.sqrt(pv) / _mean(values)) if (pv == pv and _mean(values)) else None,
    )


# ============================================================================
# 5. Conformal 保形预测区间
# ============================================================================

@dataclass
class SplitConformal:
    q: float               # 校准分位数

    def predict_interval(self, yhat: float) -> Tuple[float, float]:
        return (yhat - self.q, yhat + self.q)


def split_conformal(pred_cal: Sequence[float], y_cal: Sequence[float], alpha: float = 0.1) -> SplitConformal:
    """split conformal：q = 第 ceil((n+1)(1-alpha))/n 分位数。

    区间 [yhat - q, yhat + q] 在可交换假设下满足边际覆盖 P(Y in C(X)) >= 1-alpha（Angelopoulos & Bates 2021）。
    这里用对称绝对残差版本；若残差分布偏斜，可改用非对称区间（分别取上下分位）。
    """
    scores = sorted(abs(p - y) for p, y in zip(pred_cal, y_cal))
    n = len(scores)
    k = min(n, math.ceil((n + 1) * (1 - alpha)))
    q = scores[max(0, k - 1)]
    return SplitConformal(q)


def coverage(pred: Sequence[float], y: Sequence[float], q: float) -> float:
    return _mean([1.0 if abs(p - yy) <= q else 0.0 for p, yy in zip(pred, y)])


# ============================================================================
# 6. Adaptive Conformal Inference（分布漂移下的在线区间）
# ============================================================================

def adaptive_conformal(
    yhat: Sequence[float],
    y: Sequence[float],
    alpha: float = 0.1,
    gamma: float = 0.01,
) -> Dict[str, object]:
    """Gibbs & Candès (2021) 的 ACI 更新：

        alpha_{t+1} = alpha_t + gamma * (err_t - alpha)

    该规则保证长期覆盖频率趋于 1-alpha，不依赖可交换性。
    这里把「过去所有绝对残差」作为在线校准分数池。
    """
    at = alpha
    errs: List[float] = []
    covered = []
    qs = []
    for p, yy in zip(yhat, y):
        if errs:
            q = _quantile(errs, max(0.0, min(1.0, 1.0 - at)))
        else:
            q = 0.0
        hit = 1.0 if abs(p - yy) <= q else 0.0
        covered.append(hit)
        qs.append(q)
        errs.append(abs(p - yy))
        at = at + gamma * (hit - (1.0 - alpha))
    return {
        "mean_coverage": _mean(covered),
        "cover_history": covered,
        "q_history": qs,
    }


# ============================================================================
# 7. 删失 / 选择偏差：Heckman 两步与 IPW（示意）
# ============================================================================

@dataclass
class HeckmanResult:
    observed_mean: float
    corrected_mean: float
    selection_bias: float
    avg_win_prob: float


def heckman_two_step(
    X: Sequence[Sequence[float]],
    win: Sequence[int],
    price: Sequence[float],
) -> HeckmanResult:
    """Heckman 两步法的简化实现（线性版）。

    Step 1：对参与样本拟合 win ~ X 的线性概率模型（真实场景建议 Probit/Logit）。
    Step 2：用 1/P(win|x) 加权（Horvitz-Thompson）估计总体均值。

    这里用逻辑回归估倾向得分（IRLS 实现），再对胜出样本做 Horvitz-Thompson 加权；
    完整的 Heckman 还应加入 IMR（inverse Mills ratio）作为第二阶段回归的协变量。
    """
    Xd = [[1.0] + list(row) for row in X]
    coef = logit_fit(X, list(map(int, win)))
    ps = [max(0.02, min(0.98, _sigmoid(_dot(coef, row)))) for row in Xd]
    observed = [p for p, w in zip(price, win) if w == 1]
    ipw = [p / pw for p, pw, w in zip(price, ps, win) if w == 1]
    obs_mean = _mean(observed)
    corr = _mean(ipw) if ipw else float("nan")
    return HeckmanResult(obs_mean, corr, corr - obs_mean, _mean(ps))


def _sigmoid(z: float) -> float:
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    ez = math.exp(z)
    return ez / (1.0 + ez)


def logit_fit(X: Sequence[Sequence[float]], y: Sequence[int], l2: float = 1e-6,
              iters: int = 40) -> List[float]:
    """牛顿-拉夫逊（IRLS）拟合逻辑回归，返回系数 [b0, b1, ...]。

    标准库实现，够用于倾向得分模型；共线性严重时请改用带正则的版本。"""
    n, k = len(X), len(X[0])
    Xd = [[1.0] + list(row) for row in X]
    w = [0.0] * (k + 1)
    for _ in range(iters):
        g = [0.0] * (k + 1)
        H = [[l2 if i == j else 0.0 for j in range(k + 1)] for i in range(k + 1)]
        for row, yy in zip(Xd, y):
            p = _sigmoid(_dot(w, row))
            r = yy - p
            s = p * (1 - p)
            for i in range(k + 1):
                g[i] += r * row[i]
                for j in range(k + 1):
                    H[i][j] += s * row[i] * row[j]
        step = _solve(H, g)
        w = [wi + si for wi, si in zip(w, step)]
        if max(abs(si) for si in step) < 1e-8:
            break
    return w


def _dot(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def _solve(A: List[List[float]], b: List[float]) -> List[float]:
    """高斯消元（部分主元）。"""
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col] or 1e-12
        for r in range(n):
            if r != col:
                f = M[r][col] / pv
                for c in range(col, n + 1):
                    M[r][c] -= f * M[col][c]
    return [M[i][n] / (M[i][i] or 1e-12) for i in range(n)]


def _ols(X: Sequence[Sequence[float]], y: Sequence[float]) -> List[float]:
    """最小二乘（正规方程，带微小岭正则防止奇异）。"""
    k = len(X[0])
    XtX = [[0.0] * k for _ in range(k)]
    Xty = [0.0] * k
    for row, yy in zip(X, y):
        for i in range(k):
            Xty[i] += row[i] * yy
            for j in range(k):
                XtX[i][j] += row[i] * row[j]
    for i in range(k):
        XtX[i][i] += 1e-9
    return _solve(XtX, Xty)


# ============================================================================
# 7b. 右删失价格的对数正态 Tobit MLE（「只有在赢的时候才看到 m」的正确做法）
# ============================================================================

def _norm_pdf(z: float) -> float:
    return math.exp(-0.5 * z * z) / math.sqrt(2.0 * math.pi)


def _norm_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def _inv_mills(a: float) -> float:
    """λ(a) = φ(a) / (1 - Φ(a))；a 很大时用渐近式避免 0/0。"""
    tail = 1.0 - _norm_cdf(a)
    if tail < 1e-12:
        return a + 1.0 / a
    return _norm_pdf(a) / tail


@dataclass
class TobitResult:
    beta: List[float]       # 标准化特征上的系数（beta[0] 为截距）
    sigma: float            # log 尺度上的标准差
    mean_pred: float        # 对全部拍卖的 E[M|x] 均值（含 σ²/2 修正）
    observed_mean: float    # 只用胜出样本的朴素均值
    n_win: int
    n_loss: int


def tobit_lognormal(
    X_win: Sequence[Sequence[float]],
    log_price_win: Sequence[float],
    X_loss: Sequence[Sequence[float]],
    log_bid_loss: Sequence[float],
    iters: int = 600,
    lr: float = 0.15,
    l2: float = 1e-4,
) -> TobitResult:
    """右删失对数正态 Tobit：

        log M = x'β + σ ε,  ε ~ N(0,1)
        赢：观测到 log M = log(price)          —— 精确观测
        输：只知道 M > bid，即 log M > log(bid) —— 右删失

    极大化 Σ_{win}[-log σ + log φ(z_i)] + Σ_{loss} log(1 - Φ(a_i))，
    z_i = (y_i - x'β)/σ，a_i = (c_i - x'β)/σ。解析梯度 + Adam 上升。

    这比「只用胜出样本回归」正确：后者估计的是 E[M | M ≤ bid]，系统性偏低。
    """
    d = len(X_win[0]) + 1
    beta = [0.0] * d
    sigma = 0.5
    m = [0.0] * d
    v = [0.0] * d
    ms = vs = 0.0
    Xw = [[1.0] + list(r) for r in X_win]
    Xl = [[1.0] + list(r) for r in X_loss]
    b1, b2 = 0.9, 0.999
    for t in range(1, iters + 1):
        g = [0.0] * d
        gs = 0.0
        for x, y in zip(Xw, log_price_win):
            z = (y - _dot(beta, x)) / sigma
            for i in range(d):
                g[i] += (z / sigma) * x[i]
            gs += (z * z - 1.0) / sigma
        for x, c0 in zip(Xl, log_bid_loss):
            a = (c0 - _dot(beta, x)) / sigma
            lam = _inv_mills(a)
            for i in range(d):
                g[i] += lam * x[i] / sigma
            gs += lam * a / sigma
        n = len(Xw) + len(Xl)
        g = [gi / n - l2 * bi for gi, bi in zip(g, beta)]
        gs = gs / n
        ms = b1 * ms + (1 - b1) * gs
        vs = b2 * vs + (1 - b2) * gs * gs
        sigma += lr * (ms / (1 - b1 ** t)) / (math.sqrt(vs / (1 - b2 ** t)) + 1e-8)
        sigma = min(3.0, max(0.02, sigma))
        for i in range(d):
            m[i] = b1 * m[i] + (1 - b1) * g[i]
            v[i] = b2 * v[i] + (1 - b2) * g[i] * g[i]
            beta[i] += lr * (m[i] / (1 - b1 ** t)) / (math.sqrt(v[i] / (1 - b2 ** t)) + 1e-8)
    means = [math.exp(_dot(beta, x) + 0.5 * sigma * sigma) for x in Xw + Xl]
    obs = [math.exp(y) for y in log_price_win]
    return TobitResult(beta, sigma, _mean(means), _mean(obs), len(Xw), len(Xl))


# ============================================================================
# 8. 漂移检测：CUSUM + 训练截止日 -> 误差曲线
# ============================================================================

def cusum(errors: Sequence[float], k: float = 0.5, h: float = 5.0) -> List[int]:
    """标准化残差的 CUSUM 漂移检测。

    以整体误差均值/标准差标准化；累计和超过 h 时报警并重置。返回报警点下标。
    """
    mu = _mean(errors)
    sd = math.sqrt(_var(errors)) or 1.0
    Sp = Sn = 0.0
    alarms = []
    for i, e in enumerate(errors):
        z = (e - mu) / sd
        Sp = max(0.0, Sp + z - k)
        Sn = max(0.0, Sn - z - k)
        if Sp > h or Sn > h:
            alarms.append(i)
            Sp = Sn = 0.0
    return alarms


@dataclass
class TrainCutoffCurve:
    cutoffs: List[int]
    maes: List[float]

    def half_life(self) -> Optional[float]:
        """误差相对最优值上升 50% 所需的最大偏移量（线性插值）。"""
        if not self.maes:
            return None
        base_idx = min(range(len(self.maes)), key=lambda i: self.maes[i])
        base = self.maes[base_idx]
        thr = base * 1.5
        for i in range(base_idx + 1, len(self.maes)):
            if self.maes[i] >= thr:
                prev = self.maes[i - 1]
                frac = (thr - prev) / (self.maes[i] - prev) if self.maes[i] != prev else 0
                return (self.cutoffs[i - 1] + frac * (self.cutoffs[i] - self.cutoffs[i - 1])) - self.cutoffs[base_idx]
        # 若从未超过阈值，返回「最优截止之后还能退多远」
        return self.cutoffs[-1] - self.cutoffs[base_idx] if len(self.cutoffs) > 1 else None


def train_cutoff_curve(
    records,
    fit_predict: Callable,
    eval_start: int,
    eval_len: int,
    min_train: int = 60,
    max_points: int = 24,
) -> TrainCutoffCurve:
    """训练集截止点 t（= 记录下标）-> 在 [eval_start, eval_start+eval_len) 上的 MAE。

    这是「跨期泛化衰减」曲线：训练数据越旧，未来窗口上的误差越大。
    fit_predict(train_records_subset, eval_records) -> List[pred]，由调用方实现。

    max_points：只取等间隔的若干截止点（全量扫描是 O(n^2) 的模型拟合，代价过高）。
    """
    ev = records[eval_start:eval_start + eval_len]
    if not ev:
        return TrainCutoffCurve([], [])
    lo, hi = min(min_train, eval_start - 1), eval_start - 1
    if hi < lo:
        return TrainCutoffCurve([], [])
    span = hi - lo
    step = max(1, span // max(1, max_points - 1))
    cut_pts = list(range(lo, hi + 1, step))
    if cut_pts[-1] != hi:
        cut_pts.append(hi)
    cutoffs, maes = [], []
    for cut in cut_pts:
        train = records[:cut]
        if len(train) < 20:
            continue
        pred = fit_predict(train, ev)
        mae = _mean([abs(p - e.price) for p, e in zip(pred, ev)])
        cutoffs.append(cut)
        maes.append(mae)
    return TrainCutoffCurve(cutoffs, maes)


# ============================================================================
# 9. 综合演示：合成一个「有时序漂移 + 选择偏差 + 近似重复组」的竞价数据集
# ============================================================================

@dataclass
class Rec:
    t: int
    slot: str
    hour: int
    bid: float
    win: int
    price: Optional[float]  # None = 未观测（输的时候）
    quality: float
    market: float = 0.0     # 真实竞争价（合成数据才有，仅用于校验 IPW）


def make_bidding_data(n_days: int = 60, per_day: int = 120, seed: int = 7, shift_day: int = 40) -> List[Rec]:
    """合成竞价日志：

    - 竞争价分布 lognormal，均值随时间缓慢漂移，且 shift_day 后整体上移（制造漂移）
    - 出价 = 价值 * 比例 + noise，出价 >= 竞争价才胜出（胜出才观测 price）
    - 同 (slot,hour) 组内的价格噪声 = 不可约误差
    """
    rng = random.Random(seed)
    slots = ["home_banner", "feed_native", "splash", "reward_video"]
    recs: List[Rec] = []
    for d in range(n_days):
        for i in range(per_day):
            slot = slots[i % len(slots)]
            hour = 8 + (i * 7 + d) % 14
            level = 1.0 + 0.004 * d + (0.6 if d >= shift_day else 0.0)
            mu = math.log(2.0 * level)  # lognormal 均值 2 * level
            competitor = rng.lognormvariate(mu, 0.45) * rng.uniform(0.85, 1.15)
            quality = rng.gauss(0.5, 0.25)
            bid = max(0.3, 2.4 * level * (0.6 + 0.4 * quality) + rng.gauss(0, 0.15))
            win = 1 if bid >= competitor else 0
            price = competitor if win else None
            recs.append(Rec(d, slot, hour, bid, win, price, quality, competitor))
    return recs


def demo(n_days: int = 60, per_day: int = 120) -> str:
    """把工具箱所有函数串起来，返回可直接贴进报告的文本。"""
    out: List[str] = []
    recs = make_bidding_data(n_days=n_days, per_day=per_day)
    n_obs = sum(1 for r in recs if r.price is not None)
    out.append(f"# 合成数据集：{len(recs)} 条竞价记录，{n_days} 天，胜出价观测 {n_obs} 条")

    # ---- 9.1 选择偏差 ----
    X = [[r.bid, r.quality, float(r.hour), 1.0 if r.slot == "home_banner" else 0.0, float(r.t) * 0.2]
         for r in recs]
    win = [r.win for r in recs]
    price = [r.price if r.price is not None else 0.0 for r in recs]
    hk = heckman_two_step(X, win, price)
    true_mkt = _mean([r.market for r in recs])
    out.append("\n## 9.1 选择偏差：朴素均值 / IPW / 删失 Tobit")
    out.append(f"- 真实竞争价均值（合成真值）：{true_mkt:.3f}")
    out.append(f"- 朴素观测均值（只用赢的）：  {hk.observed_mean:.3f}"
               f"（偏差 {100 * (hk.observed_mean - true_mkt) / true_mkt:+.1f}%）")
    out.append(f"- IPW 校正（只修单位缺失）：  {hk.corrected_mean:.3f}"
               f"（偏差 {100 * (hk.corrected_mean - true_mkt) / true_mkt:+.1f}%）")
    out.append("  ⚠ IPW 对「结果被截断」无效：它修正的是「该不该被观测」的概率，")
    out.append("    而这里 M 的取值本身被 bid 截断，所以仍然偏高——必须用删失模型。")

    F = [[r.bid, r.quality, float(r.hour), 1.0 if r.slot == "home_banner" else 0.0, r.t * 0.2]
         for r in recs]
    mu_ = [_mean([row[j] for row in F]) for j in range(len(F[0]))]
    sd_ = [math.sqrt(_var([row[j] for row in F])) or 1.0 for j in range(len(F[0]))]
    Z = [[(row[j] - mu_[j]) / sd_[j] for j in range(len(F[0]))] for row in F]
    Xw = [z for z, r in zip(Z, recs) if r.win == 1]
    yw = [math.log(r.price) for r in recs if r.win == 1]
    Xl = [z for z, r in zip(Z, recs) if r.win == 0]
    cl = [math.log(r.bid) for r in recs if r.win == 0]
    tb = tobit_lognormal(Xw, yw, Xl, cl)
    out.append(f"- 删失 Tobit 校正（赢=观测、输=右删失）：{tb.mean_pred:.3f}"
               f"（偏差 {100 * (tb.mean_pred - true_mkt) / true_mkt:+.1f}%）")
    out.append(f"  log 尺度 sigma={tb.sigma:.3f}；样本 赢 {tb.n_win} / 输 {tb.n_loss}；"
               f"平均胜出概率 {hk.avg_win_prob:.3f}")

    # ---- 9.2 重复观测方差 -> 条件方差 ----
    keys = [(r.slot, r.hour, r.t) for r in recs if r.price is not None]
    vals = [r.price for r in recs if r.price is not None]
    rv = repeated_variance(keys, vals)
    out.append("\n## 9.2 重复观测方差（误差下限的直接估计）")
    out.append(f"- 可用组数 / 观测数：{rv.n_groups} / {rv.n_obs}")
    out.append(f"- 合并组内方差：      {rv.pooled_var:.4f}")
    out.append(f"- 条件标准差 sigma：  {rv.pooled_sigma:.4f}")
    if rv.relative_to_mean is not None:
        out.append(f"- sigma / 均价：      {rv.relative_to_mean:.2%}（报告里通常用这个相对量）")
    out.append(f"- sigma / 标签标准差：{rv.relative_sigma:.2%}（接近 100% 说明特征几乎不解释组间差异）")
    if rv.pooled_sigma == rv.pooled_sigma:
        out.append(f"- 推论：任何模型的 MAE 下限约 0.8*sigma = {0.8 * rv.pooled_sigma:.4f}")

    # ---- 9.3 时间切分下的误差 ----
    obs = [r for r in recs if r.price is not None]
    cut = int(len(obs) * 0.7)
    train, test = obs[:cut], obs[cut:]

    def feats(r: Rec) -> List[float]:
        return [r.bid, r.quality, float(r.hour), 1.0 if r.slot == "home_banner" else 0.0,
                float(r.t)]

    def knn_predict(tr: List[Rec], ev: List[Rec], k: int = 12) -> List[float]:
        """标准化后的 kNN 回归（特征量纲差 1-2 个数量级，不标准化距离会被 t 主导）。"""
        F = [feats(t) for t in tr]
        d = len(F[0])
        mu = [_mean([row[j] for row in F]) for j in range(d)]
        sd = [math.sqrt(_var([row[j] for row in F])) or 1.0 for j in range(d)]
        Z = [[(row[j] - mu[j]) / sd[j] for j in range(d)] for row in F]
        preds = []
        for e in ev:
            fe = feats(e)
            ze = [(fe[j] - mu[j]) / sd[j] for j in range(d)]
            ds = [(_dist(ze, z), t.price) for z, t in zip(Z, tr)]
            ds.sort(key=lambda x: x[0])
            preds.append(_mean([p for _, p in ds[:min(k, len(ds))]]))
        return preds

    p_tr = knn_predict(train[:-20], train[-20:])
    p_te = knn_predict(train, test)
    mae_te = _mean([abs(p - r.price) for p, r in zip(p_te, test)])
    wape_te = _mean([abs(p - r.price) / r.price for p, r in zip(p_te, test)])
    out.append("\n## 9.3 时间切分下的误差（kNN 基线，非调优模型）")
    out.append(f"- 测试期 MAE：{mae_te:.4f}；WAPE：{wape_te:.2%}")
    out.append(f"- 对照：重复观测 sigma 推出的 MAE 下限 ~{0.8 * rv.pooled_sigma:.4f}")

    # ---- 9.4 学习曲线幂律 ----
    ns, errs = [], []
    for frac in (0.1, 0.2, 0.3, 0.5, 0.7, 1.0):
        n = max(30, int(len(train) * frac))
        tr = train[:n]
        pr = knn_predict(tr, test)
        ns.append(n)
        errs.append(_mean([abs(p - r.price) for p, r in zip(pr, test)]))
    pl = fit_power_law(ns, errs)
    out.append("\n## 9.4 学习曲线幂律外推")
    for n, e in zip(ns, errs):
        out.append(f"- n={n:5d}  MAE={e:.4f}")
    out.append(f"- 拟合：{pl}")
    out.append(f"- 外推 n->10x：MAE ~ {pl.predict(10 * ns[-1]):.4f}")
    out.append(f"- 外推 n->100x：MAE ~ {pl.predict(100 * ns[-1]):.4f}")
    if pl.b <= 0.01:
        out.append("  ⚠ 指数 b<=0.01：学习曲线已饱和或非单调，幂律外推不可信，"
                   "应直接采用「观测到的最小误差」作为该模型族的实际上限估计："
                   f"{min(errs):.4f}")
    else:
        out.append(f"  ✓ 曲线仍在下降（b={pl.b:.3f}），外推极限 c={pl.c:.4f}")
        floor = 0.8 * rv.pooled_sigma
        if rv.pooled_sigma == rv.pooled_sigma and pl.c < floor:
            out.append(f"  ⚠ 但 c={pl.c:.4f} 低于重复观测方差给出的下限 {floor:.4f}："
                       "这是小样本段噪声抬高曲线导致的乐观外推。"
                       "报告值应取两者中较大者；只有外推值显著高于下限时才可说「尚未到上限」。")

    # ---- 9.5 Conformal：漂移前校准、漂移后部署（真实上线场景）----
    pre = [r for r in obs if r.t < 38]
    cal = [r for r in obs if 38 <= r.t < 41]
    post = [r for r in obs if r.t >= 41]
    p_cal = knn_predict(pre, cal)
    sc = split_conformal(p_cal, [r.price for r in cal], alpha=0.1)
    p_post = knn_predict(pre, post)
    y_post = [r.price for r in post]
    cov = coverage(p_post, y_post, sc.q)
    errs_post = [abs(p - y) for p, y in zip(p_post, y_post)]
    out.append("\n## 9.5 Split Conformal：在漂移前校准、在漂移后部署")
    out.append(f"- 训练期 <38 天 {len(pre)} 条；校准期 38–40 天 {len(cal)} 条；部署期 ≥41 天 {len(post)} 条")
    out.append(f"- 校准得到的区间半宽 q = {sc.q:.4f}")
    out.append(f"- 部署期实际覆盖率：{cov:.1%}（目标 90%）")
    out.append("  ⚠ 校准集与部署集不可交换（市场在第 40 天跳变），静态阈值不再成立——"
               "这就是「一次校准、长期上线」的典型失效方式。")

    # ---- 9.6 ACI 漂移鲁棒 ----
    aci = adaptive_conformal(p_post, y_post, alpha=0.1, gamma=0.02)
    out.append("\n## 9.6 Adaptive Conformal（同一条部署序列，在线自适应）")
    out.append(f"- ACI 平均覆盖率：{aci['mean_coverage']:.1%}（目标 90%）")
    q_first = _mean(aci["q_history"][:100])
    q_last = _mean(aci["q_history"][-100:])
    out.append(f"- 区间半宽从 {q_first:.3f} 自适应到 {q_last:.3f}：覆盖率不是靠固定宽度换来的")
    out.append(f"- 对照：同一序列上静态 q={sc.q:.3f} 只有 {cov:.1%} 覆盖")

    # ---- 9.7 CUSUM 漂移检测 ----
    errs_te = [abs(p - r.price) for p, r in zip(p_te, test)]
    alarms = cusum(errs_te)
    out.append("\n## 9.7 CUSUM 漂移检测")
    out.append(f"- 报警次数：{len(alarms)}；报警位置（相对测试窗口）：{alarms[:10]}")

    # ---- 9.8 跨期泛化衰减 ----
    curve = train_cutoff_curve(obs, knn_predict, eval_start=cut, eval_len=min(120, len(obs) - cut))
    out.append("\n## 9.8 跨期泛化衰减（训练截止 -> 未来误差）")
    if curve.cutoffs:
        out.append(f"- 曲线点数：{len(curve.cutoffs)}；最早/最晚 MAE："
                   f"{curve.maes[0]:.4f} / {curve.maes[-1]:.4f}")
        hl = curve.half_life()
        best_i = min(range(len(curve.maes)), key=lambda i: curve.maes[i])
        thr = curve.maes[best_i] * 1.5
        if best_i == len(curve.maes) - 1:
            out.append(f"- 误差随训练数据变新而单调下降（最早 {curve.maes[0]:.4f} → 最晚 "
                       f"{curve.maes[-1]:.4f}）：该窗口内数据时效性为正，"
                       "但尚未测出过期半衰期，需要更长的评估跨度")
        elif max(curve.maes) < thr:
            out.append(f"- 在观测范围内误差未上升 50%（最优 {curve.maes[best_i]:.4f}，"
                       f"最差 {max(curve.maes):.4f}）：该窗口内模型尚未过期，"
                       "需要更长的时间跨度才能测出半衰期")
        else:
            out.append(f"- 误差相对最优上升 50% 所需跨度：{round(hl, 2)} 条记录")

    # ---- 9.9 分类版贝叶斯误差 ----
    cls_recs = [r for r in recs if r.win == 1 or r.t % 3 == 0][:1200]
    Xc = [[r.bid, r.quality, float(r.hour)] for r in cls_recs]
    yc = [1 if r.bid >= 2.0 else 0 for r in cls_recs]
    n_tr = len(cls_recs) // 2
    be = estimate_bayes_error(Xc[:n_tr], yc[:n_tr], Xc[n_tr:], yc[n_tr:], C=2)
    out.append("\n## 9.9 分类版：Cover-Hart 贝叶斯误差下界（示例任务：高价值流量识别）")
    out.append(f"- 1NN 误差率 R1：{be.r1nn:.3%} ± {be.stderr:.3%}")
    out.append(f"- Cover-Hart 下界 R*：{be.lower:.3%}")
    out.append("  （注意：这是下界，真实贝叶斯误差 >= 该值；它不能当上界用）")

    return "\n".join(out)


if __name__ == "__main__":
    import sys

    quick = "--quick" in sys.argv
    print(demo(n_days=20, per_day=60) if quick else demo())
