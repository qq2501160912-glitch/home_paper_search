# home_paper_search

个人 arXiv 论文阅读记录与专题研究综述库，由本地 `arxiv-paper-log` skill 生成并同步。

## 目录结构

```
home_paper_search/
  2026-10-23/
    01-diffusion-policy.md          # <两位序号>-<主题>.md
    08-large-language-model.md      # 一次检索/保存批次的论文表 + 摘要
    ...                             # 同目录下另有 transformer、推荐、MIMO 等批次
  2026-10-25/
    00-reinforcement-learning-survey.md   # 专题综述（Markdown 摘要）
    errata.md                             # 该综述的审读勘误
    assets/
      reinforcement-learning-survey.pdf   # 全文 PDF
  2026-10-26/
    00-dsp-bidding-algorithms.md          # 广告 DSP 出价算法综述
    01-bid-shading.md                     # 论文批次：一价下出价折扣
    02-auto-bidding.md                    # 论文批次：自动出价
    03-conversion-rate-prediction.md      # 论文批次：CVR 预估
    04-ctr-prediction.md                  # 论文批次：CTR 预估
    05-rtb-buy-side-survey.md             # 实时竞价（RTB）买入侧全链路综述
    assets/
      dsp-bidding-algorithms.pdf
      rtb-buy-side-survey.pdf|.docx       # 买入侧综述全文（Markdown 版另附）
      rtb_sim.py                          # 该综述的四组仿真脚本
  2026-10-30/
    00-dsp-bidding-response-strategy.md   # DSP 竞价应对策略：反馈调整、控制闭环与落地路径
    dsp-bidding-response-strategy.pdf     # 该报告全文 PDF（19 页，公式 KaTeX 渲染）
    assets/
      bid_strategy_toolkit.py             # 该报告的完整可运行实现（删失估计/折价/控制器 + 五个实验）
      make_figures.py                     # 图表生成脚本
      katex_render.js                     # 公式渲染（调用本地 KaTeX，用 node 运行）
      build_pdf.py                        # HTML + Headless Chrome 导出 PDF
      fig1..fig5-*.png                    # 报告引用的五张图
  2026-11-06/
    00-ad-platforms-dsp-uac-survey.md     # 主流广告平台与竞价市场博弈综述（DSP / UAC）
    ad-platforms-dsp-uac-survey.pdf       # 该报告全文 PDF（19 页，含 5 张仿真图）
    assets/
      roi_bidding_sim.py                  # 五个可复现仿真实验（ROI 约束/竞争/预估偏差/博弈/可行域）
      build_pdf.py                        # Markdown → PDF（WeasyPrint + 中文字体）
      figures/fig1..fig5-*.png            # 报告引用的五张图
      research/DSP-2026-研究备忘.md        # 支撑本报告的 DSP 市场调研原始备忘
  2026-11-18/
    00-first-price-market-competition.md  # 一价竞价竞争强度：37 因子 + 28 个新因子 + 40 张方法卡 + 15 个实验
    assets/
      shade_math.py                       # 解析量级表（四族竞争价分布 -> 弹性 -> 折价因子）
      sim_market.py                       # 三组可复现仿真（折价决策/因子系数偏误/竞争-折价弹性）
  2026-12-02/
    00-prediction-error-ceiling-credibility.md   # 误差上限与可信度：从房价到 DSP 最低竞胜价
    assets/
      error_ceiling_toolkit.py            # 误差下限估计工具箱（Cover-Hart/重复观测/幂律/保形/ACI/删失 Tobit/CUSUM），九组实验
      make_figures.py                     # 生成报告引用的 5 张 SVG 图
      figures/fig1..fig5-*.svg            # 误差解剖、学习曲线、保形覆盖率、选择偏差、漂移检测
```

每个 `.md` 是一次检索/保存的批次报告，包含论文表格与完整摘要；
`NN-<主题>.md` 中的专题综述多数另附 `assets/` 下的 PDF 全文；个别篇目（如 2026-11-18）为纯 Markdown + 可运行脚本，未构建 PDF。

## 专题综述

| 日期 | 标题 | 材料 |
|---|---|---|
| 2026-10-25 | 强化学习：从试错学习到推理智能 | [摘要](2026-10-25/00-reinforcement-learning-survey.md) · [PDF 全文](2026-10-25/assets/reinforcement-learning-survey.pdf)（116 页，79 条参考文献）· [勘误](2026-10-25/errata.md) |
| 2026-10-26 | 主流广告 DSP 的出价策略与预算分配算法 | [正文](2026-10-26/00-dsp-bidding-algorithms.md) · [PDF 全文](2026-10-26/assets/dsp-bidding-algorithms.pdf)（17 页，20 条核心参考文献） |
| 2026-10-26 | 实时竞价（RTB）买入侧全链路技术综述：从流量、预估到出价与度量 | [正文](2026-10-26/05-rtb-buy-side-survey.md) · [PDF 全文](2026-10-26/assets/rtb-buy-side-survey.pdf)（19 页，32 条参考文献，含 4 组仿真） |
| 2026-10-30 | DSP 竞价应对策略调研：算法方向、工业实践与落地路径 | [正文](2026-10-30/00-dsp-bidding-response-strategy.md) · [PDF 全文](2026-10-30/dsp-bidding-response-strategy.pdf)（19 页，公式 KaTeX 渲染）· [配套代码](2026-10-30/assets/bid_strategy_toolkit.py)（删失估计 / 折价 / 控制器，5 组仿真，仅依赖 numpy） |
| 2026-11-06 | 主流广告平台与竞价市场博弈综述：DSP / UAC 深度调研 | [正文](2026-11-06/00-ad-platforms-dsp-uac-survey.md) · [PDF 全文](2026-11-06/ad-platforms-dsp-uac-survey.pdf)（19 页，含 5 张仿真图）· [配套代码](2026-11-06/assets/roi_bidding_sim.py)（5 组仿真，仅依赖 numpy） |
| 2026-11-18 | 一价竞价中的市场竞争强度：可解释因子、量级与只用市场信息的博弈策略 | [正文](2026-11-18/00-first-price-market-competition.md)（37 个因子 + 28 个新因子、56 篇文献、三轴分类、40 张方法卡、15 个实验）· [解析脚本](2026-11-18/assets/shade_math.py) · [仿真](2026-11-18/assets/sim_market.py)（三组实验，仅标准库） |
| 2026-12-02 | 预测任务的误差上限与可信度：从房价预测到 DSP 最低竞胜价的评估方法论 | [正文](2026-12-02/00-prediction-error-ceiling-credibility.md)（四种"上限"的区分、六类下限估计器、截断偏差与删失 Tobit、时间维度协议、单条可信度规范）· [工具箱](2026-12-02/assets/error_ceiling_toolkit.py)（九组实验，仅标准库）· [绘图](2026-12-02/assets/make_figures.py)（5 张 SVG） |

## 同步方式

在本机 DSH 会话中说出「更新github论文库」，会自动把新增的 Markdown 文件提交并推送到本仓库。

## 复现 PDF

`2026-10-30` 的 PDF 由 Markdown 直接构建（公式用 KaTeX 服务端渲染并内嵌字体，中文用微软雅黑）：

```bash
cd 2026-10-30/assets
node katex_render.js     # 渲染公式 -> math_resolved.md + katex_fonts.css（中间产物，不入库）
python build_pdf.py      # 拼 HTML + Headless Chrome 导出 PDF
```

修改 Markdown 后重跑这两步即可更新 PDF；`katex_fonts.css` 与 `math_resolved.md` 已列入 `.gitignore`。

## 说明

- 内容只包含论文元数据、公开摘要与自撰综述，不含个人隐私。
- 源数据保存在本地 `papers/papers.jsonl`，本仓库只是发布副本。
- 综述中的效应量均标注证据等级；勘误文件记录历次审读发现的问题与更正。

## 三域全景学习报告（2026-12-03）

`三域全景学习报告/` —— 搜索、推荐、广告三域全景学习报告（教材级）：

| 文件 | 说明 |
|---|---|
| 搜索_推荐_广告_三域学习报告.md | 主报告 v2.1：4 部分 15 章 + 4 附录，含 40 题自测题库与修订记录 |
| 搜索_推荐_广告_三域学习报告.pdf | 主报告 PDF 版（69 页，WeasyPrint 生成，含页码） |
| 搜索_推荐_广告_三域学习报告_核验检查报告.md | 独立核验报告：结构/交叉引用/论文 ID/格式四项核验与遗留说明 |
| search_advertising_paper_map.md | 广告域学术笔记（80+ 篇论文地图 + 来源清单） |
| search_ads_research_notes.md | 广告域工业调研笔记（10 大主题 + 71 条来源） |
| 搜索领域调研笔记.md | 搜索域调研笔记（9 大主题 + 25 个已核实 arXiv ID） |
| 推荐系统调研笔记.md | 推荐域调研笔记（10 大主题 + ID 核实表 + 37 条来源） |
