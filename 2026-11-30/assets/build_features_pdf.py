#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建《DSP 广告主竞价强度与竞胜率评估特征调研》PDF（reportlab + STSong-Light）。

依赖: reportlab（venv: /home/admin/.venv-pdf）
输出: 2026-11-30/bidding-intensity-winrate-features.pdf
"""
import os
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)
from reportlab.pdfgen import canvas as canvas_module

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "bidding-intensity-winrate-features.pdf")

NAVY = colors.HexColor("#1a4a7a")
BLUE = colors.HexColor("#23609e")
GRAY = colors.HexColor("#6e6e6e")
LIGHT = colors.HexColor("#ebf0f6")
INK = colors.HexColor("#1e1e1e")
BORDER = colors.HexColor("#c9d6e4")

pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
registerFontFamily("STSong-Light", normal="STSong-Light", bold="STSong-Light",
                   italic="STSong-Light", boldItalic="STSong-Light")


class NumberedCanvas(canvas_module.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self._draw_footer(total)
            super().showPage()
        super().save()

    def _draw_footer(self, total):
        self.saveState()
        self.setFont("STSong-Light", 8)
        self.setFillColor(GRAY)
        self.drawCentredString(A4[0] / 2, 10 * mm, f"第 {self._pageNumber} 页 / 共 {total} 页")
        if self._pageNumber > 1:
            self.drawRightString(A4[0] - 18 * mm, A4[1] - 9 * mm,
                                 "DSP 竞价强度与竞胜率评估特征调研（2026-11-30）")
        self.restoreState()


def style(name, **kw):
    defaults = dict(fontName="STSong-Light", fontSize=10, leading=15.5,
                    textColor=INK, spaceBefore=0, spaceAfter=0)
    defaults.update(kw)
    return ParagraphStyle(name, **defaults)


S_TITLE = style("title", fontSize=16.5, leading=23, textColor=NAVY, spaceAfter=4)
S_SUB = style("sub", fontSize=10, leading=15, textColor=GRAY, spaceAfter=2)
S_SMALL = style("small", fontSize=8.5, leading=12, textColor=GRAY, spaceAfter=2)
S_H1 = style("h1", fontSize=13.5, leading=18, textColor=NAVY, spaceBefore=10,
             spaceAfter=5, backColor=LIGHT, borderPadding=(2, 4, 3, 4))
S_H2 = style("h2", fontSize=11, leading=15, textColor=BLUE, spaceBefore=7, spaceAfter=2.5)
S_BODY = style("body", spaceAfter=4)
S_BULLET = style("bullet", spaceAfter=2.5, leftIndent=10, bulletIndent=2)
S_PTITLE = style("ptitle", fontSize=10, leading=14, textColor=NAVY, spaceAfter=1)
S_PMETA = style("pmeta", fontSize=8.5, leading=12, textColor=GRAY, spaceAfter=1.5)
S_TAKE = style("take", fontSize=9.5, leading=14, spaceAfter=6)
S_ABS = style("abs", fontSize=8.5, leading=12, textColor=GRAY, spaceAfter=4)
S_ABS_T = style("abst", fontSize=9.5, leading=13.5, textColor=NAVY, spaceBefore=3, spaceAfter=1)
S_CELL = style("cell", fontSize=8, leading=11, spaceAfter=0)
S_CELLB = style("cellb", fontSize=8, leading=11, textColor=BLUE, spaceAfter=0)
S_CELLH = style("cellh", fontSize=8.5, leading=11.5, textColor=NAVY, alignment=TA_CENTER,
                spaceAfter=0)

story = []


def h1(text):
    story.append(Paragraph(escape(text), S_H1))


def h2(text):
    story.append(Paragraph(escape(text), S_H2))


def p(text):
    story.append(Paragraph(escape(text), S_BODY))


def bullet(text):
    story.append(Paragraph(escape(text), S_BULLET, bulletText="-"))


def small(text):
    story.append(Paragraph(escape(text), S_SMALL))


def link(url, label=None):
    return f'<link href="{url}">{escape(label or url)}</link>'


def paper_block(pid, title, cat, date, note, takeaway):
    story.append(Paragraph(f'<link href="https://arxiv.org/abs/{pid}">[{pid}] {escape(title)}</link>', S_PTITLE))
    meta = f"{cat} · {date}"
    if note:
        meta += f" · {note}"
    meta += f" · abs: {link(f'https://arxiv.org/abs/{pid}')} · pdf: {link(f'https://arxiv.org/pdf/{pid}')}"
    story.append(Paragraph(meta, S_PMETA))
    story.append(Paragraph("要点：" + escape(takeaway), S_TAKE))


def abs_block(pid, title, text):
    story.append(Paragraph(f'<link href="https://arxiv.org/abs/{pid}">[{pid}] {escape(title)}</link>', S_ABS_T))
    story.append(Paragraph(escape(text), S_ABS))


def table(header_cells, rows, widths_mm):
    data = [[Paragraph(escape(c), S_CELLH) for c in header_cells]]
    for row in rows:
        data.append([Paragraph(escape(c), S_CELLB if i == 0 else S_CELL)
                     for i, c in enumerate(row)])
    t = Table(data, colWidths=[w * mm for w in widths_mm], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("GRID", (0, 0), (-1, -1), 0.4, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f6f9fc")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
    ]))
    story.append(t)
    story.append(Spacer(1, 4 * mm))


# ============================ 封面 ============================
story.append(Paragraph("DSP 广告主竞价强度与竞胜率评估特征调研", S_TITLE))
story.append(Paragraph("广告主侧可观测特征全景 · 竞胜率 / 市场价分布估计方法 · 指标落地清单", S_SUB))
small("调研时间 2026-11-30 · 基于论文库 bidding 主题 30 篇（本批新增 8 篇 bid shading / 竞胜价方向）"
      " · 报告原文 2026-11-30/01-bidding.md")
story.append(Spacer(1, 3 * mm))

p("目标：统计 DSP（需求方平台）中广告主可用于评估市场竞价强度、估计竞胜率（win rate / bid landscape）的特征，"
  "并按\"信息可见时机\"组织成可落地的特征清单；同时梳理对应的估计方法与指标。"
  "要点先置：广告主在单次竞价中能看到的信息是严格受限的——对手出价与市场价只在特定机制与胜负条件下部分可见，"
  "因此\"竞胜率估计\"本质上是对删失（censored）数据的统计建模问题。")

# ============================ 1 可见性框架 ============================
h1("1. 信息可见性框架：广告主到底能看到什么")
bullet("竞价前（每次请求都可见）：广告位、媒体、用户/设备上下文、底价、拍卖类型等请求级字段（OpenRTB 请求字段）。")
bullet("竞价后（只有赢了才可见）：成交价 / 获胜价（win notice 中的 AUCTION_PRICE 宏）；曝光、点击、转化反馈。")
bullet("历史聚合（可自建）：按任意特征分片统计的胜率、市场价分布、shading margin 等——所有\"强度指标\"都从这里派生。")
bullet("平台 / 第三方提供：平台直供的 bid landscape（各候选出价的胜率曲线）、竞对重叠类报告、SSP 代 shading 服务。")
p("一个必须牢记的机制差异：二价拍卖中成交价 = 第二高竞胜价（信息量大，可直接估计市场价分布）；"
  "一价拍卖中成交价 = 赢家自己的出价（对市场强度几乎零信息），因此一价下的强度估计只能靠"
  "\"输赢二元反馈 + 删失建模\"或 open（非删失）市场的特殊反馈 [2107.06650]。")

# ============================ 2 特征清单 ============================
h1("2. 特征清单（按可见时机分四类）")

h2("2.1 请求级特征（每次竞价可见，OpenRTB 字段）")
table(
    ["特征", "来源 / 字段示例", "对竞价强度的解读"],
    [
        ("底价 floor", "OpenRTB imp.bidfloor / bidfloorcur", "平台对流量价值的底线，最直接的强度信号；高底价 = 高预期竞争"),
        ("拍卖类型", "OpenRTB at（1=一价，2=二价）", "决定成交价的解读方式与 shading 策略（一价需 shading [2410.14864]）"),
        ("广告位属性", "imp.banner.w/h/pos、format、可见性", "首屏/视频/核心位竞争强；多广告位经济性差异 [2403.02607]"),
        ("媒体质量", "site/app 类别、域名、内容分类 cat、语言", "优质与高转化媒体竞价密度高（iPinYou 日志同构字段 [1407.7073]）"),
        ("时间结构", "小时 / 星期 / 节假日 / 大促日历", "竞争强度时序结构；大促期间预算激增 [2607.27265]"),
        ("地域", "device.geo、region、city", "高价值地域出价密度高；地域分片是胜率统计基本粒度"),
        ("设备环境", "设备类型 / OS / 浏览器 / 运营商 / 连接类型", "受众价值代理，影响对手竞价意愿（Notebook 实证: 设备类别 2 占主导）"),
        ("用户定向", "用户标签、兴趣、匿名 ID、频次", "定向人群重叠度即竞争强度；频次影响可用曝光池"),
        ("交易条件", "pmp.deals、wseat、cur、tmax", "Deal 竞价池特殊；币种与超时窗口影响出价空间"),
    ],
    [30, 52, 92],
)

h2("2.2 竞价后特征（胜者可见）")
table(
    ["特征", "可见条件", "强度 / 胜率用途"],
    [
        ("成交价 / 获胜价", "只有赢得竞价（win notice，AUCTION_PRICE 宏）",
         "二价：= 第二竞胜价，直接估计市场价分布 [1905.03028]；一价：= 自身出价，仅 open 市场可用 [2107.06650]"),
        ("支付-出价差 / shading margin", "赢时（成交价 - 出价）",
         "衡量出价过剩；margin 收窄 = 竞争加剧；WR 方法的核心利润目标 [2009.09259]"),
        ("输 / 赢标签", "每次竞价（包括输）",
         "二元反馈足以估计最强竞争出价（HoB）与胜率 [2605.09448][2304.13477]"),
        ("曝光 / 点击 / 转化", "赢且展示后",
         "校准价值侧模型，与胜率联合构成\"价值-成本\"双侧决策 [2009.09259]"),
        ("对手出价", "几乎永远不可见",
         "只能经删失回归 / 生存分析 / 生成模型反推——竞胜率估计的核心难点"),
    ],
    [36, 46, 92],
)

h2("2.3 自建聚合指标（历史统计派生）")
table(
    ["指标", "定义", "用途"],
    [
        ("分片历史胜率 win rate", "赢次数 / 参与次数（按时间×媒体×广告位×设备…分片）",
         "最直接的强度代理；logistic 出价利润建模的输入 [2009.09259]"),
        ("市场价分布统计量", "成交价的均值 / 中位数 / 分位数 / 方差",
         "bid landscape 的参数化基础 [1905.03028][2001.06587]"),
        ("win curve 形状 / 斜率", "胜率随候选出价变化的 CDF 曲线",
         "分布右移 = 强度上升；单峰假设在非凸剩余曲线下失效 [2508.06550]"),
        ("shading margin 序列", "(出价 - 成交价) / 出价 的时间序列",
         "竞争强度漂移监测；margin 持续缩小提示对手抬价"),
        ("参与-成交漏斗", "请求→响应→赢→展示→点击 各环节转化率",
         "定位瓶颈（竞争强度 vs 流量质量 vs 创意）"),
        ("非平稳漂移指标", "市场价分布的 Wasserstein 变差估计",
         "强度随环境漂移的自适应信号 [2604.03103]"),
        ("促销 / 事件标记", "大促日历、预算激增检测",
         "竞争形态切换（促销竞争设定）[2607.27265]"),
    ],
    [40, 58, 76],
)

h2("2.4 平台 / 第三方提供")
table(
    ["来源", "内容", "备注"],
    [
        ("平台直供 bid landscape", "各候选出价的胜率曲线", "LLM 竞价研究直接以它为输入 [2611.34068]；平台估计本身有偏，需审计"),
        ("SSP 代 shading 服务", "平台侧给出 shading 后报价", "自研 WR 方法比行业 SSP 服务高 4.3% 剩余 [2009.09259]"),
        ("竞对重叠报告（Google Ads auction insights 类）", "重叠率 / 排名高于对手比率 / 页首率",
         "行业通用的报告型强度信号（非逐次竞价级）"),
        ("Yahoo Webscope RTB 数据", "学术申请制的真实竞价数据", "博弈实证研究用它 [2512.15717]；需申请访问"),
        ("行业 benchmark", "CPM / CPC 分行业均值", "粗粒度校准参考，不能替代自有日志统计"),
    ],
    [44, 60, 70],
)

# ============================ 3 估计方法谱系 ============================
h1("3. 从特征到竞胜率：估计方法谱系（论文对应）")
bullet("删失建模 / 生存分析（二价基础）：KDD'15 \"Predicting Winning Price with Censored Data\"（经典，非 arXiv，"
       "复现库 wush978/KDD2015wpp）；DLF 用 RNN + 概率链式法则无分布假设建模 [1905.03028]；"
       "可扩展版本处理大规模流量 [2001.06587]。")
bullet("Win-rate 直接回归：WR 用改良 logistic 回归预测\"每个候选出价带来的利润\"，运行时可快速最大化；"
       "生产结果：曝光单价降至未 shading 的约 55%、比\"按最可能获胜价出价\"多 7% 利润、"
       "比行业 SSP shading 服务高 4.3% 剩余 [2009.09259]。")
bullet("一价深度分布网络：同时处理 open（非删失）与 closed（删失）一价拍卖，直接学习市场价分布；"
       "离线 + 在线 A/B 在剩余与 eCPX 上均优于 SOTA [2107.06650]。")
bullet("一价 ML shading：对非删失一价拍卖建模最优 shading，在主流 DSP 上离线 + 在线验证 [2009.01360]。")
bullet("分布鲁棒：对\"价值估计\"与\"竞争景观估计\"同时做 KL 模糊集 max-min 鲁棒 shading [2410.14864]。")
bullet("生成式：GBS 端到端自回归生成 shading 比率，规避两阶段方法的单峰假设与级联误差 [2508.06550]；"
       "measure-valued 凸优化 + Wasserstein 近端更新，显式条件于 domain / 广告位 / 设备 / 位置 [2509.10693]。")
bullet("多广告位：MEBS 多任务端到端 shading，GMV +7.01% [2403.02607]。")
bullet("博弈视角：少数者博弈（Minority Game）+ 聚类 + 方差尺度诊断，在 Yahoo Webscope 真实 RTB 数据上"
       "实证 shading 行为的策略适应性 [2512.15717]。")
bullet("只靠输赢二元反馈：Dual-LTE 置信度引导联合估计因果价值与 HoB [2605.09448]；对偶算法单边反馈 O(√T) [2304.13477]。")
bullet("平台直供 landscape 的使用与审计：直接读平台给的最优项都会跳过、偏向最高出价，需计算器审计兜底 [2611.34068]。")

# ============================ 4 落地指标清单 ============================
h1("4. 落地指标清单（建议直接工程化）")
bullet("胜率指标：分片 win rate（按 时间×媒体×广告位×设备×地域）；对低流量分片做分箱或收缩估计防噪声。")
bullet("市场价指标：二价下用成交价直接估计 CDF / 分位数；一价下用输赢标签 + 删失建模估计 HoB 分布 [2107.06650]。")
bullet("shading 强度指标：margin = (出价 - 成交价)/出价 的分布与趋势；目标区间按 WR 利润曲线动态定 [2009.09259]。")
bullet("win curve 指标：在候选出价网格上记录胜率曲线，监测曲线右移（强度上升）与形状变化（单峰假设失效）[2508.06550]。")
bullet("漂移指标：对市场价分布估计做滑动窗口 Wasserstein 距离，超过阈值触发重训 / 策略切换 [2604.03103]。")
bullet("事件指标：大促 / 节假日虚拟变量 + 平台预算激增检测，区分\"常规强度\"与\"促销竞争\" [2607.27265]。")
bullet("对照审计：对平台直供 landscape 做计算器对照与出价审计（跳过最优项、偏向最高出价是系统性问题）[2611.34068]。")

# ============================ 5 注意事项 ============================
h1("5. 使用建议与注意事项")
bullet("分片粒度与冷启动：过细分片样本不足导致胜率噪声大；建议层级分片 + 收缩 / 先验平滑，"
       "或按 ABPlanner 思路以历史 episode 为 prompt 快速适应 [2502.05187]。")
bullet("一价与二价的解读差异：一价成交价信息量为零，特征工程必须区分机制（OpenRTB at 字段），"
       "否则会把\"自己的出价\"当\"市场价\"训练模型。")
bullet("非平稳：市场价分布随时间漂移，静态模型必然失效；采用带变差刻画的在线算法 [2604.03103]。")
bullet("VAS-RAS 差距：离线统计出的强度与线上不一致（IBOO），需要在线探索或迭代离线 RL 修正 [2210.07006]。")
bullet("隐私与信号丢失：用户特征受隐私政策持续削减，评估特征可用性时需考虑信号丢失的鲁棒性 [2606.03878]。")
bullet("平台直供数据偏差：平台给的 landscape / 报告可作先验，不能直接信任，需自有日志交叉验证 [2611.34068]。")

# ============================ 6 本批论文清单 ============================
h1("6. 本批新增论文清单（8 篇，链接可点击）")
paper_block("2009.09259", "Bid Shading by Win-Rate Estimation and Surplus Maximization",
            "cs.GT", "2020-09-19", "生产实测",
            "WR：改良 logistic 回归预测各候选出价的利润；单价降至未 shading 的 55%、+7% 利润、"
            "比 SSP 服务 +4.3% 剩余。")
paper_block("2107.06650", "An Efficient Deep Distribution Network for Bid Shading in First-Price Auctions",
            "cs.GT", "2021-07-12", "KDD 2021 系",
            "深度分布网络直接学习一价市场价分布，同时处理 open / closed（删失）拍卖；剩余与 eCPX 双优。")
paper_block("2009.01360", "Bid Shading in The Brave New World of First-Price Auctions",
            "cs.GT", "2020-09-02", "",
            "面向一价转型的 ML shading，主流 DSP 离线 + 在线验证，稳健性优于既有方法。")
paper_block("2001.06587", "Scalable Bid Landscape Forecasting in Real-time Bidding",
            "cs.LG", "2020-01-18", "",
            "可扩展竞胜价分布学习；删失回归建模输掉的拍卖（出价作为未知胜价下界）。")
paper_block("2508.06550", "Generative Bid Shading in Real-Time Bidding Advertising",
            "cs.GT", "2025-08-06", "",
            "GBS：端到端自回归生成 shading 比率，规避两阶段单峰假设、级联误差与离散化缺陷。")
paper_block("2509.10693", "Learning Concave Bid Shading Strategies in Online Auctions via Measure-valued Proximal Optimization",
            "cs.LG", "2025-09-12", "",
            "measure-valued 凸优化 + Wasserstein 近端更新；显式条件于域名 / 广告位 / 设备 / 位置。")
paper_block("2512.15717", "Strategic Bid Shading in Real-Time Bidding Auctions in Ad Exchange Using Minority Game Theory",
            "econ.TH", "2025-12-02", "Yahoo Webscope 数据",
            "少数者博弈 + 聚类 + 方差尺度诊断，真实 RTB 数据上实证 shading 的策略适应行为。")
paper_block("2403.02607", "MEBS: Multi-task End-to-end Bid Shading for Multi-slot Display Advertising",
            "cs.GT", "2024-03-05", "",
            "多广告位端到端 shading（多任务），GMV +7.01%；多广告位经济性差异建模。")

# ============================ 7 附录 ============================
story.append(PageBreak())
h1("附录 A：本批 8 篇论文摘要（原文，英文）")
abs_block("2009.09259", "Bid Shading by Win-Rate Estimation and Surplus Maximization",
          "This paper describes a new win-rate based bid shading algorithm (WR) that does not rely on the "
          "minimum-bid-to-win feedback from a Sell-Side Platform (SSP). The method uses a modified logistic "
          "regression to predict the profit from each possible shaded bid price. The function form allows "
          "fast maximization at run-time, a key requirement for Real-Time Bidding (RTB) systems. We report "
          "production results from this method along with several other algorithms. We found that bid "
          "shading, in general, can deliver significant value to advertisers, reducing price per impression "
          "to about 55% of the unshaded cost. Further, the particular approach described in this paper "
          "captures 7% more profit for advertisers, than do benchmark methods of just bidding the most "
          "probable winning price. We also report 4.3% higher surplus than an industry Sell-Side Platform "
          "shading service.")
abs_block("2107.06650", "An Efficient Deep Distribution Network for Bid Shading in First-Price Auctions",
          "Since 2019, most ad exchanges and sell-side platforms (SSPs), in the online advertising industry, "
          "shifted from second to first price auctions. Due to the fundamental difference between these "
          "auctions, demand-side platforms (DSPs) have had to update their bidding strategies to avoid "
          "bidding unnecessarily high and hence overpaying. Bid shading was proposed to adjust the bid price "
          "intended for second-price auctions, in order to balance cost and winning probability in a "
          "first-price auction setup. In this study, we introduce a novel deep distribution network for "
          "optimal bidding in both open (non-censored) and closed (censored) online first-price auctions. "
          "Offline and online A/B testing results show that our algorithm outperforms previous state-of-art "
          "algorithms in terms of both surplus and effective cost per action (eCPX) metrics. Furthermore, "
          "the algorithm is optimized in run-time and has been deployed in industry.")
abs_block("2009.01360", "Bid Shading in The Brave New World of First-Price Auctions",
          "Online auctions play a central role in online advertising, and are one of the main reasons for "
          "the industry's scalability and growth. With great changes in how auctions are being organized, "
          "such as changing the second- to first-price auction type, advertisers and demand platforms are "
          "compelled to adapt to a new volatile environment. Bid shading is a known technique for "
          "preventing overpaying in auction systems that can help maintain the strategy equilibrium in "
          "first-price auctions, tackling one of its greatest drawbacks. In this study, we propose a machine "
          "learning approach of modeling optimal bid shading for non-censored online first-price ad "
          "auctions. We clearly motivate the approach and extensively evaluate it in both offline and online "
          "settings on a major demand side platform. The results demonstrate the superiority and robustness "
          "of the new approach as compared to the existing approaches.")
abs_block("2001.06587", "Scalable Bid Landscape Forecasting in Real-time Bidding",
          "In programmatic advertising, ad slots are usually sold using second-price (SP) auctions in "
          "real-time. The highest bidding advertiser wins but pays only the second-highest bid (known as the "
          "winning price). In SP, for a single item, the dominant strategy of each bidder is to bid the true "
          "value from the bidder's perspective. However, in a practical setting, with budget constraints, "
          "bidding the true value is a sub-optimal strategy. Hence, to devise an optimal bidding strategy, it "
          "is of utmost importance to learn the winning price distribution accurately. Moreover, a demand-side "
          "platform (DSP), which bids on behalf of advertisers, observes the winning price if it wins the "
          "auction. For losing auctions, DSPs can only treat its bidding price as the lower bound for the "
          "unknown winning price. In literature, typically censored regression is used to model such "
          "partially observed data. A common assumption is the winning price follows a log-normal "
          "distribution. In this paper, we propose a scalable framework for the winning price forecasting, "
          "by combining distribution regression and multi-task learning.")
abs_block("2508.06550", "Generative Bid Shading in Real-Time Bidding Advertising",
          "Bid shading plays a crucial role in Real-Time Bidding (RTB) by adaptively adjusting the bid to "
          "avoid advertisers overspending. Existing mainstream two-stage methods, which first model bid "
          "landscapes and then optimize surplus using operations research techniques, are constrained by "
          "unimodal assumptions that fail to adapt for non-convex surplus curves and are vulnerable to "
          "cascading errors in sequential workflows. Additionally, existing discretization models of "
          "continuous values ignore the dependence between discrete intervals, reducing the model's error "
          "correction ability, while sample selection bias in bidding scenarios presents further challenges "
          "for prediction. To address these issues, this paper introduces Generative Bid Shading (GBS), "
          "which comprises two primary components: 1) an end-to-end generative model that utilizes an "
          "autoregressive approach to generate shading ratios by stepwise modeling; and 2) a novel training "
          "strategy based on an actor-critic framework with an auxiliary loss for sample selection bias "
          "correction.")
abs_block("2509.10693", "Learning Concave Bid Shading Strategies in Online Auctions via Measure-valued Proximal Optimization",
          "This work proposes a bid shading strategy for first-price auctions as a measure-valued "
          "optimization problem. We consider a standard parametric form for bid shading and formulate the "
          "problem as convex optimization over the joint distribution of shading parameters. After each "
          "auction, the shading parameter distribution is adapted via a regularized Wasserstein-proximal "
          "update with a data-driven energy functional. This energy functional is conditional on the "
          "context, i.e., on publisher/user attributes such as domain, ad slot type, device, or location. "
          "The proposed algorithm encourages the bid distribution to place more weight on values with higher "
          "expected surplus, i.e., where the win probability and the value gap are both large. We show that "
          "the resulting measure-valued convex optimization problem admits a closed form solution. A "
          "numerical example illustrates the proposed method.")
abs_block("2512.15717", "Strategic Bid Shading in Real-Time Bidding Auctions in Ad Exchange Using Minority Game Theory",
          "Traditional auction theory posits that bid value exhibits a positive correlation with the "
          "probability of securing the auctioned object in ascending auctions. However, under uncertainty "
          "and incomplete information, as is characteristic in real-time advertising markets, truthful "
          "bidding may not always represent a dominant strategy or yield a Pure Strategy Nash Equilibrium. "
          "Real-Time Bidding (RTB) platforms operationalize impression-level auctions via programmatic "
          "interfaces, where advertisers compete in first-price auction settings and often resort to bid "
          "shading, i.e., strategically submitting bids below their private valuations to optimize payoff. "
          "This paper empirically investigates bid shading behaviors and strategic adaptation using "
          "large-scale RTB auction data from the Yahoo Webscope dataset. Integrating Minority Game Theory "
          "with clustering algorithms and variance-scaling diagnostics, this study systematically "
          "characterizes the bidding strategies of different agent types.")
abs_block("2403.02607", "MEBS: Multi-task End-to-end Bid Shading for Multi-slot Display Advertising",
          "Online bidding and auction are crucial aspects of the online advertising industry. Conventionally, "
          "there is only one slot for ad display and most current studies focus on it. Nowadays, multi-slot "
          "display advertising is gradually becoming popular where many ads could be displayed in a list and "
          "shown as a whole to users. However, multi-slot display advertising leads to different "
          "cost-effectiveness. Advertisers have the incentive to adjust bid prices so as to win the most "
          "economical ad positions. In this study, we introduce bid shading into multi-slot display "
          "advertising for bid price adjustment with a Multi-task End-to-end Bid Shading (MEBS) method. We "
          "prove the optimality of our method theoretically and examine its performance experimentally. "
          "Through extensive offline and online experiments, we demonstrate the effectiveness and efficiency "
          "of our method, and we obtain a 7.01% lift in Gross Merchandise Volume (GMV).")

h1("附录 B：本报告引用的库内与外部文献")
bullet("库内 bidding 主题 30 篇见 2026-11-30/01-bidding.md；本报告正文以 arXiv 编号直接引用。")
bullet("外部经典（非 arXiv）：Wu 等, \"Predicting Winning Price in Real Time Bidding with Censored Data\", "
       "KDD 2015（复现库 " + link("https://github.com/wush978/KDD2015wpp") + "）；"
       "OpenRTB 2.6 规范（请求字段与 win notice 宏，" + link("https://github.com/InteractiveAdvertisingBureau/openrtb2.x/blob/main/2.6.md") + "）；"
       "Yahoo Webscope 数据计划（学术申请制，见 [2512.15717]）。")
bullet("数据集口径说明：正文特征字段以 OpenRTB 规范与 iPinYou 日志字段 [1407.7073] 为参照；"
       "平台报告型特征（auction insights 类）为行业通用实践，非论文来源。")

doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    leftMargin=18 * mm, rightMargin=18 * mm,
    topMargin=16 * mm, bottomMargin=18 * mm,
    title="DSP 广告主竞价强度与竞胜率评估特征调研",
    author="Binks",
    subject="win rate / bid landscape / competition intensity features",
)
doc.build(story, canvasmaker=NumberedCanvas)
print(f"PDF written: {OUT}")
