# 搜索广告 / 赞助搜索（Sponsored Search）工业界实践 · 研究笔记

> 调研方式：web_search 多组中英文关键词 + 关键页面 web_fetch（Google support、知乎、微信公众号部分页面抓取失败，已用其他来源补齐）。
> 说明：本笔记为研究资料汇总，每条关键信息尽量注明来源 URL；完整来源清单见文末。

---

## 1. 业务模式与生态

### 1.1 三方博弈与商业模式本质
- 搜索广告是「广告主—平台—用户」三方生态：用户在搜索框中表达明确需求（强意图流量），广告主通过出价+物料（关键词、创意、落地页）表达供给，平台将需求与服务匹配并完成计费。百度凤巢把广告定义为「连接需求与服务的桥梁」，并提出「供给侧是搜索广告商业生态的天花板」——优质供给不变时，任何单维优化（削 Badcase / 奖励 Goodcase）都会很快触顶，因此需要通过效果激励 + AIGC 降低广告主生产优质物料的成本，驱动优质内容正循环（来源：[百度凤巢大模型与搜索广告满意度设计实践，IT168](https://server.it168.com/a2023/0814/6817/000006817037.shtml)）。
- 广告是搜索引擎公司的核心收入来源（MOBIUS 论文原文：「advertising has been the main revenue source for all major commercial search engine firms」）（来源：[MOBIUS KDD'19 ar5iv](https://ar5iv.labs.arxiv.org/html/2409.03449)）。
- 传统固定出价系统本质是「粗粒度流量区分和匹配」，缺陷：(1) 单一固定出价应对连续多变的流量导致经济效率低下；(2) 单纯最大化 eCPM 的排序过于追求短期商业利益，无法调控用户体验、商家利益、GMV 等长期生态指标（来源：[阿里妈妈 OCPC KDD2017 解读，阿里云开发者社区](https://developer.aliyun.com/article/111420)）。

### 1.2 计费模式谱系（CPM → CPC → CPA → OCPC/OCPM）
- 定价模式决定「广告主为何出价、为何付费」：CPM 为展示出价付费；CPC 为点击出价付费；CPA 为转化出价付费；OCPC/OCPM 由 Facebook 最先引入——**按转化（动作）出价、仍按点击/展示付费**，兼具 CPA「直接为转化出价」的优点与 CPC/CPM「结算可审计」的优点，现被 Google、Meta、TikTok、淘宝等主流平台普遍采用；纯 CPA 因站外场景下转化上报可被广告主操纵而被多平台限制或禁用（来源：[OCPC 经济学分析 KDD'24, ar5iv](https://ar5iv.labs.arxiv.org/html/2405.14279)）。
- 该论文的机制性结论（可支撑「商业模式本质」论述）：
  - 站内场景（in-site，如 Amazon/淘宝，平台能自己观测转化）与站外场景（out-site，如 Facebook，转化发生在平台外）是关键分野；
  - OCPC 能替代 CPA：站外场景下广告主有动机在 CPA 下少报转化，而在 OCPC 下保持真实上报仍有激励，因此 OCPC 在更宽的站外场景下依然成立；
  - OCPC vs CPC：OCPC 能给广告主更高收益从而吸引更多广告主进入（提升平台收益）；但若广告主外部选项弱、必定留在本平台，CPC 反而可能给平台更高收益；
  - 平台建议：用户价值高时选平台收益更高的模式，反之选更能吸引广告主的模式；可开发介于点击与转化之间的新型出价标的（来源：同上）。
- 计费历史沿革（GSP 计费细节见第 5 节）：
  - 1998-02：GoTo.com（Idealab/Bill Gross）在 TED 发布 PPC 模式，按出价排序并收出价（广义一价），引发广告主一分钱螺旋压价（锯齿状出价）；
  - 2000-10：Google 推出 AdWords（CPM 计费）；2002-02：AdWords Select 改 CPC + 二价计费；2002 年内加入质量加权排序（低出价但相关性高的广告可胜过高出价广告）；
  - 2003：Yahoo 收购 Overture（原 GoTo）；2007：Yahoo 改加权 GSP（来源：[PPC Land: Explaining Max CPC](https://ppc.land/max-cpc/)）。

### 1.3 关键业务指标口径（详见第 8 节）
- 平台侧：CPM（千次展现收入）= CTR × ACP；商家侧：GPM（千次展现 GMV）、ROI、CVR；体验侧：CTR、不相关比例（来源：[MOBIUS](https://ar5iv.labs.arxiv.org/html/2409.03449)、[阿里 OCPC 解读](https://developer.aliyun.com/article/111420)）。

---

## 2. Query 理解

### 2.1 三大核心信号与整体定位
- 美团搜索把 Query 理解信号归纳为三个最核心信号：**查询改写（控制召回语法文本）、NER（控制检索域）、意图识别（控制召回相关性、业务分流与产品形态）**（来源：[美团搜索中查询改写技术的探索与实践](https://tech.meituan.com/2022/02/17/Exploration-and-Practice-of-Query-Rewriting-in-Meituan-Search.html)）。
- 阿里云 OpenSearch 的 Query Planner 定义：对 Query 做智能分析（分词、纠错、改写、扩展等），改写后再执行检索与排序（来源：[阿里云 OpenSearch 最佳实践 PDF](http://docs-aliyun.cn-hangzhou.oss.aliyun-inc.com/pdf/opensearch-best-practice-cn-zh-2020-08-21.pdf)）。

### 2.2 查询改写/扩展要解决的四类语义鸿沟（美团实践，广告可直接复用）
1. 语义拓展：同义词/下位词/大小写数字繁简（理发↔剪发/造型/发艺）；
2. 用户表达 vs 商家表达 Gap（「学吉他」↔「吉他培训」）；
3. 场景拓展（「摘草莓」→「草莓园」）；
4. 多字少字/纠错（「房屋扫」→「家政保洁」）与时效性网红概念（「冬日四件套」）。（来源：[美团查询改写](https://tech.meituan.com/2022/02/17/Exploration-and-Practice-of-Query-Rewriting-in-Meituan-Search.html)）

### 2.3 离线候选挖掘方法（美团总结，工业界通用）
- 搜索日志挖掘：点击共现（两 Query 点击同一 Document）、Session 内改写序列挖掘、词对齐（字/拼音/结构对齐，借鉴翻译思想）、商户/商品内 SEO 文本；
- 图方法：SimRank++（改进构图：边权用点击次数×点击率 Wilson 平滑；Session 改写 Query 也作节点）——数据量 +30%、准确率 72%→83%；DeepWalk 随机游走可传递间接关系；
- 语义向量：word2vec/Doc2Vec/Session 序列上下文、fastText 处理 OOV、LSH 找相似词、DSSM 双塔、Sentence-BERT/SimCSE + Faiss 在亿级候选池检索（产出千万~亿级改写对）。（来源：同上）

### 2.4 语义判别模型
- MT-BERT（美团语料继续预训练）做句间关系判别 + NMT 协同训练（互相产数据迭代 3 轮收敛），最终「四阶段训练」：无监督 continue train → 半监督 co-training → 高质量人工负例 → 人工标注 fine-tune，准确率达 94%+；针对同位词噪声（大提琴↔小提琴）用「如 A、B、C 等」句式 Pattern 挖负例；
- 商品领域单独训练判别模型：R-Drop + Child-tuning（F1 +2.5PP）、图向量（GCN/GAT，构图节点为召回商品实体）融入 BERT（F1 +1.6PP）。（来源：同上）

### 2.5 在线服务形态（四级流水）
1. 高精度词典改写（注意上下文：如「百姓大药房」不能被「平民」替换）；
2. SMT 统计翻译改写 + XGBoost 排序模型（语义特征 + 地域/流行性特征，取 Top3）；
3. 强化学习优化的 NMT 生成式改写：把大搜召回日志 + BERT 语义判别当 Environment，NMT 当 Agent，Reward = 召回商户交叉度 + 语义相似度加权（引入 Coverage 机制解决过翻、编辑距离惩罚解决漏翻；离线准确率 69%→87%），解决长尾自然语言 Query（「染发剂哪里买」→「染发剂」）；
4. 在线向量化召回（模糊改写）：双塔 + Random/Batch/Hard 负采样 + BCE Loss，Faster-Transformer FP16 加速、Query 向量缓存、自研 Antler 向量引擎（基于 Faiss，支持 IVFFlat/HNSW/标量过滤），前置意图分流（仅在商户意图且文本召回无结果时调用）。
- 规模数据：美团 App 搜索改写流量占比约 73%、点评 67%；改写服务高峰期 QPS 6 万/秒；该能力平台化后供搜索广告等业务使用（来源：同上）。
- 百度也公开过「同义变换在百度搜索广告中的应用」（知乎）与 WWW'26 论文「Accurate and Efficient Personalized Query Rewriting in Baidu Search」（来源：[知乎](https://zhuanlan.zhihu.com/p/441025735)、[ACM DL](https://dl.acm.org/doi/abs/10.1145/3774904.3792815)）。
- 搜索广告场景的特殊性（百度凤巢）：广告主不做 SEO，落地页标题常失真（某电商 3000 万营销页标题全是「APP下载，很多好货等你来」），点击信号不代表相关性（CPC 计费下有复杂 CTR 优化），因此必须深入落地页长文本建模 query→落地页相关性（来源：[IT168 凤巢](https://server.it168.com/a2023/0814/6817/000006817037.shtml)）。

---

## 3. 广告召回

### 3.1 漏斗架构与召回定位
- 经典三层漏斗：匹配层（从数十亿广告候选召回数百条）→ 粗排 → 精排。百度旧系统匹配层目标只优化相关性（max 平均 relevance），精排层优化 CPM/ROI 等商业指标；**两阶段目标割裂导致商业收益损失**（精排发现很多高相关广告 CPM 不高、无法展示），由此催生 MOBIUS（来源：[MOBIUS KDD'19](https://ar5iv.labs.arxiv.org/html/2409.03449)）。
- 阿里妈妈：召回阶段广告库规模在**千万量级**，以**多路召回**为主（各路分数不可比）：树结构全库检索 TDM、向量近邻检索、基于用户行为触发的相似广告召回等（来源：[AI大咖谈：阿里粗排层设计与实现（COLD 访谈），腾讯云](https://cloud.tencent.com.cn/developer/article/1833586)）。

### 3.2 关键词匹配方式（广告主侧召回控制）
- 百度搜索推广三种匹配模式：**精确匹配**（搜索词与关键词完全一致或语义高度一致）、**短语匹配**（搜索词包含关键词或语义相关）、**智能匹配**（系统按相关性自动拓词，最宽泛）；实践建议「分层搭配」：核心词精确、通用词短语、长尾词智能 + 否定关键词治理无效流量 + 搜索词报告闭环（来源：[百度营销：搜索推广匹配模式怎么选](https://pd.baidu.com/case/c1/21842.html)）。
- Google 侧：exact / phrase / broad 匹配；Google 已在收紧手动控制——「Exact match keywords won't block broad match in AI Max」（来源：[Search Engine Land](https://searchengineland.com/google-exact-match-keywords-wont-block-broad-match-in-ai-max-466323)）。

### 3.3 向量召回与索引技术（MOBIUS-V1，KDD'19）
- 目标：让匹配层直接预测数十亿 query-ad 对的 CTR（max Σ CTR×Bid，s.t. 平均相关性 ≥ 阈值），即把 CPM 作为召回的额外优化目标；
- 挑战与解法：
  - 长尾冷启动（高频 query/ad 导致无关对也预测高 CTR）→ **Active Learning 教师-学生框架**：数据增广器对 query 集合 × ad 集合做 cross join，由旧匹配层「相关性判别器」当老师筛出低相关对，学生 3 分类模型（click/unclick/bad）学习识别「低相关但高 CTR」的 bad case；训练集 80B 样本、测试集 10B；
  - 检索效率 → ANN/MIPS + **OPQ（Optimized Product Quantization）压缩**：embedding 分三段做子向量量化（如每段 10³ 个 centroid 可支撑十亿级 multi-index）；对比实验：原始向量 ANN+ReRank 覆盖 7.3%、平均响应 120ms（top3% 高 CPM 广告）、内存 100%；OPQ 压缩码+MIPS 覆盖 40.5%、响应 30ms（top3% 降至 16ms？论文表为 30ms/16ms）、内存 5%；
- 线上效果（全量 7 天监控）：百度 App CPM +3.8%、CTR +0.7%、ACP +2.9%；PC 搜索 CPM +3.5%、CTR +1.0%、ACP +2.2%（来源：[MOBIUS ar5iv](https://ar5iv.labs.arxiv.org/html/2409.03449)）。
- 百度凤巢 2013 年起即使用「超高维、超大规模」稀疏 DNN 做 CTR 预估（同上）。
- 索引技术的通用谱系：倒排/空间划分树（ANNOY）、随机哈希、量化（PQ/OPQ）、MIPS（加权余弦可转化为 MIPS：cos(x,y)·w = (x/‖x‖)ᵀ(y·w/‖y‖)）（来源：同上）。

### 3.4 生成式召回（大模型时代）
- **腾讯广告（混元大模型生成式召回，业界首个落地的展示广告生成式召回）**：
  - 三大问题：无 query 如何表达意图；LLM 自然语言语义与广告协同语义如何对齐；LLM 高成本高延迟如何满足 ROI 约束；
  - 方案：Prompt Engineering + SFT + DPO 精调混元基座；以广告 3.0 的「营销对象」（每条广告都有的结构化信息，粒度适中、生命周期长）作为桥接；用混元 embedding 抽取营销对象文本表征（优于 E5 large instruct/bge-m3/BERT）；**语义 ID（Semantic IDs）**：RQ-VAE 四层码表编码全部营销对象，每层 256 节点、碰撞率 4.06%（末层扩展解决冲突），组织成 Trie 前缀树做**限制性解码（Constrained Beam Search）**保证输出命中在投广告；DPO 用精排 eCPM 构造 chosen/reject 对注入商业价值偏好；
  - 工程：LLM 推理 50–500ms 不适合在线 → **近线推理**（用户下次请求时使用）；TensorRT-LLM kernel 优化（softmax kernel float4 向量化访存、finalize kernel 多 block 并行）、smooth-quant/fp8 w8a8c8 量化（搜索广告场景 +50% 性能）、Redis 全局计数 proxy 负载均衡（集群负载达理论值 90%+）；新增语义 ID 词表两阶段微调（先冻结原参数只训新词表）；用户 ARPU 分层优先对高价值用户推理；实验效率 +7.5 倍；
  - 效果（微信视频号）：GMV normal +0.69%、曝光转化率 +0.52%；已上线 200+ 文本特征（来源：[腾讯广告基于混元大模型的生成式召回落地实践，IT168 转载](https://m.it168.com/articleq_6866060.html)，原文见微信公众号 [mp.weixin.qq.com/s/RQwiCqWxU5vSI2szqoiDXA](https://mp.weixin.qq.com/s/RQwiCqWxU5vSI2szqoiDXA)）。
- **快手搜索广告 UniGD（生成-判别一体化检索）**：
  - 问题：生成式检索与独立相关性模型级联导致目标割裂、表征更新滞后、长尾/新广告打分偏移；
  - 三个模块：**CAM**（冻结分层码本，新广告获得 SID 即可经码本重建表征，免在线编码器，缓解冷启动）、**HAM**（短视频/商品/直播三类广告共享骨干但各有独立码本与生成头，并行 beam search）、**CAGE**（生成与判别梯度冲突协调）；
  - 一周在线 A/B（数亿广告候选）：广告收入 +5.8%、曝光 +3.1%、长尾广告曝光 +16.8%、新广告曝光 +24.6%、不相关比例 6.8%→5.8%、链路耗时 13.0ms→8.7ms（-33.1%）（来源：[量子位 via ZAKER：快手搜索广告落地生成式检索新范式 UniGD](http://app.myzaker.com/news/article.php?pk=6aaa62d38e9f09248309a35d&f=normal)，论文 [arXiv 2608.03150](https://arxiv.org/abs/2608.03150)）。
- 相关研究：LLM/DNN 混合匹配-过滤-排序的电商搜索广告检索（WWW'25）、百度 BAAI 生成式召回大模型工业落地（来源：[ACM DL](https://dl.acm.org/doi/10.1145/3805712.3808470)、[BAAI](https://hub.baai.ac.cn/view/51060)）。

---

## 4. 排序

### 4.1 级联排序架构（召回→粗排→精排→重排）
- 阿里妈妈展示广告的数字（COLD 作者访谈）：召回（千万级库、多路）→ 粗排（**上万条 → 上百条，实时性约束十几 ms 以内**，含过滤逻辑）→ 精排（复杂深度模型，多目标预估 CTR/收藏加购/成交 + 调价模块 + 打散重排）。「精排是火车头，是效果天花板」（来源：[腾讯云 COLD 访谈](https://cloud.tencent.com.cn/developer/article/1833586)）。
- 趋势：分久必合——召回用排序方式全库打分、粗排与精排联合训练/蒸馏；难点是**样本选择偏差**（前链路训练空间与推理空间不一致）与算力/RT 控制（来源：同上）。
- 百度凤巢：性能约束下拆精排/粗排，粗排用**双塔**（query encoder 与 doc encoder 解耦，m×n 变 m+n，且可离线预存一侧向量）；精排信息完备（来源：[IT168 凤巢](https://server.it168.com/a2023/0814/6817/000006817037.shtml)）。

### 4.2 粗排系统 COLD（DLP-KDD 2020 Best Paper）
- 思路：不限制模型结构（拼接 embedding → 7 层全连接 + 交叉特征），**实时训练、实时打分**（小时级更新，对数据分布变化与新广告冷启动友好），算法-系统 Co-Design；
- 工程优化：并行打分（广告间独立，多线程+GPU+达摩院 NPU）、行列转化（同 feature group 连续存储，MKL/SIMD 加速）、Float16 + MPS（QPS 近 2 倍）；
- 训练链路：阿里自研「星云 ODL」实时数据流（底层 Blink=内部 Flink）+ 自研深度训练框架 XDL；
- 与知识蒸馏不冲突：COLD 与精排联合训练/蒸馏可进一步提效（来源：[腾讯云 COLD 访谈](https://cloud.tencent.com.cn/developer/article/1833586)；知乎解读 [zhuanlan.zhihu.com/p/186320100](https://zhuanlan.zhihu.com/p/186320100)）。

### 4.3 CTR/CVR 预估模型演进
- 传统：贝叶斯/特征工程 → 大规模稀疏 DNN（百度凤巢 2013 起；「超高维离散特征 + DNN embedding + sparse table + 参数服务器」范式）（来源：[MOBIUS](https://ar5iv.labs.arxiv.org/html/2409.03449)、[IT168 凤巢](https://server.it168.com/a2023/0814/6817/000006817037.shtml)）。
- 业界公认里程碑：LR → GBDT+LR（Facebook）→ FM/FFM → 深度模型 DIN（阿里妈妈 KDD2018，注意力机制建模用户历史行为与候选广告关系，被称开篇之作）（来源：[腾讯云 KDD2021 阿里妈妈解读](https://cloud.tencent.com.cn/developer/article/1842747)）；DIEN（兴趣演化，阿里）；Google 侧 FTRL-Proximal 稀疏在线学习（来源：[Google Ad Click Prediction a View from the Trenches, KDD2013 PDF](https://www.dropbox.com/scl/fi/s6onrnbszgfbjfjhn3hmv/Google-Ad-Click-Prediction-a-View-from-the-Trenches.pdf?rlkey=8d6cgswn6spg8lz3sdt75difw&e=1&dl=0)）；阿里自研 MLR（混合逻辑回归，支撑 pCTR，见 OCPC 论文解读）。
- 位置偏差（position bias）：点击概率受展示位置影响，需在 CTR 建模中显式建模/校准，否则排序与预估失真；代表性工作如 RecSys'20 位置偏差建模与校准（来源：[ACM DL 10.1145/3383313.3412241](https://dl.acm.org/doi/pdf/10.1145/3383313.3412241?download=true)）、「Nudging neural click prediction models to pay attention to position」（[Google Scholar](https://scholar.google.fr/citations?citation_for_view=4BEvaw8AAAAJ:35r97b3x0nAC&hl=tr&sortby=pubdate&user=4BEvaw8AAAAJ&view_op=view_citation)）。
- 延迟反馈 CVR（Defer，阿里 KDD2021）：转化延迟导致新样本标签缺失；旧方法短窗口等待后复制正样本注入导致分布偏移；Defer 注入**真实负样本** + 重要性采样修正，多个场景 CVR +6%（来源：[腾讯云 KDD2021 解读](https://cloud.tencent.com.cn/developer/article/1842747)，论文 [arXiv 2104.14121](https://arxiv.org/abs/2104.14121)）。
- 新方向：Transformer/LLM 结构 CTR 模型（KDD'26 相关讨论）、SparseCTR 多粒度注意力（美团，来源：[知乎](https://zhuanlan.zhihu.com/p/2063745117945586600)）。

### 4.4 特征工程
- 离散特征 → embedding（sparse table，KV 大词表）→ 顶层矩阵计算；百度凤巢用 Pserver 承载 ERNIE 的 sparse/dense 两阶段拆分 + sampled softmax + lazy Adam（长冷 token 隔离更新），多层级 token 化（专名/词/字三级兜底）使序列缩短 ~50%、提速数倍（来源：[IT168 凤巢](https://server.it168.com/a2023/0814/6817/000006817037.shtml)）。
- 广告落地页特征难题：标题噪声（广告主不做 SEO）、前卡创意失真 → 深入落地页长文本建模；核心词集合输入 + 「倒排圈定范围后还原为页面顺序」保持语义（来源：同上）。

### 4.5 多目标优化
- Meta 广告排序公式（公开口径）：**Total Value = Bid × Estimated Action Rate + Consumer Value + User Experience**；其中 Estimated Action Rate = Estimated CTR × Estimated Click-to-Conversion Rate（来源：[Lucid Media: Meta Ads Algorithm](https://www.lucidmedia.co.nz/blog/meta-ads-algorithm-explained-2026/)）。
- 阿里 OCPC：eCPM 排序机制不变的前提下，在广告主 ROI 约束调价区间内选择使平台综合指标 f(·) 最优的出价——f() 可以是 GMV 或 α·GMV+β·RPM，实现排序指标与广告主流量目标解耦（来源：[阿里 OCPC 解读](https://developer.aliyun.com/article/111420)）。
- 机制端到端学习（阿里 NeuralAuction/DNA）：把分配规则（含不可导排序）用可微算子松弛，融入激励相容约束，端到端训练，部署于淘宝电商广告系统，多利益方指标优于 GSP/VCG（来源：[腾讯云 KDD2021 解读](https://cloud.tencent.com.cn/developer/article/1842747)，论文 [arXiv 2106.03593](https://arxiv.org/abs/2106.03593)）。
- Google 侧多任务：Online Multi-task Learning for Google Feed Ads Auction Models（KDD2022，来源：[ACM DL](https://dlnext.acm.org/doi/10.1145/3534678.3539055)）。

---

## 5. 拍卖机制与计费

### 5.1 GSP（广义第二价格）
- 理论奠基：Edelman, Ostrovsky, Schwarz《Internet Advertising and the Generalized Second-Price Auction: Selling Billions of Dollars Worth of Keywords》（AER 2007）——第一名支付第二名出价+最小加价（通常 1 美分），依次类推；自己的出价决定是否获胜、不决定支付额（来源：[AEA](https://www.aeaweb.org/articles?id=10.1257/aer.97.1.242)、[NBER w11765](https://www.nber.org/papers/w11765)）。
- 历史：广义一价（GoTo，收自己的出价）导致广告主持续一分钱压价的「锯齿」博弈 → 2002 年 Google 改二价；2002 年 Google 叠加质量加权（按历史 CTR 加权出价）；2007 年 Yahoo 跟进加权 GSP（来源：[PPC Land Max CPC](https://ppc.land/max-cpc/)）。

### 5.2 Google 的 Ad Rank 与质量分（Quality Score）
- **Ad Rank = Max CPC 出价 × 质量分**（拍卖时质量信号：预期点击率 expected CTR、广告相关性 ad relevance、落地页体验 landing page experience）；广告主只支付「恰好击败下一位竞争者 Ad Rank 所需的门槛价」，无下家时付保留价（reserve price）；顶部位置的 Ad Rank 门槛与实付 CPC 通常高于底部（来源：[PPC Land Max CPC](https://ppc.land/max-cpc/)；Google 官方：[竞价运作方式](https://support.google.com/google-ads/answer/6366577)、[关于搜索广告的质量得分](https://support.google.com/google-ads/answer/6167118)）。
- Quality Score 是 1–10 的诊断分（基于预期 CTR、广告相关性、落地页体验），影响实付 CPC 与排名（来源：[Google Support 6167118](https://support.google.com/google-ads/answer/6167118?hl=en)）。
- 计费数学：CPC 模式下等价出价 eCPM = pCTR × bid；胜者每次点击实付 = 次高 eCPM / 自己的 pCTR（来源：[OCPC KDD'24 ar5iv](https://ar5iv.labs.arxiv.org/html/2405.14279)）。

### 5.3 GSP vs VCG
- GSP 与 VCG 都是工业机制选项；VCG 理论上激励相容（真实出价是弱占优策略），GSP 不真话但实现简单、收入通常更好；传统机制（GSP/VCG）分配规则确定且单目标（收入/社会福利），多利益方优化下次优 → 催生学习型机制（DNA）与联合拍卖（人大高瓴 JRegNet，KDD2024，三方共赢与平台收益最大化的联合拍卖新范式）（来源：[腾讯云 KDD2021 解读](https://cloud.tencent.com.cn/developer/article/1842747)、[人大信息学院](http://se-office.ruc.edu.cn/xwdt/00d3d72d2bf3469d896bc5da4822dafe.htm)）。
- 中文文献：基于动态博弈模型的付费搜索拍卖广义第二价格机制分析（《上海交通大学学报》2010，来源：[CNKI 镜像](https://cnki.sris.com.tw/KCMS/detail/detail.aspx?filename=SHJT201003011&dbcode=CJFD&dbname=CJFD2010)）。

### 5.4 eCPM 统一排序公式
- CPC：eCPM = pCTR × bid；OCPC/CPA 类：eCPM = pCTR × pCVR × bid（转化出价换算为点击扣费：单次点击付 ≈ pCVR × 转化出价）；跨计费模式统一按 eCPM 排序，广告主出价不再直接可比，平台用预估对齐（来源：[OCPC KDD'24 ar5iv](https://ar5iv.labs.arxiv.org/html/2405.14279)）。
- 保留价/底价：无竞争者时的最低收费；与 Max CPC（广告主单次点击上限）构成市场两侧（来源：[PPC Land Max CPC](https://ppc.land/max-cpc/)）。

### 5.5 智能出价与拍卖的耦合
- Google 已系统性「撤销人工出价上限」：Enhanced CPC（2010 引入）2024-09 宣布、2025-03 完成退役；Microsoft 2026-10 起新建非 portfolio 活动不再提供 Max CPC；Apple 2026-02 以 Maximize Conversions 取代 CPA cap；ChatGPT Ads 2026-05 上线 CPC 出价且新广告组默认自动出价——行业整体转向「目标型（平均效果约束）替代逐笔上限」（来源：[PPC Land Max CPC](https://ppc.land/max-cpc/)）。
- 行业 CPC 基准：WordStream 2026 基准（13,474 个活动）Google Ads 平均 CPC $5.42 vs 2016 年 $2.32（来源：同上）。

---

## 6. 智能出价

### 6.1 OCPC 原理（阿里妈妈 KDD2017，工业界首个系统化公开）
- 公式体系：广告主优化 ROI 的条件是「调价幅度 ≤ 当前流量转化率 / 历史平均转化率」——对转化率高的流量提价抢优质流量、对转化率低的流量降价止损，并设调价上下界保证安全；
- 双层优化：外层在满足广告主诉求的调价范围内最大化平台综合指标（GMV 或 GMV 与 RPM 的权衡），内层仍按 eCPM=pCTR×bid 排序；pCTR 由阿里自研 MLR 支持；
- 线上结果（一周+）：单品场景商家整体 GMV +8.9%、CVR +5.2%、RPM +6.6%；67% 广告主 GPM 与 ROI 同时提升，24% 流量增>ROI 降（成交总量仍提升）；Banner 场景 GMV +15.7%、CVR +19%、RPM +3.6%（来源：[阿里云社区 OCPC 解读](https://developer.aliyun.com/article/111420)，论文 [arXiv 1703.02091](https://arxiv.org/abs/1703.02091)）。

### 6.2 约束出价与多智能体竞价（阿里 KDD2021）
- **USCB**（约束出价统一解）：把「预算 + KPI 约束下最大化流量价值」形式化为约束出价问题，推导出 m 参数最优出价公式，用强化学习在投放过程中动态调参；已部署阿里妈妈广告投放策略平台（来源：[腾讯云 KDD2021 解读](https://cloud.tencent.com.cn/developer/article/1842747)）。
- **MAEC**（淘宝搜索广告多智能体协同竞价博弈）：多广告主协同出价容易串谋压价损害平台，方案引入平台收入约束 + 全局目标 + 多智能体进化策略搜索最优泛函出价参数；部署于淘宝搜索广告平台，每天服务上百万广告主，大盘效率与广告主诉求均 +5% 以上（来源：同上，论文 [arXiv 2106.04075](https://arxiv.org/abs/2106.04075)）。
- 广告主侧策略推荐系统：Contextual Bandit + Dropout 不确定性近似 Thompson Sampling，模拟竞价推导最优出价策略（论文 [arXiv 2105.14188](https://arxiv.org/abs/2105.14188)）；DUAL：高斯过程深度模型输出不确定性 + Bandit 探索，提升平台收入（论文 [arXiv 2012.02298](https://arxiv.org/abs/2012.02298)）（来源：同上）。
- 阿里妈妈智能出价产品：淘宝直通车/万相台等（营销知识库 [mo.m.taobao.com](https://mo.m.taobao.com/mixo/view/zs0gru8i104)）；1688 智能出价官宣页（来源：[szyx.1688.com/zncj.html](https://szyx.1688.com/zncj.html)）；支付宝 OCPC 出价产品说明（来源：[支付宝开放平台](https://opendoc.alipay.com/xlight/0evyic?pathHash=ed6e645e)）。

### 6.3 Google Smart Bidding
- 产品族：Target CPA / Target ROAS / Maximize Conversions / Maximize Conversion Value / Target Impression Share 等；**拍卖时出价（auction-time bidding）**，每次拍卖都根据海量信号（设备、位置、时间、创意、落地页、转化数据等）为每次搜索动态设定出价；价值型出价（value-based bidding）可优化转化价值（来源：[Google Support: How Google Ads calculates bids](https://support.google.com/google-ads/answer/10966879)、[Setting smarter search bids](https://support.google.com/google-ads/answer/10950190)、[About Smart Bidding using value-based bidding](https://support.google.com/google-ads/answer/15099424)）。
- 官方口径：Smart Bidding 从第一笔曝光开始就利用账户级转化数据训练，建议直接启用而非先跑人工 CPC（来源：[PPC Land 转载 Google PM 观点](https://ppc.land/googles-smart-bidding-secrets-what-advertisers-get-wrong-in-2026/)）。

### 6.4 预算分配与 Pacing
- Amazon：广告按天预算 + 投放节奏（delivery/pacing）机制，把预算平滑分配（来源：[Amazon Advertising: Understand delivery and pacing](https://advertising.amazon.com/help/GCELVBWV7S8S9AJA)）。
- eBay：Practical Budget Pacing Algorithms and Simulation Test Bed for eBay Marketplace Sponsored Search（KDD 工业 track，含仿真测试床，来源：[DBLP](https://dblp.org/search/pid/api?q=author:Arnab_Borah:)）；Optimization-Based Budget Pacing in eBay Sponsored Search（WWW'24 Companion，来源：[ACM DL](https://dl.acm.org/doi/abs/10.1145/3589335.3648331)）。
- 强化学习出价：Deep Reinforcement Learning for Sponsored Search Real-time Bidding（KDD'18，Q-learning/MDP 建模，来源：[University of Arkansas 图书馆记录](https://onesearch.uark.edu/nde/fulldisplay?vid=01UARK_INST:01UARK_NDE&search_scope=MyInst_and_CI&mode=advanced&tab=COMBINED&query=sub,exact,%20%20Computing%20methodologies%20%2F%20Machine%20learning%20%2F%20Machine%20learning%20algorithms%20%2F%20Dynamic%20programming%20for%20Markov%20decision%20processes%20%2F%20Q-learning%20&offset=0&lang=en&docid=cdi_acm_books_10_1145_3219819_3219918_brief)）；延迟奖励下的上下文 RL（NeurIPS，来源：[Bytez](https://bytez.com/docs/neurips/118550/paper)）；反事实反馈学习出价（ICIS 2026，来源：[AISel](https://aisel.aisnet.org/cgi/viewcontent.cgi?article=1406&context=icis2026)）。
- 百度/阿里对应产品：百度营销「智能出价/转化出价」（来源：[百度营销](http://yingxiao.baidu.com)、案例页 [pd.baidu.com](https://pd.baidu.com/case/c1/21842.html)）；阿里妈妈「智能出价」与出价策略推荐（来源：[腾讯云 KDD2021 解读](https://cloud.tencent.com.cn/developer/article/1842747)）。

---

## 7. 广告质量体系与反作弊

### 7.1 相关性/满意度准入
- 百度凤巢：广告与自然结果同页展示的准入要求是「搜索词→创意→落地页」链路满足用户侧相关性标准（不能出现离谱内容）；与自然搜索差异：(1) 广告是千人千面的个性化结果，需个性化后验评价；(2) 广告背后链接着客户服务，需覆盖「一跳点击→点击后交互→商业服务后验」的长链路评价（来源：[IT168 凤巢](https://server.it168.com/a2023/0814/6817/000006817037.shtml)）。
- 平台满意度工程化：行业化运营带来「部分行业标准更新、部分不变」的增量学习需求，凤巢用 soft prompt token（行业 ID）+ MLM 预训练实现**行业隔离的增量学习**（来源：同上）。

### 7.2 无效流量/点击欺诈
- Google：无效流量（invalid traffic）识别与过滤机制（机器流量、恶意点击等），广告主无需为无效点击付费（来源：[Google Support 关于无效流量](https://support.google.com/google-ads/answer/11182074)）。
- 点击欺诈生态：平台侧的流量质量、反作弊是广告信任基础设施（华为鲸鸿动能商业信任与安全报告，来源：[华为广告 PDF](https://ads.huawei.com/dam/ads-sites/cn/marketing-inner/img/article-014/pdf/鲸鸿动能2025商业信任与安全报告.pdf)）。
- 转化上报操纵：CPA 在站外场景失效的核心原因（广告主策略性少报转化），OCPC 机制设计使广告主有动机保持真实上报——「机制设计即反作弊」的经典案例（来源：[OCPC KDD'24 ar5iv](https://ar5iv.labs.arxiv.org/html/2405.14279)）。

### 7.3 创意/投放审核与公平性
- Meta：对住房/就业/信贷（HEC）类广告强制 Variance Reduction System（VRS）防歧视（来源：[arXiv 2506.16560](https://arxiv.org/html/2506.16560)）；平台侧广告审核政策执行（来源：[Lucid Media Meta 解读](https://www.lucidmedia.co.nz/blog/meta-ads-algorithm-explained-2026/)）。
- 用户体验护栏：Meta 排序公式中的 Consumer Value / User Experience 项即「平台保护用户体验」的机制化表达（来源：同上）。
- 赞助结果对搜索结果质量的影响研究（Amazon：Sponsored is the New Organic，来源：[ACM DL](https://dl.acm.org/doi/10.5555/3716662.3716690)）。

---

## 8. 实验与评估

### 8.1 在线实验
- A/B 测试：广告系统标准验证手段——百度 MOBIUS「离线评估→在线 A/B→全量上线」三段式；阿里 DNA/MAEC「离线评测+在线 A/B」；腾讯混元召回按用户分层灰度（来源：见前文各平台条目）。
- 双边市场实验特殊性：广告主与用户两侧互相影响，预算切分（budget split）设计（Zalando ZMS，来源：[Zalando Engineering Blog](https://engineering.zalando.com/posts/2026/09/scaling-reliable-experimentation-in-two-sided-adtech-marketplace.html)）。

### 8.2 Interleaving（交织评估）
- 学术奠基：Chapelle, Joachims, Radlinski, Yue《Large-scale validation and analysis of interleaved search evaluation》TOIS 2012（来源：[ACM DL 10.1145/2094072.2094078](https://dl.acm.org/doi/abs/10.1145/2094072.2094078)）。
- Netflix KDD'12 团队草稿交织（team-draft interleaving）用于在线排序评估（doi 10.1145/2433396.2433429，经 [DBLP Radlinski 记录](https://dblp.org/pid/28/1966.html?view=bibtex) 确认）；Apache Solr 已实现 learning-to-rank interleaving（来源：[SOLR-14560 JIRA](https://issues.apache.org/jira/browse/SOLR-14560)）。
- 与 A/B 对比：interleaving 用单次请求混合两种排序、以点击偏好做显著性检验，样本效率远高于传统 A/B，适合排序策略小差异评估。

### 8.3 离线评估与仿真器
- 仿真测试床：eBay 预算 pacing 仿真（来源：[DBLP](https://dblp.org/search/pid/api?q=author:Arnab_Borah:)）；阿里广告主策略推荐用模拟竞价推导出价（来源：[腾讯云 KDD2021 解读](https://cloud.tencent.com.cn/developer/article/1842747)）；阿里 OCPC 上线前离线模拟（来源：[阿里云社区](https://developer.aliyun.com/article/111420)）。
- 离线指标：AUC / 相关性分 REL（模型+人工双重评测）/ 广告覆盖率（MOBIUS）；Recall@1/5/10、MRR@10、HitRatio@K（生成式召回）；AUC/Spearman/Pearson（UniGD 相关性评测）（来源：见前文）。
- Off-policy/反事实学习：Ad-load balancing via off-policy learning（来源：[ar5iv 2309.11518](https://ar5iv.labs.arxiv.org/html/2309.11518)）；Lambda Learner 增量学习（LinkedIn，来源：[ar5iv 2010.05154](https://ar5iv.labs.arxiv.org/html/2010.05154)）。

### 8.4 指标体系（分角色汇总）
- 平台收入：CPM/RPM（千次展现收入）、ACP（平均点击价）、广告收入；
- 广告主效果：CTR、CVR、ROI/ROAS、GMV、GPM（千次展现 GMV）、PPC（单次点击扣费）、CPA、转化数、曝光转化率、GMV normal（腾讯口径，剔除大盘干扰的归一化 GMV）；
- 用户体验：QV_CTR（搜索点击率，美团）、无结果率、不相关比例、长尾 BadCase；
- 供给健康度：长尾广告曝光占比、新广告曝光占比、ad load（广告加载量/密度；个人化 ad load 研究见 Pandora「Personalizing Ad Load to Optimize Subscription and Ad Revenues」Marketing Science 2025，来源：[ACM DL](https://dlnext.acm.org/doi/10.1287/mksc.2022.0357)）。
（综合来源：[MOBIUS](https://ar5iv.labs.arxiv.org/html/2409.03449)、[阿里 OCPC 解读](https://developer.aliyun.com/article/111420)、[美团查询改写](https://tech.meituan.com/2022/02/17/Exploration-and-Practice-of-Query-Rewriting-in-Meituan-Search.html)、[腾讯混元](https://m.it168.com/articleq_6866060.html)、[快手 UniGD](http://app.myzaker.com/news/article.php?pk=6aaa62d38e9f09248309a35d&f=normal)）

---

## 9. 系统架构

### 9.1 总体链路
- 标准链路：Query 理解 → 召回（倒排/向量/生成式多路）→ 粗排 → 精排（多目标预估+调价）→ 重排（打散/多样性）→ 计费/日志回流；旁路：离线训练、实时/近线特征、在线推理服务、实验平台、反作弊（综合来源：本节各条）。
- Meta 端到端四步（拍卖全流程）：Retrieval（数千万广告候选）→ Light ranking（缩至数千）→ Heavy ranking（价值分缩至数百）→ Auction；**全程约 200ms**；Andromeda 更新后「创意即定向」——模型直接解读创意内容（钩子/形式/出镜人/文案/落地页）决定受众（来源：[Lucid Media](https://www.lucidmedia.co.nz/blog/meta-ads-algorithm-explained-2026/)）。

### 9.2 延迟与算力要求（实测数据）
- 阿里妈妈粗排：十几 ms 内完成上万→上百打分（来源：[腾讯云 COLD 访谈](https://cloud.tencent.com.cn/developer/article/1833586)）；
- 百度 MOBIUS 广告检索：120ms → 30ms（OPQ 压缩后，top3% 高价值广告）；ANN+ReRank vs OPQ+MIPS 对照（来源：[MOBIUS](https://ar5iv.labs.arxiv.org/html/2409.03449)）；
- 快手 UniGD 生成式检索链路：13.0ms → 8.7ms（来源：[ZAKER/量子位](http://app.myzaker.com/news/article.php?pk=6aaa62d38e9f09248309a35d&f=normal)）；
- 腾讯 LLM 生成式召回：在线 LLM 推理 50–500ms 级，与召回/粗排/精排的 ms 级不兼容 → 近线推理方案（来源：[IT168 腾讯混元](https://m.it168.com/articleq_6866060.html)）。

### 9.3 离线训练与实时流
- 阿里：XDL 深度训练框架（开源）、星云 ODL 实时数据流（Blink/Flink 内核）、小时级模型更新、实时训练实时打分（来源：[腾讯云 COLD 访谈](https://cloud.tencent.com.cn/developer/article/1833586)）；EULER/MDL 等平台、八大智能方向（深度匹配、行为预测、机制设计学习、智能出价、智能创意、多触点归因、联邦学习、图神经网络）（来源：[腾讯云 KDD2021 解读](https://cloud.tencent.com.cn/developer/article/1842747)）。
- 百度：Pserver 参数服务器、sparse/dense 表拆分、sampled softmax、lazy Adam（来源：[IT168 凤巢](https://server.it168.com/a2023/0814/6817/000006817037.shtml)）。
- 腾讯：TensorRT-LLM 推理（kernel 级优化、量化、全局负载均衡）、两阶段词表扩展微调、近线推理工程（ARPU 分层调度 GPU）（来源：[IT168 腾讯混元](https://m.it168.com/articleq_6866060.html)）。

### 9.4 系统规模（公开数字）
- 淘宝搜索广告：每天**数百万广告主、上千亿次实时竞价、接近百亿次用户曝光**（KDD2021 MAEC 论文背景，来源：[腾讯云 KDD2021 解读](https://cloud.tencent.com.cn/developer/article/1842747)）；
- 百度：中国最大商业搜索引擎，日服务数亿用户；MOBIUS 训练集 80B 样本、测试 10B；广告候选数十亿（来源：[MOBIUS](https://ar5iv.labs.arxiv.org/html/2409.03449)）；
- 阿里妈妈召回广告库千万级（来源：[腾讯云 COLD 访谈](https://cloud.tencent.com.cn/developer/article/1833586)）；
- Meta：单一展示拍卖候选广告数千万 → 收敛到数百（来源：[Lucid Media](https://www.lucidmedia.co.nz/blog/meta-ads-algorithm-explained-2026/)）；
- 美团查询改写服务高峰 QPS 6 万/秒（来源：[美团技术博客](https://tech.meituan.com/2022/02/17/Exploration-and-Practice-of-Query-Rewriting-in-Meituan-Search.html)）。

### 9.5 硬件与推理优化工具箱
- GPU/NPU 异构、Float16 + MPS（近 2 倍 QPS）、行列转化 + SIMD/MKL、并行打分合并、kernel 优化（softmax float4、finalize 多 block）、INT8/FP8 量化、MIPS/PQ/OPQ 索引压缩（来源：[腾讯云 COLD 访谈](https://cloud.tencent.com.cn/developer/article/1833586)、[IT168 腾讯混元](https://m.it168.com/articleq_6866060.html)、[MOBIUS](https://ar5iv.labs.arxiv.org/html/2409.03449)）。

---

## 10. 主要平台公开技术分享要点

| 平台 | 代表公开工作/分享 | 要点 | 来源 |
|---|---|---|---|
| Google | AdWords 2000/2002、质量分、Ad Rank | 一价→二价→质量加权 GSP 演进；Ad Rank=出价×质量分 | [PPC Land](https://ppc.land/max-cpc/)、[Google Support](https://support.google.com/google-ads/answer/6366577) |
| Google | Ad Click Prediction: a View from the Trenches（KDD'13, McMahan 等） | 大规模稀疏在线学习 FTRL-Proximal、广告点击预估工业实践 | [PDF](https://www.dropbox.com/scl/fi/s6onrnbszgfbjfjhn3hmv/Google-Ad-Click-Prediction-a-View-from-the-Trenches.pdf?rlkey=8d6cgswn6spg8lz3sdt75difw&e=1&dl=0)、[DBLP](https://dblp.org/rec/conf/kdd/McMahanHSYEGNPDGCLWHBK13.html) |
| Google | Smart Bidding | 拍卖时出价、目标 CPA/ROAS、价值型出价 | [Support 10966879](https://support.google.com/google-ads/answer/10966879)、[10950190](https://support.google.com/google-ads/answer/10950190) |
| Google | Feed 广告拍卖多任务在线学习（KDD'22） | 多任务学习在线更新拍卖模型 | [ACM DL](https://dlnext.acm.org/doi/10.1145/3534678.3539055) |
| Meta | 广告投递系统 | 四步拍卖 200ms、Total Value=Bid×Estimated Action Rate+Consumer Value、Andromeda 创意理解、EMQ/CAPI 信号质量 | [Lucid Media](https://www.lucidmedia.co.nz/blog/meta-ads-algorithm-explained-2026/) |
| Amazon | Sponsored Products / pacing | 天预算平滑投放 pacing；广告位竞价说明；赞助结果与自然结果质量研究 | [Amazon Help](https://advertising.amazon.com/help/GCELVBWV7S8S9AJA)、[Help 拍卖](https://advertising.amazon.com.au/help/GW3CP75ZUTET4QEF)、[ACM DL](https://dl.acm.org/doi/10.5555/3716662.3716690) |
| 百度（凤巢） | MOBIUS（KDD'19） | 匹配层直接预估 CTR 的下一代 query-ad 匹配；active learning + OPQ/MIPS；CPM +3.8% | [ar5iv](https://ar5iv.labs.arxiv.org/html/2409.03449) |
| 百度（凤巢） | 大模型满意度实践（2023 分享） | ERNIE 落地页相关性、多层级 token 化、Pserver 化预训练、prompt 行业隔离、AIGC 供给正循环 | [IT168](https://server.it168.com/a2023/0814/6817/000006817037.shtml) |
| 百度 | 同义变换在搜索广告中的应用；个性化 Query Rewriting（WWW'26） | Query 理解在搜索广告的落地 | [知乎](https://zhuanlan.zhihu.com/p/441025735)、[ACM DL](https://dl.acm.org/doi/abs/10.1145/3774904.3792815) |
| 阿里妈妈 | OCPC 智能调价（KDD'17, Zhu Han 等） | 双层优化 OCPC；GMV +8.9%、CVR +5.2%、RPM +6.6% | [阿里云社区](https://developer.aliyun.com/article/111420)、[arXiv 1703.02091](https://arxiv.org/abs/1703.02091) |
| 阿里妈妈 | DIN（KDD'18） | 注意力 CTR 模型开篇之作，已开源 | [腾讯云 KDD2021 解读](https://cloud.tencent.com.cn/developer/article/1842747) |
| 阿里妈妈 | COLD（DLP-KDD'20 Best Paper） | 实时训练实时打分的粗排架构；算法-系统 Co-Design | [腾讯云 COLD 访谈](https://cloud.tencent.com.cn/developer/article/1833586)、[知乎](https://zhuanlan.zhihu.com/p/186320100) |
| 阿里妈妈 | KDD'21 六篇（USCB/DNA/Defer/策略推荐/MAEC/DUAL） | 约束出价 RL、可微拍卖、延迟反馈 CVR +6%、多智能体竞价 +5% | [腾讯云 KDD2021 解读](https://cloud.tencent.com.cn/developer/article/1842747) |
| 腾讯 | 混元生成式召回（2024） | 营销对象+语义 ID+限制性解码；视频号 GMV normal +0.69%；业界首个展示广告生成式召回 | [IT168 转载](https://m.it168.com/articleq_6866060.html)、[微信公众号](https://mp.weixin.qq.com/s/RQwiCqWxU5vSI2szqoiDXA) |
| 美团 | 查询改写技术（2022） | 词典+SMT+NMT-RL+向量召回四级流水；改写占比 73%；供搜索广告使用 | [美团技术博客](https://tech.meituan.com/2022/02/17/Exploration-and-Practice-of-Query-Rewriting-in-Meituan-Search.html) |
| 美团 | SparseCTR | 多粒度注意力 CTR（知乎解读） | [知乎](https://zhuanlan.zhihu.com/p/2063745117945586600) |
| 快手 | UniGD（2026） | 搜索广告生成-判别一体化检索；收入 +5.8%、耗时 -33% | [ZAKER/量子位](http://app.myzaker.com/news/article.php?pk=6aaa62d38e9f09248309a35d&f=normal)、[arXiv 2608.03150](https://arxiv.org/abs/2608.03150) |
| eBay | Budget Pacing（KDD/WWW'24） | 赞助搜索预算 pacing 算法与仿真测试床 | [DBLP](https://dblp.org/search/pid/api?q=author:Arnab_Borah:)、[ACM DL](https://dl.acm.org/doi/abs/10.1145/3589335.3648331) |
| Yahoo | 加权 GSP（2007） | 跟随 Google 的质量加权二价 | [PPC Land](https://ppc.land/max-cpc/) |
| 学界-人大 | JRegNet（KDD'24） | 在线广告联合拍卖新范式、三方共赢 | [人大信息学院](http://se-office.ruc.edu.cn/xwdt/00d3d72d2bf3469d896bc5da4822dafe.htm) |
| 学界-港科广 | OCPC 经济学分析（KDD'24） | 首个 OCPC 经济学模型；OCPC 替代 CPA/CPC 的条件 | [ar5iv](https://ar5iv.labs.arxiv.org/html/2405.14279) |

---

## 来源 URL 清单

**官方文档/帮助中心**
1. https://support.google.com/google-ads/answer/6366577 （Google Ads 竞价运作方式，GSP/Ad Rank）
2. https://support.google.com/google-ads/answer/6167118 （About Quality Score for Search campaigns）
3. https://support.google.com/google-ads/answer/10966879 （How Google Ads calculates bids）
4. https://support.google.com/google-ads/answer/10950190 （Setting smarter search bids）
5. https://support.google.com/google-ads/answer/15099424 （value-based Smart Bidding）
6. https://support.google.com/google-ads/answer/10964872 （Google Ads automated bidding）
7. https://support.google.com/google-ads/answer/11182074 （关于无效流量）
8. https://advertising.amazon.com/help/GCELVBWV7S8S9AJA （Amazon: delivery and pacing）
9. https://advertising.amazon.com.au/help/GW3CP75ZUTET4QEF （Amazon: Sponsored Products 拍卖说明）
10. https://opendoc.alipay.com/xlight/0evyic （支付宝 OCPC 出价产品说明）
11. https://szyx.1688.com/zncj.html （1688 智能出价官宣）
12. https://pd.baidu.com/case/c1/21842.html （百度营销：搜索推广匹配模式）
13. http://docs-aliyun.cn-hangzhou.oss.aliyun-inc.com/pdf/opensearch-best-practice-cn-zh-2020-08-21.pdf （阿里云 OpenSearch Query Planner）

**平台技术博客/分享**
14. https://server.it168.com/a2023/0814/6817/000006817037.shtml （百度凤巢大模型与搜索广告满意度设计实践）
15. https://m.it168.com/articleq_6866060.html （腾讯广告基于混元大模型的生成式召回落地实践，IT168 转载）
16. https://mp.weixin.qq.com/s/RQwiCqWxU5vSI2szqoiDXA （腾讯混元生成式召回原文，微信公众号）
17. https://tech.meituan.com/2022/02/17/Exploration-and-Practice-of-Query-Rewriting-in-Meituan-Search.html （美团查询改写）
18. https://cloud.tencent.com.cn/developer/article/1842747 （KDD2021 阿里妈妈 6 篇论文解读）
19. https://cloud.tencent.com.cn/developer/article/1833586 （COLD 粗排访谈：AI大咖谈）
20. https://developer.aliyun.com/article/111420 （阿里妈妈 OCPC KDD2017 独家解读）
21. https://www.infoq.cn/article/U0ePv84qCH2F1wVR1voq （阿里粗排 DLP-KDD 访谈）
22. https://zhuanlan.zhihu.com/p/355828527 （阿里粗排技术体系与最新进展）
23. https://zhuanlan.zhihu.com/p/186320100 （COLD 知乎解读）
24. https://zhuanlan.zhihu.com/p/441025735 （同义变换在百度搜索广告中的应用）
25. https://zhuanlan.zhihu.com/p/517395389 （阿里妈妈 DIEN 深度兴趣演化网络）
26. https://zhuanlan.zhihu.com/p/2063745117945586600 （美团 SparseCTR 解读）
27. https://tech.ifeng.com/a/20180411/44945279_0.shtml （阿里妈妈刘凯鹏：基于深度学习的智能搜索营销）
28. http://app.myzaker.com/news/article.php?pk=6aaa62d38e9f09248309a35d&f=normal （快手 UniGD 生成式检索，量子位/ZAKER）
29. https://engineering.zalando.com/posts/2026/09/scaling-reliable-experimentation-in-two-sided-adtech-marketplace.html （Zalando 双边广告市场实验）
30. https://www.lucidmedia.co.nz/blog/meta-ads-algorithm-explained-2026/ （Meta 广告算法 200ms 拍卖）
31. http://se-office.ruc.edu.cn/xwdt/00d3d72d2bf3469d896bc5da4822dafe.htm （人大高瓴 JRegNet KDD2024）
32. https://hub.baai.ac.cn/view/51060 （生成式召回大模型工业落地，百度 BAAI）

**论文（arXiv/ar5iv/ACM）**
33. https://ar5iv.labs.arxiv.org/html/2409.03449 （MOBIUS: KDD'19，百度凤巢）
34. https://ar5iv.labs.arxiv.org/html/2405.14279 （Optimized Cost Per Click: KDD'24 经济学分析）
35. https://arxiv.org/abs/1703.02091 （Optimized cost per click in Taobao display advertising, KDD'17）
36. https://arxiv.org/abs/2106.03593 （NeuralAuction/DNA）
37. https://arxiv.org/abs/2104.14121 （Defer 延迟反馈）
38. https://arxiv.org/abs/2105.14188 （广告主策略推荐系统）
39. https://arxiv.org/abs/2106.04075 （MAEC 多智能体协同竞价）
40. https://arxiv.org/abs/2012.02298 （DUAL 深度置信度感知探索）
41. https://arxiv.org/abs/2608.03150 （快手 UniGD）
42. https://www.dropbox.com/scl/fi/s6onrnbszgfbjfjhn3hmv/Google-Ad-Click-Prediction-a-View-from-the-Trenches.pdf （Google Ad Click Prediction, KDD'13 PDF）
43. https://dblp.org/rec/conf/kdd/McMahanHSYEGNPDGCLWHBK13.html （KDD'13 书目记录）
44. https://dl.acm.org/doi/abs/10.1145/2094072.2094078 （Large-scale validation and analysis of interleaved search evaluation, TOIS 2012）
45. https://dblp.org/pid/28/1966.html?view=bibtex （Radlinski 书目，含 Netflix team-draft interleaving doi 10.1145/2433396.2433429）
46. https://dl.acm.org/doi/pdf/10.1145/3383313.3412241 （位置偏差建模/校准，RecSys'20）
47. https://dlnext.acm.org/doi/10.1145/3534678.3539055 （Google Feed Ads 拍卖多任务在线学习，KDD'22）
48. https://dl.acm.org/doi/abs/10.1145/3589335.3648331 （Optimization-Based Budget Pacing in eBay Sponsored Search, WWW'24）
49. https://dl.acm.org/doi/10.3805712.3808470? （LLM/DNN 电商搜索广告检索，WWW'25）
50. https://dl.acm.org/doi/10.5555/3716662.3716690 （Amazon: Sponsored is the New Organic）
51. https://dlnext.acm.org/doi/10.1287/mksc.2022.0357 （Pandora 个人化 ad load，Marketing Science）
52. https://ar5iv.labs.arxiv.org/html/2309.11518 （Ad-load Balancing via Off-policy Learning）
53. https://ar5iv.labs.arxiv.org/html/2010.05154 （Lambda Learner, LinkedIn）
54. https://arxiv.org/html/2506.16560 （Meta HEC 广告防歧视外部评估）
55. https://arxiv.org/html/2611.40289v1 （OmniPreRank: 粗排计算复用）
56. https://www.nber.org/papers/w11765 （EOS: GSP 拍卖 NBER 工作论文）
57. https://www.aeaweb.org/articles?id=10.1257/aer.97.1.242 （EOS: GSP 拍卖 AER 2007）
58. https://dl.acm.org/doi/abs/10.1145/3774904.3792815 （百度个性化 Query Rewriting, WWW'26）
59. https://cnki.sris.com.tw/KCMS/detail/detail.aspx?filename=SHJT201003011&dbcode=CJFD&dbname=CJFD2010 （付费搜索 GSP 中文期刊文献）
60. https://scholar.google.fr/citations?citation_for_view=4BEvaw8AAAAJ:35r97b3x0nAC （Nudging neural click prediction models to pay attention to position）
61. https://onesearch.uark.edu/... （Deep RL for Sponsored Search Real-time Bidding, KDD'18 记录）
62. https://bytez.com/docs/neurips/118550/paper （延迟奖励上下文 RL 出价，NeurIPS）

**行业媒体/第三方**
63. https://ppc.land/max-cpc/ （GSP/Ad Rank/Max CPC 历史与 2024-2026 行业变化）
64. https://searchengineland.com/google-exact-match-keywords-wont-block-broad-match-in-ai-max-466323 （Google 匹配模式变化）
65. https://www.wordstream.com/quality-score （WordStream 质量分指南，抓取受限）
66. https://ppc.land/andromeda/ （Meta Andromeda 解读）
67. https://ads.huawei.com/dam/ads-sites/cn/marketing-inner/img/article-014/pdf/鲸鸿动能2025商业信任与安全报告.pdf （反作弊/流量质量）
68. https://m.adquan.com/detail/0-359691 （流量信任报告解读）
69. https://www.sciencedirect.com/science/article/abs/pii/S0969698926002687 （Amazon 多国赞助搜索可见性研究）
70. https://www.marketingdive.com/news/sociable-meta-highlights-improvements-to-its-ad-serving-program/816476/ （Meta 广告服务改进）
