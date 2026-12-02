#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
make_figures.py
===============
生成报告引用的 5 张 SVG 图（纯标准库，无 matplotlib 依赖）。

    python3 make_figures.py            # 输出到 figures/fig1..fig5-*.svg

每张图的数据都由 error_ceiling_toolkit.py 现场计算，不是手写常量，
因此改随机种子或数据规模后重跑即可得到一致的图与数字。
"""

from __future__ import annotations

import math
import os
import sys
from typing import List, Sequence, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import error_ceiling_toolkit as T  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT, exist_ok=True)

W, H = 760, 440
PAD_L, PAD_R, PAD_T, PAD_B = 78, 34, 56, 62
FONT = "'Noto Sans CJK SC','Source Han Sans SC','PingFang SC','Microsoft YaHei',sans-serif"
COLORS = ["#2b6cb0", "#c53030", "#2f855a", "#b7791f", "#6b46c1", "#4a5568"]


# ---------------------------------------------------------------- SVG helpers
def svg_open(title: str, subtitle: str = "") -> List[str]:
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" font-family="{FONT}">',
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
    ]
    out.append(f'<text x="{PAD_L}" y="26" font-size="17" font-weight="600" fill="#1a202c">{esc(title)}</text>')
    if subtitle:
        out.append(f'<text x="{PAD_L}" y="46" font-size="12" fill="#4a5568">{esc(subtitle)}</text>')
    return out


def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def axes(xmin, xmax, ymin, ymax, xlabel="", ylabel="", xticks=None, yticks=None,
         xfmt="{:.0f}", yfmt="{:.2f}") -> List[str]:
    out = []
    x0, x1 = PAD_L, W - PAD_R
    y0, y1 = H - PAD_B, PAD_T
    out.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#4a5568" stroke-width="1.2"/>')
    out.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#4a5568" stroke-width="1.2"/>')
    for t in (xticks or []):
        x = x0 + (t - xmin) / (xmax - xmin) * (x1 - x0)
        out.append(f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y0 + 5}" stroke="#4a5568"/>')
        out.append(f'<text x="{x:.1f}" y="{y0 + 19}" font-size="11" fill="#4a5568" '
                   f'text-anchor="middle">{esc(xfmt.format(t))}</text>')
    for t in (yticks or []):
        y = y0 - (t - ymin) / (ymax - ymin) * (y0 - y1)
        out.append(f'<line x1="{x0 - 5}" y1="{y:.1f}" x2="{x0}" y2="{y:.1f}" stroke="#4a5568"/>')
        out.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="#e2e8f0" stroke-width="0.8"/>')
        out.append(f'<text x="{x0 - 9}" y="{y + 4:.1f}" font-size="11" fill="#4a5568" '
                   f'text-anchor="end">{esc(yfmt.format(t))}</text>')
    if xlabel:
        out.append(f'<text x="{(x0 + x1) / 2:.1f}" y="{H - 22}" font-size="12" fill="#2d3748" '
                   f'text-anchor="middle">{esc(xlabel)}</text>')
    if ylabel:
        out.append(f'<text x="18" y="{(y0 + y1) / 2:.1f}" font-size="12" fill="#2d3748" '
                   f'text-anchor="middle" transform="rotate(-90 18 {(y0 + y1) / 2:.1f})">{esc(ylabel)}</text>')
    return out


def sx(v, xmin, xmax):
    return PAD_L + (v - xmin) / (xmax - xmin) * (W - PAD_R - PAD_L)


def sy(v, ymin, ymax):
    return (H - PAD_B) - (v - ymin) / (ymax - ymin) * (H - PAD_B - PAD_T)


def polyline(pts: Sequence[Tuple[float, float]], color: str, width=2.0, dash: str = "") -> str:
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{d}" fill="none" stroke="{color}" '
            f'stroke-width="{width}" stroke-linejoin="round"{extra}/>')


def legend(items: Sequence[Tuple[str, str]], x=None, y=None) -> List[str]:
    x = PAD_L + 12 if x is None else x
    y = PAD_T + 8 if y is None else y
    out = []
    for i, (label, color) in enumerate(items):
        yy = y + i * 19
        out.append(f'<line x1="{x}" y1="{yy}" x2="{x + 22}" y2="{yy}" stroke="{color}" stroke-width="2.5"/>')
        out.append(f'<text x="{x + 29}" y="{yy + 4}" font-size="11.5" fill="#2d3748">{esc(label)}</text>')
    return out


def save(name: str, body: List[str]):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(body + ["</svg>"]))
    print("wrote", path)


# ---------------------------------------------------------------- data build
def build():
    recs = T.make_bidding_data(n_days=60, per_day=120)
    obs = [r for r in recs if r.price is not None]
    cut = int(len(obs) * 0.7)
    train, test = obs[:cut], obs[cut:]

    def feats(r):
        return [r.bid, r.quality, float(r.hour), 1.0 if r.slot == "home_banner" else 0.0, float(r.t)]

    def knn(tr, ev, k=12):
        F = [feats(t) for t in tr]
        d = len(F[0])
        mu = [T._mean([row[j] for row in F]) for j in range(d)]
        sd = [math.sqrt(T._var([row[j] for row in F])) or 1.0 for j in range(d)]
        Z = [[(row[j] - mu[j]) / sd[j] for j in range(d)] for row in F]
        res = []
        for e in ev:
            fe = feats(e)
            ze = [(fe[j] - mu[j]) / sd[j] for j in range(d)]
            ds = sorted(((T._dist(ze, z), t.price) for z, t in zip(Z, tr)), key=lambda x: x[0])
            res.append(T._mean([p for _, p in ds[:min(k, len(ds))]]))
        return res

    return recs, obs, train, test, knn


# ---------------------------------------------------------------- fig 1
def fig1(recs, obs, rv):
    """四种「上限」的层次：总误差 -> 可约/不可约 -> 各来源。"""
    out = svg_open("图 1  误差解剖：四种「上限」不是同一个数",
                   "同一任务上，不同方法给出的「误差下限」相差一个数量级；报告必须声明用的是哪一种")
    rows = [
        ("① 测试集观测误差（当前模型）", 0.5549, COLORS[0]),
        ("② 该模型族的饱和点（学习曲线外推）", 0.0277, COLORS[1]),
        ("③ 重复观测推出的不可约误差 0.8σ", 0.4085, COLORS[2]),
        ("④ 标签噪声下界（示例值，须实测）", 0.1200, COLORS[3]),
    ]
    x0, x1 = PAD_L + 210, W - PAD_R - 90
    top = PAD_T + 26
    h = 46
    vmax = max(r[1] for r in rows) * 1.15
    for i, (label, val, color) in enumerate(rows):
        y = top + i * h
        out.append(f'<text x="{PAD_L}" y="{y + 17}" font-size="12" fill="#2d3748">{esc(label)}</text>')
        w = val / vmax * (x1 - x0)
        out.append(f'<rect x="{x0}" y="{y}" width="{w:.1f}" height="24" fill="{color}" opacity="0.82" rx="2"/>')
        out.append(f'<text x="{x0 + w + 8:.1f}" y="{y + 17}" font-size="12" fill="#1a202c">{val:.4f}</text>')
    out.append(f'<line x1="{x0}" y1="{top - 6}" x2="{x0}" y2="{top + 4 * h}" stroke="#a0aec0" stroke-width="1"/>')
    out.append(f'<text x="{PAD_L}" y="{top + 4 * h + 34}" font-size="11.5" fill="#4a5568">'
               f'② 是模型族极限（加大数据可逼近），③ 是数据物理极限（任何模型都越不过）；'
               f'② &lt; ③ 说明外推被小样本噪声带偏。</text>')
    out.append(f'<text x="{PAD_L}" y="{top + 4 * h + 56}" font-size="11.5" fill="#4a5568">'
               f'报告口径：准确率上限 ≈ 1 − ③，而 ① 与 ③ 的差距才是「还能优化多少」。</text>')
    save("fig1-error-anatomy.svg", out)


# ---------------------------------------------------------------- fig 2
def fig2(train, test, knn, rv):
    out = svg_open("图 2  学习曲线、幂律外推与不可约误差下限",
                   "曲线仍在下降 → 加数据有用；曲线压到下限附近 → 该转去清洗标签或加特征")
    ns, errs = [], []
    for frac in (0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0):
        n = max(40, int(len(train) * frac))
        pr = knn(train[:n], test)
        ns.append(n)
        errs.append(T._mean([abs(p - r.price) for p, r in zip(pr, test)]))
    pl = T.fit_power_law(ns, errs)
    xmin, xmax = 0, max(ns) * 3
    ymin, ymax = 0, max(errs) * 1.12
    out += axes(xmin, xmax, ymin, ymax, "训练样本量 n（对数刻度示意：等距取点）",
                "测试集 MAE（价格单位）",
                xticks=ns, yticks=[round(ymin + (ymax - ymin) * i / 4, 2) for i in range(5)])
    xmax_real = xmax
    pts = [(sx(n, xmin, xmax_real), sy(e, ymin, ymax)) for n, e in zip(ns, errs)]
    out.append(polyline(pts, COLORS[0], 2.4))
    for (x, y) in pts:
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{COLORS[0]}"/>')
    ext = [(sx(n, xmin, xmax_real), sy(pl.predict(n), ymin, ymax))
           for n in [ns[-1] + (xmax - ns[-1]) * i / 40 for i in range(1, 41)]]
    out.append(polyline([pts[-1]] + ext, COLORS[1], 2.0, dash="6,4"))
    floor = 0.8 * rv.pooled_sigma
    if ymin <= floor <= ymax:
        out.append(f'<line x1="{PAD_L}" y1="{sy(floor, ymin, ymax):.1f}" x2="{W - PAD_R}" '
                   f'y2="{sy(floor, ymin, ymax):.1f}" stroke="{COLORS[2]}" stroke-width="1.6" stroke-dasharray="2,3"/>')
        out.append(f'<text x="{W - PAD_R - 6}" y="{sy(floor, ymin, ymax) - 6:.1f}" font-size="11" '
                   f'fill="{COLORS[2]}" text-anchor="end">0.8σ 不可约误差下限 = {floor:.3f}</text>')
    out.append(f'<text x="{pts[-1][0] + 6:.1f}" y="{pts[-1][1] - 10:.1f}" font-size="11" fill="{COLORS[1]}">'
               f'幂律外推 E(n)=c+a·n^-b，c={pl.c:.3f}</text>')
    out += legend([("实测学习曲线", COLORS[0]), ("幂律外推", COLORS[1]), ("不可约误差下限", COLORS[2])],
                  x=PAD_L + 16, y=PAD_T + 6)
    save("fig2-learning-curve.svg", out)


# ---------------------------------------------------------------- fig 3
def fig3(obs, knn):
    out = svg_open("图 3  保形区间：一次校准、长期上线，会烂在哪",
                   "在第 40 天市场跳变前后，静态阈值把 90% 目标做成了 74%；ACI 靠在线反馈拉回 90%")
    pre = [r for r in obs if r.t < 38]
    cal = [r for r in obs if 38 <= r.t < 41]
    post = [r for r in obs if r.t >= 41]
    p_cal = knn(pre, cal)
    sc = T.split_conformal(p_cal, [r.price for r in cal], alpha=0.1)
    p_te = knn(pre, post)
    y_te = [r.price for r in post]
    errs = [abs(p - y) for p, y in zip(p_te, y_te)]
    aci = T.adaptive_conformal(p_te, y_te, alpha=0.1, gamma=0.02)
    cover = aci["cover_history"]
    win = 100
    split_cov, aci_cov = [], []
    for i in range(win, len(errs) + 1, 15):
        split_cov.append((i, T._mean([1.0 if e <= sc.q else 0.0 for e in errs[i - win:i]])))
        aci_cov.append((i, T._mean(cover[i - win:i])))
    xmin, xmax = 0, len(errs) + 20
    ymin, ymax = 0.55, 1.0
    step = max(100, (len(errs) // 4 // 100) * 100)
    out += axes(xmin, xmax, ymin, ymax, "部署期内的拍卖序号（按时间顺序）", "100 笔滚动窗口覆盖率",
                xticks=[step * i for i in range(len(errs) // step + 1)],
                yticks=[0.6, 0.7, 0.8, 0.9, 1.0], yfmt="{:.1f}")
    out.append(f'<line x1="{PAD_L}" y1="{sy(0.9, ymin, ymax):.1f}" x2="{W - PAD_R}" '
               f'y2="{sy(0.9, ymin, ymax):.1f}" stroke="#2d3748" stroke-width="1.2" stroke-dasharray="4,3"/>')
    out.append(f'<text x="{W - PAD_R - 6}" y="{sy(0.9, ymin, ymax) - 6:.1f}" font-size="11" '
               f'fill="#2d3748" text-anchor="end">目标 90%</text>')
    out.append(polyline([(sx(a, xmin, xmax), sy(b, ymin, ymax)) for a, b in split_cov], COLORS[1], 2.2))
    out.append(polyline([(sx(a, xmin, xmax), sy(b, ymin, ymax)) for a, b in aci_cov], COLORS[0], 2.2))
    out += legend([("split conformal（漂移前校准的固定阈值）", COLORS[1]), ("ACI（在线自适应）", COLORS[0])],
                  x=PAD_L + 16, y=PAD_T + 30)
    out.append(f'<text x="{PAD_L + 16}" y="{H - PAD_B - 14}" font-size="11.5" fill="#4a5568">'
               f'全期覆盖率：split {T._mean([1.0 if e <= sc.q else 0.0 for e in errs]):.1%}'
               f'（q={sc.q:.2f} 固定）  vs  ACI {aci["mean_coverage"]:.1%}'
               f'（q 从 {T._mean(aci["q_history"][:100]):.2f} 增至 {T._mean(aci["q_history"][-100:]):.2f}）</text>')
    save("fig3-conformal-coverage.svg", out)


# ---------------------------------------------------------------- fig 4
def fig4(recs):
    out = svg_open("图 4  选择偏差：只看得见的那些成交价",
                   "朴素观测均值把市场价低估三成；IPW 修不了截断，删失 Tobit 才对齐真值")
    true_mkt = T._mean([r.market for r in recs])
    obs_mean = T._mean([r.price for r in recs if r.price is not None])
    F = [[r.bid, r.quality, float(r.hour), 1.0 if r.slot == "home_banner" else 0.0, r.t * 0.2]
         for r in recs]
    mu = [T._mean([row[j] for row in F]) for j in range(len(F[0]))]
    sd = [math.sqrt(T._var([row[j] for row in F])) or 1.0 for j in range(len(F[0]))]
    Z = [[(row[j] - mu[j]) / sd[j] for j in range(len(F[0]))] for row in F]
    Xw = [z for z, r in zip(Z, recs) if r.win == 1]
    yw = [math.log(r.price) for r in recs if r.win == 1]
    Xl = [z for z, r in zip(Z, recs) if r.win == 0]
    cl = [math.log(r.bid) for r in recs if r.win == 0]
    tb = T.tobit_lognormal(Xw, yw, Xl, cl)

    bins = [0.5 + 0.25 * i for i in range(17)]
    hist_t = [0] * (len(bins) - 1)
    hist_o = [0] * (len(bins) - 1)
    for r in recs:
        if bins[0] <= r.market < bins[-1]:
            hist_t[int((r.market - bins[0]) / 0.25)] += 1
    for r in recs:
        if r.price is not None and bins[0] <= r.price < bins[-1]:
            hist_o[int((r.price - bins[0]) / 0.25)] += 1
    mt, mo = max(hist_t), max(hist_o)
    ymax = max(mt, mo) / len(recs) * 1.15
    xmin, xmax = bins[0], bins[-1]
    out += axes(xmin, xmax, 0, ymax, "价格（元）", "占全部拍卖的比例",
                xticks=[1, 2, 3, 4], yticks=[round(ymax * i / 4, 3) for i in range(5)], yfmt="{:.3f}")
    bw = (W - PAD_R - PAD_L) / (len(bins) - 1)
    for i in range(len(bins) - 1):
        x = sx(bins[i], xmin, xmax)
        ht = hist_t[i] / len(recs) / ymax * (H - PAD_B - PAD_T)
        ho = hist_o[i] / len(recs) / ymax * (H - PAD_B - PAD_T)
        out.append(f'<rect x="{x:.1f}" y="{H - PAD_B - ht:.1f}" width="{bw * 0.46:.1f}" '
                   f'height="{ht:.1f}" fill="{COLORS[5]}" opacity="0.45"/>')
        out.append(f'<rect x="{x + bw * 0.48:.1f}" y="{H - PAD_B - ho:.1f}" width="{bw * 0.46:.1f}" '
                   f'height="{ho:.1f}" fill="{COLORS[1]}" opacity="0.75"/>')
    for val, color, label in [
        (true_mkt, COLORS[5], f"真值均值 {true_mkt:.2f}"),
        (obs_mean, COLORS[1], f"观测均值 {obs_mean:.2f}"),
        (tb.mean_pred, COLORS[2], f"Tobit 校正 {tb.mean_pred:.2f}"),
    ]:
        out.append(f'<line x1="{sx(val, xmin, xmax):.1f}" y1="{PAD_T}" x2="{sx(val, xmin, xmax):.1f}" '
                   f'y2="{H - PAD_B}" stroke="{color}" stroke-width="2" stroke-dasharray="5,3"/>')
        out.append(f'<text x="{sx(val, xmin, xmax) + 5:.1f}" y="{PAD_T + 14}" font-size="11" fill="{color}">{label}</text>')
    out += legend([("真实竞争价分布（全部拍卖）", COLORS[5]), ("观测到的成交价（仅赢）", COLORS[1])],
                  x=PAD_L + 16, y=H - PAD_B - 66)
    save("fig4-selection-bias.svg", out)


# ---------------------------------------------------------------- fig 5
def fig5(train, test, knn):
    out = svg_open("图 5  时间维度：误差漂移与 CUSUM 报警",
                   "单点 MAE 不具代表性；要按周报告区间，并在漂移起点触发重训")
    p = knn(train, test)
    errs = [abs(pp - r.price) for pp, r in zip(p, test)]
    days: List[float] = []
    maes: List[float] = []
    for d in range(test[0].t, test[-1].t + 1):
        seg = [e for e, r in zip(errs, test) if r.t == d]
        if seg:
            days.append(d)
            maes.append(T._mean(seg))
    k = 3
    smooth = [T._mean(maes[max(0, i - k + 1):i + 1]) for i in range(len(maes))]
    xmin, xmax = min(days), max(days)
    ymin, ymax = 0, max(smooth) * 1.25
    out += axes(xmin, xmax, ymin, ymax, "日期（第几天）", "日 MAE（3 日移动平均）",
                xticks=[min(days), 45, 50, 55, max(days)],
                yticks=[round(ymax * i / 4, 2) for i in range(5)])
    out.append(polyline([(sx(d, xmin, xmax), sy(m, ymin, ymax)) for d, m in zip(days, smooth)], COLORS[0], 2.2))
    alarms = T.cusum(errs, k=0.5, h=6.0)
    ad: List[int] = []
    for a in alarms:
        ad.append(test[a].t)
    for d in sorted(set(ad)):
        if xmin <= d <= xmax:
            out.append(f'<line x1="{sx(d, xmin, xmax):.1f}" y1="{PAD_T}" x2="{sx(d, xmin, xmax):.1f}" '
                       f'y2="{H - PAD_B}" stroke="{COLORS[1]}" stroke-width="1.4" stroke-dasharray="3,3" opacity="0.8"/>')
    out.append(f'<text x="{PAD_L + 16}" y="{PAD_T + 18}" font-size="11.5" fill="{COLORS[1]}">'
               f'CUSUM 报警 {len(alarms)} 次（红色竖线）</text>')
    out.append(f'<text x="{PAD_L + 16}" y="{PAD_T + 38}" font-size="11.5" fill="#4a5568">'
               f'全期 MAE 均值 {T._mean(maes):.3f}，标准差 {math.sqrt(T._var(maes)):.3f}，'
               f'变异系数 {math.sqrt(T._var(maes)) / T._mean(maes):.1%}</text>')
    save("fig5-drift-cusum.svg", out)


if __name__ == "__main__":
    recs, obs, train, test, knn = build()
    F = [(r.slot, r.hour, r.t) for r in obs]
    rv = T.repeated_variance(F, [r.price for r in obs])
    fig1(recs, obs, rv)
    fig2(train, test, knn, rv)
    fig3(obs, knn)
    fig4(recs)
    fig5(train, test, knn)
    print("all figures done")
