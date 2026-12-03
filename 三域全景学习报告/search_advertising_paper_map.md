# 搜索广告 / 计算广告：经典论文地图 + 前沿方向（研究笔记）

> 调研时间：2026-12；方法：web_search（中英文多组关键词）+ web_fetch 核实 arXiv/出版商页面。
> 说明：经济学与营销学期刊的经典论文（Vickrey、Varian、Edelman 等）多数没有官方 arXiv 版本，已给出期刊/DOI/ACM 链接；arXiv 编号均经过逐一核实。所有链接见文末「来源 URL 清单」。

---

## 1. 拍卖机制与市场设计（GSP / VCG / 位置拍卖）

### 1.1 理论源头：Vickrey-Clarke-Groves（VCG）

- **Counterspeculation, Auctions, and Competitive Sealed Tenders**（William Vickrey，1961，*Journal of Finance* 16(1): 8–37）
  - 核心思想：第二价格密封拍卖（次价拍卖）；报真实估价是弱占优策略；次价拍卖等价于英式拍卖（收益等价定理前身）。
  - 解决什么问题：给出了"说真话是最优策略"的基准机制，是后来 VCG、GSP 支付规则的理论起点。
  - 工业联系：Google 广告拍卖的"次价"定价原则直接源于此。
  - 链接：无 arXiv（期刊经典）。
- **Clarke（1971，Public Choice）与 Groves（1973，Econometrica）**
  - 核心思想：把次价拍卖推广到多物品/多维支付：每个参与者支付"他对外部性（对其他人的伤害）"的代价 → VCG 机制，占优策略激励相容 + 社会最优配置。
  - 工业联系：VCG 是搜索引擎广告机制的理论基准（真实 GSP 并非 VCG，见下）。

### 1.2 GSP 的奠基与经济学分析

- **Internet Advertising and the Generalized Second-Price Auction: Selling Billions of Dollars Worth of Keywords**（Benjamin Edelman, Michael Ostrovsky, Michael Schwarz，2007，*American Economic Review* 97(1): 242–259；2018 SIGecom Test-of-Time Award）
  - 核心思想：系统刻画 GSP 拍卖的均衡结构：GSP 无占优策略（不同于 VCG）；提出 *locally envy-free equilibrium*（无局部嫉妒均衡），证明其与 VCG 结果一一对应、收益不低于 VCG；分析按"出价×质量"排序与广告主策略行为。
  - 解决什么问题：解释 Google/Yahoo 关键词广告实际机制"为什么不是 VCG 但运行得很好"；为 GSP 均衡与收益分析奠基。
  - 工业联系：Google AdWords 自 2002 年起用 GSP（此前 Overture/GoTo 1997 开创关键词付费搜索）；论文是理解"质量分×出价=Ad Rank"的理论框架。
  - 链接：[AEA](https://www.aeaweb.org/articles?id=10.1257/aer.97.1.242)；[SIGecom 获奖说明](http://www.sigecom.org/ec18/Test_of_time-award.pdf)
- **Position Auctions**（Hal R. Varian，2007，*International Journal of Industrial Organization* 25(6): 1163–1178）
  - 核心思想：位置拍卖的纳什均衡刻画：提出 *Symmetric Nash Equilibrium (SNE)*；证明 GSP 的 SNE 集合包含 VCG 结果；给出 GSP 收益的下界（≥ VCG 收益）与广告主排序条件（bid 随点击率 CTR 递减排序）。
  - 解决什么问题：对 GSP 均衡进行可计算的刻画与收益比较，回答"GSP 收入到底比 VCG 高还是低"。
  - 工业联系：与 Edelman et al. 一起构成 GSP 的"两篇奠基论文"；解释了现实中广告位 CTR 衰减（slot CTR）与竞价排序的交互。
- **Truthful Auctions for Pricing Search Keywords**（Gagan Aggarwal, Ashish Goel, Rajeev Motwani，2006，ACM EC）
  - 核心思想：证明对关键词竞价存在"真实机制"（laddered auction），给出社会福利近似保证；讨论 GSP 无法保证真实性。
  - 工业联系：早期探讨"能否给搜索引擎设计诚实的定价机制"。
- **Sponsored Search Auctions（Book Chapter 28）**（Sébastien Lahaie, David Pennock, Amin Saberi, Rakesh Vohra，2007，*Algorithmic Game Theory*，Cambridge）
  - 核心思想：搜索广告拍卖的经典教科书式综述：排序规则、支付规则、均衡、GSP/VCG 关系、保留价等。
  - 工业联系：工业界与学术界通用的入门/参考文献。
  - 链接：[Cambridge](https://www.cambridge.org/core/books/abs/algorithmic-game-theory/sponsored-search-auctions/B872CED31D00F2EFAAAD4D97D8361F74)

### 1.3 GSP/VCG 对比与机制性质（拓展）

- **Implementing Sponsored Search in Web Search Engines: Computational Evaluation of Alternative Mechanisms**（Juan Feng, Hemant Bhargava, David M. Pennock，2007，*INFORMS Journal on Computing* 19(1): 137–148）
  - 核心思想：数值比较 GSP 与其他机制（按出价排序 vs 按收益（bid×CTR）排序、VCG 等）在收益与效率上的表现；GSP 实现简单、近优。
  - 工业联系：直接面向搜索引擎工程实现的选择依据。
  - 链接：[ACM DL](https://dl.acm.org/doi/abs/10.1287/ijoc.1050.0135)
- **Optimal Auction Design and Equilibrium Selection in Sponsored Search Auctions**（Benjamin Edelman, Michael Schwarz，2010，*AER Papers & Proceedings* 100(2): 597–602）
  - 核心思想：设计更优的搜索拍卖（含保留价、均衡选择），证明带合适保留价的 GSP 可近似最优收益。
  - 工业联系：搜索引擎保留价（reserve price）设置的学理依据。
- **Bayes–Nash Equilibria of the Generalized Second Price Auction**（Renato Gomes, Kane Sweeney，2014，*Games and Economic Behavior* 86: 421–437）
  - 核心思想：完整信息的 GSP 均衡不能推广到不完全信息；在贝叶斯环境下刻画 GSP 均衡与收益。
  - 工业联系：把 GSP 理论从完全信息推向更现实的贝叶斯设定。
- **Reserve Prices in Internet Advertising Auctions: A Field Experiment**（Michael Ostrovsky, Michael Schwarz，2011，ACM EC）
  - 核心思想：在 Yahoo 做保留价的现场实验，发现引入最优保留价可显著提升搜索引擎收入。
  - 工业联系：极少数"真实现场实验"的机制设计证据。
- **A Structural Model of Sponsored Search Advertising**（Susan Athey, Denis Nekipelov，2010，工作论文）
  - 核心思想：用结构计量方法从真实竞价数据反推广告主估价与质量分的影响，评估市场设计与反事实政策。
  - 工业联系：被引用于理解质量分调整、位置变化对平台收益的影响。

### 1.4 机制设计 × 机器学习（算法定价的桥梁）

- **Optimal Auctions through Deep Learning**（Paul Dütting, Zhe Feng, Harikrishna Narasimhan, David C. Parkes, Sai S. Ravindranath，2019，ICML；RegretNet）
  - 核心思想：用神经网络参数化拍卖机制，以"期望负收益（regret）"为训练目标，自动学出近似收益最优且满足激励相容/个体理性的机制。
  - 解决什么问题：传统 Myerson 最优拍卖难以推广到多买家、非独立分布；深度学习方法给出普适近似。
  - 工业联系：拍卖机制自动化设计；与 auto-bidding 机制优化同源。
  - 链接：[arXiv:1706.03459](https://arxiv.org/abs/1706.03459)

---

## 2. 点击率 / 转化率预估（CTR / CVR）

### 2.1 统计方法与逻辑回归时代

- **Predicting Clicks: Estimating the Click-Through Rate for New Ads**（Matthew Richardson, Ewa Dominowska, Robert Ragno，2007，WWW）
  - 核心思想：对新广告用逻辑回归（词级别/语义特征）估计 CTR，解决冷启动。
  - 工业联系：广告 CTR 预估的早期标杆，LR 成为广告预估的默认基线。
  - 链接：[ACM DL](https://dl.acm.org/doi/10.1145/1242572.1242643)
- **Web-Scale Bayesian Click-Through Rate Prediction for Sponsored Search Advertising in Microsoft's Bing Search Engine**（Thore Graepel, Joaquin Quiñonero Candela, Thomas Borchert, Ralf Herbrich，2010，ICML）
  - 核心思想：贝叶斯在线学习（probit 回归 + 高斯近似），大规模、稀疏特征下在线 CTR 预估与探索-利用平衡。
  - 工业联系：Bing 广告系统的真实线上模型。
  - 链接：[ICML 2010](https://icml.cc/Conferences/2010/abstracts.html)；[UCL Discovery](https://discovery.ucl.ac.uk/id/eprint/1395202/)
- **Ad Click Prediction: A View from the Trenches**（H. Brendan McMahan et al.（Google），2013，KDD）
  - 核心思想：FTRL-Proximal 在线逻辑回归：内存高效、稀疏友好、自动学习率；强调概率校准（calibration）、特征工程与大规模部署经验。
  - 工业联系：Google 广告点击预估系统的核心方法论，FTRL 成为行业标配在线学习器。
  - 链接：[DBLP](https://dblp.org/rec/conf/kdd/McMahanHSYEGNPDGCLWHBK13.html)
- **Practical Lessons from Predicting Clicks on Ads at Facebook**（Xinran He et al.（Facebook），2014，ADKDD@KDD）
  - 核心思想：GBDT + LR 混合：用 GBDT 做自动特征组合/变换（每棵树叶子作为 one-hot 特征）再喂给 LR；论述数据新鲜度、在线学习、校准等工程实践。
  - 解决什么问题：手工特征工程上限 + 非线性特征交互；开创"树特征变换 + 线性模型"范式。
  - 工业联系：Facebook 广告点击模型；该范式被大量中小厂复刻。
  - 链接：[ACM DL](https://dl.acm.org/doi/10.1145/2648584.2648589)

### 2.2 因子分解机家族（FM / FFM）

- **Factorization Machines**（Steffen Rendle，2010，IEEE ICDM）
  - 核心思想：把二阶特征交互参数化为隐向量内积，线性复杂度学习稀疏特征交互；可推广为高阶、支持分类/回归/排序。
  - 工业联系：广告预估中交叉特征的通用工具（libFM）；是 DeepFM/xDeepFM 的基石。
- **Field-aware Factorization Machines for CTR Prediction**（Yuchin Juan, Yong Zhuang, Wei-Sheng Chin, Chih-Jen Lin，2016，ACM RecSys）
  - 核心思想：FM 的场感知扩展：每个特征对不同"域/场"使用不同隐向量，捕获域间差异；当年 Criteo/PlaidCTR 竞赛冠军方案。
  - 工业联系：CTR 竞赛与广告系统的强基线。

### 2.3 深度 CTR 模型（2016–2019 主线）

- **Wide & Deep Learning for Recommender Systems**（Heng-Tze Cheng et al.（Google），2016，DLRS@RecSys）
  - 核心思想：Wide（线性，记忆能力）+ Deep（DNN，泛化能力）联合训练；Embedding 层是深度 CTR 标配的开端。
  - 工业联系：Google Play 推荐；被 Google 内部广泛使用（后演化出 Deep & Cross）。
  - 链接：[arXiv:1606.07792](https://arxiv.org/abs/1606.07792)
- **DeepFM: A Factorization-Machine based Neural Network for CTR Prediction**（Huifeng Guo, Ruiming Tang, Yunming Ye, Zhenguo Li, Xiuqiang He（华为诺亚），2017，IJCAI）
  - 核心思想：FM 组件与 DNN 组件共享输入与嵌入，端到端同时建模低阶+高阶交互，无需预训练。
  - 工业联系：华为 App 商店广告/推荐线上模型。
  - 链接：[arXiv:1703.04247](https://arxiv.org/abs/1703.04247)
- **Product-based Neural Networks for User Response Prediction**（Yanru Qu et al.，2016，ICDM）
  - 核心思想：PNN：嵌入层后接内积/外积层再进 DNN，显式建模特征乘积。
  - 链接：[arXiv:1611.00144](https://arxiv.org/abs/1611.00144)
- **Deep & Cross Network for Ad Click Predictions**（Ruoxi Wang, Bin Fu, Gang Fu, Mingliang Wang（Google），2017，ADKDD@KDD）
  - 核心思想：Cross Network：多项式阶特征交叉（O(维度) 参数），与 Deep 并行。
  - 工业联系：Google 广告 CTR 模型。
  - 链接：[arXiv:1708.05123](https://arxiv.org/abs/1708.05123)
- **DCN V2: Improved Deep & Cross Network and Practical Lessons for Web-scale Learning to Rank Systems**（Ruoxi Wang et al.（Google），2021，WWW）
  - 核心思想：Cross 层改为低秩矩阵乘法（DCN-V2），能表达任意深度多项式交叉；同时分享大规模 LTR 部署经验。
  - 链接：[arXiv:2008.13535](https://arxiv.org/abs/2008.13535)
- **xDeepFM: Combining Explicit and Implicit Feature Interactions for Recommender Systems**（Jianxun Lian et al.（中科大/微软），2018，KDD）
  - 核心思想：CIN（Compressed Interaction Network）：向量级显式高阶交互；压缩 DNN + LR 组合。
  - 链接：[arXiv:1803.05170](https://arxiv.org/abs/1803.05170)

### 2.4 用户行为序列建模（DIN / DIEN）

- **Deep Interest Network for Click-Through Rate Prediction**（Guorui Zhou et al.（阿里），2018，KDD）
  - 核心思想：DIN：用目标广告对用户历史行为做局部激活（attention pooling），克服固定向量无法表达"多变兴趣"的局限。
  - 解决什么问题：用户兴趣是多样且与候选相关的；向量求和会淹没关键行为。
  - 工业联系：阿里妈妈展示广告系统（线上 A/B 显著提升）。
  - 链接：[arXiv:1706.06978](https://arxiv.org/abs/1706.06978)
- **Deep Interest Evolution Network for Click-Through Rate Prediction**（Guorui Zhou et al.（阿里），2019，AAAI）
  - 核心思想：DIEN：在 DIN 之上引入 GRU 建模兴趣演化 + AUGRU（attention 门控）让兴趣随目标广告演化。
  - 工业联系：阿里广告/推荐序列建模标配，衍生出 SIM（长序列检索）等后续工作。
  - 链接：[arXiv:1809.03672](https://arxiv.org/abs/1809.03672)

### 2.5 多任务 CVR（ESMM / ESM² / PLE）

- **Entire Space Multi-Task Model: An Effective Approach for Estimating Post-Click Conversion Rate**（Xiao Ma et al.（阿里），2018，SIGIR）
  - 核心思想：ESMM：CTR 与 CTCVR 在全样本空间（impression→click→conversion）联合建模，CVR 作为中间量，用 CTR×CVR=CTCVR 约束；embedding 共享缓解数据稀疏与样本选择偏差（SSB）。
  - 解决什么问题：只用点击样本训练 CVR 导致的选择偏差与稀疏。
  - 工业联系：阿里 CVR 预估的行业事实标准（OCPC 出价依赖精确 CVR）。
  - 链接：[ACM DL](https://dl.acm.org/doi/abs/10.1145/3209978.3210104)；[arXiv:1804.07931](https://arxiv.org/abs/1804.07931)
- **Conversion Rate Prediction via Post-Click Behaviour Modeling（ESM²）**（Hong Wen, Jing Zhang, Yuan Wang, Fuyu Lv, Wentian Bao, Quan Lin, Keping Yang（阿里），2019，IJCAI；扩展版 SIGIR 2020 "Entire Space Multi-Task Modeling via Post-Click Behavior Decomposition"）
  - 核心思想：ESM²：把 CVR 分解为"决定性行为（下单等）"与"其他行为"，在全空间用多任务学习建模，进一步缓解 SSB 与数据稀疏。
  - 链接：[arXiv:1910.07099](https://arxiv.org/abs/1910.07099)；[ACM DL（SIGIR 2020）](https://dl.acm.org/doi/10.1145/3397271.3401443)
- **Modeling Task Relationships in Multi-task Learning with Multi-gate Mixture-of-Experts（MMoE）**（Jiaqi Ma et al.（Google），2018，KDD）
  - 核心思想：多专家 + 多门控（softmax gate）自适应共享，缓解任务冲突/跷跷板。
  - 工业联系：广告多目标（点击/转化/GMV）联合建模的通用结构。
- **Progressive Layered Extraction (PLE): A Novel Multi-Task Learning Model for Personalized Recommendations**（Hongyan Tang, Junning Liu, Ming Zhao, Xudong Gong（腾讯），2020，ACM RecSys）
  - 核心思想：PLE：任务特有专家 + 共享专家 + 逐层渐进式信息提取，解决"负迁移"。
  - 工业联系：腾讯视频/信息流多目标模型。

### 2.6 延迟反馈（Delayed Feedback）问题

- **Modeling Delayed Feedback in Display Advertising**（Olivier Chapelle，2014，KDD）
  - 核心思想：转化可能延迟发生（延迟分布未知）：用两个模型（是否转化 + 转化延迟时间）联合 EM/似然训练，把"尚未转化"与"不会转化"区分开。
  - 解决什么问题：训练时把还没转化的样本错标为负样本（false negative），系统性低估 CVR。
  - 工业联系：Criteo 展示广告；延迟反馈建模成为电商 CVR 的基础组件。
  - 链接：[ACM DL](https://dl.acm.org/doi/abs/10.1145/2623330.2623634)
- **A Nonparametric Delayed Feedback Model for Conversion Rate Prediction（noDe）**（Yuya Yoshikawa, Yusaku Imai，2018，KDD）
  - 核心思想：不假设延迟分布族，用非参数 Kaplan-Meier 型估计 + 神经网络，处理不同延迟分布。
- **Delayed Feedback Modeling for the Entire Space Conversion Rate Prediction（ESDF）**（Yanshi Wang, Jie Zhang, Qing Da, Anxiang Zeng（蚂蚁/阿里系），2020，arXiv）
  - 核心思想：ESDF 同时解决三难题：样本稀疏、选择偏差（全空间建模，借鉴 ESMM）、延迟反馈（生存分析 + 天粒度离散延迟建模，无分布假设）。
  - 链接：[arXiv:2011.11826](https://arxiv.org/abs/2011.11826)

---

## 3. 深度召回与匹配（Retrieval / Matching）

- **Learning Deep Structured Semantic Models for Web Search using Clickthrough Data（DSSM）**（Po-Sen Huang, Xiaodong He, Jianfeng Gao, Li Deng, Alex Acero, Larry Heck（微软），2013，CIKM）
  - 核心思想：双塔：query 与 doc 各自经多层非线性变换映射到公共语义空间，用点击数据训练，cosine 打分；开创"语义匹配"范式。
  - 工业联系：搜索/广告语义相关性；双塔 + ANN 检索架构的鼻祖。
  - 链接：[DBLP（CIKM 2013, pp. 2333–2338）](https://dblp.org/db/conf/cikm/cikm2013.html)
- **Deep Neural Networks for YouTube Recommendations**（Paul Covington, Jay Adams, Emre Sargin（Google），2016，ACM RecSys）
  - 核心思想：两阶段：候选生成（深度网络 + softmax 分类，学 user/context 向量）→ 排序（wide&deep 类）；"分类当检索"的经典技巧。
  - 工业联系：YouTube 级规模召回；被大量广告召回系统借鉴。
- **Embedding-based Retrieval in Facebook Search**（Jui-Ting Huang et al.（Meta），2020，KDD）
  - 核心思想：统一嵌入框架（双塔 + 个性化）：离线 ANN（Faiss）+ 在线服务；分享 embedding 冷启动、困难负样本、ANN 调参等工程经验。
  - 工业联系：Meta 搜索/社交图谱检索。
  - 链接：[arXiv:2006.11632](https://arxiv.org/abs/2006.11632)
- **Sampling-Bias-Corrected Neural Modeling for Large Corpus Item Recommendations**（Xinyang Yi et al.（Google），2019，ACM RecSys）
  - 核心思想：流式频率估计 + 重要性采样校正 softmax 偏置，让"分类召回"在大语料上无偏。
- **Learning Tree-based Deep Model for Recommender Systems（TDM）**（Han Zhu, Xiang Li, Pengye Zhang, Guozheng Li, Jie He, Han Li, Kun Gai（阿里），2018，KDD）
  - 核心思想：TDM：以 max-heap 树组织 item 层级结构，用 DNN 逐层预测用户对"节点"的兴趣，把检索从 O(N) 降到 O(log N)，兼顾检索效率与模型容量。
  - 解决什么问题：双塔内积表达力有限、ANN 与模型目标不一致；树结构让深度模型直接做检索。
  - 工业联系：阿里妈妈广告/推荐大规模召回。
  - 链接：[arXiv:1801.02294](https://arxiv.org/abs/1801.02294)
- **Joint Optimization of Tree-based Index and Deep Model for Recommender Systems（JTM）**（Han Zhu et al.（阿里），2019，NeurIPS）
  - 核心思想：JTM：树索引（由用户兴趣聚类构造）与深度模型联合交替优化，检索与模型目标统一。
  - 链接：[arXiv:1902.07565](https://arxiv.org/abs/1902.07565)
- **向量检索（ANN）基础设施**
  - **Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs（HNSW）**（Yury A. Malkov, Dmitry A. Yashunin，2016/2018，TPAMI）：图索引 ANN，事实上的工业标准之一。[arXiv:1603.09320](https://arxiv.org/abs/1603.09320)
  - **Billion-scale similarity search with GPUs（Faiss）**（Jeff Johnson, Matthijs Douze, Hervé Jégou，2017，IEEE TBD）：GPU 十亿级相似检索库，广告召回标配。[arXiv:1702.08734](https://arxiv.org/abs/1702.08734)
  - **Recent Approaches and Trends in Approximate Nearest Neighbor Search, with Remarks on Benchmarking**（Martin Aumüller 等，2023，IEEE Data Eng. Bulletin）：ANN 算法与评测综述。[PDF](http://sites.computer.org/debull/A23sept/p89.pdf)

---

## 4. 竞价与出价优化（RTB / OCPC / RL / Pacing / Bandit）

- **Optimal Real-Time Bidding for Display Advertising**（Weinan Zhang, Shuai Yuan, Jun Wang（UCL），2014，KDD）
  - 核心思想：把 RTB 出价建模为最优化问题：在预算与 KPI 约束下按竞胜函数（bid landscape）求最优出价；给出线性竞价下预算约束的解析解。
  - 工业联系：RTB/DSP 出价的理论框架。
- **Real-Time Bidding for Online Advertising: Measurement and Analysis**（Shuai Yuan, Jun Wang, Xiaoxue Zhao，2013，ADKDD）
  - 核心思想：发布并分析首个公开 RTB 数据集（iPinYou），刻画竞胜率、预算消耗等统计规律。
- **Optimized Cost per Click in Taobao Display Advertising（OCPC）**（Han Zhu, Junqi Jin, Chang Tan, Fei Pan, Yifan Zeng, Han Li, Kun Gai（阿里），2017，KDD）
  - 核心思想：OCPC 智能出价：平台以"转化率×点击率校准"驱动出价（eCPM = pCTR×pCVR×bid），并用 PID 控制实时调价，让广告主按转化目标（CPA）投放。
  - 解决什么问题：从按点击付费升级到按效果（转化）优化，广告主无需手工调价。
  - 工业联系：阿里妈妈 OCPC 的开创性论文；是 Google tCPA、Meta 等智能出价的同源思想。
  - 链接：[KDD 2017](https://www.kdd.org/kdd2017/papers/view/optimized-cost-per-click-in-taobao-display-advertising)
- **Real-Time Bidding by Reinforcement Learning in Display Advertising**（Han Cai, Kan Ren, Weinan Zhang, Kleanthis Malialis, Jun Wang, Yong Yu, Defeng Guo（UCL/上交），2017，WSDM）
  - 核心思想：把 RTB 出价建模为 MDP，用 RL（Q 网络）学出价策略；处理预算约束与延迟反馈。
  - 链接：[arXiv:1701.02490](https://arxiv.org/abs/1701.02490)
- **Budget Constrained Bidding by Model-Free Reinforcement Learning in Display Advertising**（Di Wu, Xiujun Chen, Xun Yang, Hao Wang, Qing Tan, Xiaoxun Zhang, Kun Gai（阿里），2018，CIKM）
  - 核心思想：无模型 RL（DDPG）解决预算约束下的出价（预算消耗平滑）。
  - 链接：[arXiv:1802.08365](https://arxiv.org/abs/1802.08365)
- **Deep Reinforcement Learning for Sponsored Search Real-time Bidding（DRLB）**（Jun Zhao, Guang Qiu, Ziyu Guan, Wei Zhao, Xiaofei He（阿里/浙大），2018，KDD）
  - 核心思想：SS-RTB：把 RTB 思想引入搜索广告（关键词级、小时级聚合的鲁棒 MDP + control-by-model），应对环境漂移；上线阿里电商搜索广告平台。
  - 注：用户给出的年份为 2019，实际发表为 **KDD 2018**（arXiv 提交于 2018-03）。
  - 链接：[arXiv:1803.00259](https://arxiv.org/abs/1803.00259)；[KDD 2018 列表](https://kdd.org/kdd2018/accepted-papers/view/deep-reinforcement-learning-for-sponsored-search-real-time-bidding)
- **Real-Time Bidding with Multi-Agent Reinforcement Learning in Display Advertising**（Junqi Jin et al.（阿里），2018，CIKM）：多智能体 RL 协调多个广告系列竞价。
- **Smart Pacing for Effective Online Ad Campaign Optimization**（Jian Xu, Kuang-chih Lee, Wentong Li, Hang Qi, Quan Lu（Yahoo），2015，KDD）
  - 核心思想：Smart Pacing：按流量价值自适应调节预算消耗速度（pacing），在预算约束下最大化效果。
  - 工业联系：Yahoo Gemini 广告系统；pacing 成为 DSP/平台标配模块。
  - 链接：[ACM DL](https://dl.acm.org/doi/epdf/10.1145/2783258.2788615)
- **Budget Pacing for Targeted Online Advertisements at LinkedIn**（Deepak Agarwal, Souvik Ghosh, Kai Wei, Siyu You，2014，KDD）
  - 核心思想：两阶段 pacing（预算分配 + 实时节流），平滑预算消耗、避免预算过早花完。
- **Pacing Equilibrium in First-Price Auction Markets**（Vincent Conitzer, Christian Kroer, Eric Sodomka, Nicolas E. Stier-Moses，2019（EC）/ 2022，*Management Science*）
  - 核心思想：一价拍卖 + pacing 下的市场均衡（pacing multiplier 均衡）：刻画均衡存在性、效率与收益；解释一价拍卖生态为何能稳定运行。
  - 链接：[Management Science](https://pubsonline.informs.org/doi/abs/10.1287/mnsc.2022.4310)
- **Bid Optimization by Multivariable Control in Display Advertising**（Xun Yang et al.（阿里），2019，KDD）
  - 核心思想：把 PID 推广到多变量控制（多 KPI 联合调节），保证 OCPC 类机制在约束下的稳定收敛。
- **Bandit 方法**
  - **A Contextual-Bandit Approach to Personalized News Article Recommendation**（Lihong Li, Wei Chu, John Langford, Robert E. Schapire（Yahoo/Microsoft），2010，WWW）：LinUCB（上下文 bandit），探索-利用平衡的奠基工作，广泛用于广告选择。[arXiv:1003.0146](https://arxiv.org/abs/1003.0146)
  - **An Empirical Evaluation of Thompson Sampling**（Olivier Chapelle, Lihong Li，2011，NeurIPS）：Thompson 采样在广告点击率环境下的实证评估。[ACM DL](https://dl.acm.org/doi/abs/10.5555/2986459.2986710)
  - **An Efficient Bandit Algorithm for Realtime Multivariate Optimization**（Daniel N. Hill, Houssam Nassif, Yi Liu, Anand Iyer, S.V.N. Vishwanathan（Amazon），2017，KDD）：Amazon 首页广告/页面布局的多变量实时优化 bandit。

---

## 5. 拍卖中学习（Learning in Auctions）与 Auto-bidding 理论研究（近年 AAAI/WWW/KDD/EC）

- **Learning in Repeated Auctions**（Thomas Nedelec, Clément Calauzènes, Noureddine El Karoui, Vianney Perchet，2022，*Foundations and Trends in Machine Learning*）
  - 核心思想：专著级综述：买家/卖家在重复拍卖中的在线学习（无悔学习、最优机制学习、bandit 反馈等），覆盖 GSP/一价/组合拍卖。
  - 链接：[DBLP](https://dblp.org/rec/journals/ftml/NedelecCKP22.html)
- **Optimal No-Regret Learning in Repeated First-Price Auctions**（Yanjun Han, Zhengyuan Zhou, Tsachy Weissman，*Operations Research*（在线 2020，正式 2022 后））
  - 核心思想：一价重复拍卖买家的最优无悔学习：给出 minimax 最优出价策略（低价试探→逐步逼近），刻画损失下界。
  - 链接：[Operations Research](https://pubsonline.informs.org/doi/references/10.1287/opre.2020.0282)
- **Learning in Repeated Auctions with Budgets: Regret Minimization and Equilibrium**（Santiago R. Balseiro, Yonatan Gur，2019，*Management Science* 65(9)）
  - 核心思想：带预算的重复拍卖中买家学习与平台均衡：dual（对偶）视角下 pacing/影子价格与无悔学习的关系。
  - 工业联系：auto-bidding 代理（tCPA）与预算约束的理论基础。
- **Autobidding with Constraints**（Gagan Aggarwal, Ashwinkumar Badanidiyuru, Aranyak Mehta，2019，WINE）
  - 核心思想：建模 auto-bidder（值最大化者 + ROI/预算约束），分析平台选择机制时的收益与效率。
  - 链接：[Springer](https://rd.springer.com/chapter/10.1007/978-3-030-35389-6_2)
- **Robust Auction Design in the Auto-bidding World**（Santiago Balseiro, Yuan Deng, Jieming Mao, Vahab Mirrokni, Song Zuo（Google），2021，NeurIPS）
  - 核心思想：广告主用 auto-bidder 时，平台应在"值最大化代理"假设下做鲁棒机制设计（含 randomized/确定性 GSP 变体），给出最优收益机制。
  - 链接：[NeurIPS 2021](https://neurips.cc/virtual/2021/poster/28614)
- **Efficiency of the Generalized Second-Price Auction for Value Maximizers**（Yuan Deng, Jieming Mao, Vahab Mirrokni, Hanrui Zhang, Song Zuo（Google），2021，WWW；扩展版 arXiv 2023 加入 M. Mahdian）
  - 核心思想：auto-bidding 世界下 GSP 的 PoA 分析：GSP 对值最大化者的 PoA 可能为 0，而 VCG 为 1/2；PoA 与位置折扣因子（slot CTR 比率）的平滑度相关。
  - 解决什么问题：解释为什么 auto-bidder 普及后平台要从 GSP 转向 VCG 或混合机制（Google 2020 年后的实际变化）。
  - 链接：[arXiv:2310.03105](https://arxiv.org/abs/2310.03105)
- **Non-uniform Bid-scaling and Equilibria for Different Auctions: An Empirical Study**（Yuan Deng, Jieming Mao, Vahab Mirrokni, Yifeng Teng, Song Zuo（Google），2024，WWW）
  - 核心思想：用真实广告拍卖数据分析非均匀 bid-scaling 下的均衡结构（GSP/VCG/一价），验证理论预测。
  - 链接：[ACM DL](https://dl.acm.org/doi/pdf/10.1145/3589334.3645659)
- **An Efficient Deep Distribution Network for Bid Shading in First-Price Auctions**（Tian Zhou, Hao He, Shengzhao Chen, et al.（阿里），2021，KDD）
  - 核心思想：一价拍卖下的 bid shading：用深度分布网络预测次高价分布，学出"刚好赢且不多付"的出价；直接服务广告 DSP 真实流量。
  - 链接：KDD 2021（阿里妈妈）。
- **Optimal Mechanisms for Value Maximizers with Budget Constraints via Target Clipping**（Yuan Deng, Jieming Mao, Vahab Mirrokni, Song Zuo，2023，ACM EC）：带预算约束的 auto-bidder 最优机制（target clipping），延续上述理论线。

---

## 6. 前沿方向（2023–2026）：LLM × 搜索广告

### 6.1 LLM 综述与范式

- **How Can Recommender Systems Benefit from Large Language Models: A Survey**（Jianghao Lin et al.，2025，ACM TOIS；arXiv 2023）
  - 核心思想：系统梳理 LLM 融入推荐/预估的方式（LLM 当特征编码器、当预测器、当 agent 等），是进入 LLM4Ads 的必读综述。
  - 链接：[ACM DL](https://dl.acm.org/doi/10.1145/3678004)；[arXiv:2306.05817](https://arxiv.org/abs/2306.05817)
- **A Survey of Generative Search and Recommendation in the Era of Large Language Models**（Yongqi Li, Xinyu Lin, Wenjie Wang, Fuli Feng, et al.，2024，arXiv）
  - 核心思想：统一框架梳理"生成式搜索/推荐/检索"（docID 生成式检索、answer 生成等）。
  - 链接：[arXiv:2404.16924](https://arxiv.org/abs/2404.16924)

### 6.2 Query 理解 / 广告检索 × LLM

- **Unified Generative & Dense Retrieval for Query Rewriting in Sponsored Search**（阿里，2023，CIKM）
  - 核心思想：把生成式改写与稠密检索统一，用于搜索广告 query 改写→扩大召回。
  - 链接：[ACM DL](https://dl.acm.org/doi/pdf/10.1145/3583780.3615459)
- **Real-time Ad Retrieval via LLM-generative Commercial Intention for Sponsored Search Advertising**（2025，EMNLP）
  - 核心思想：用 LLM 在线生成"商业意图"辅助实时广告召回（生成式意图与广告匹配）。
  - 链接：[ACL Anthology](https://aclanthology.org/2025.emnlp-main.1473/)
- **VALUE: Value-Aware Large Language Model for Query Rewriting via Weighted Trie in Sponsored Search**（2026，ACM DL）
  - 核心思想：query 改写里融入"商业价值"约束（加权 Trie 约束解码），生成既相关又有变现价值的 query。
  - 链接：[ACM DL](https://dl.acm.org/doi/10.1145/3770854.3783951)
- **Enhancement of E-commerce Sponsored Search Relevancy with LLM**（2026，arXiv 预印本）
  - 核心思想：用 LLM 提升电商搜索广告相关性（标注/重写/相关性判断）。
  - 链接：[arXiv:2607.03886](https://arxiv.org/abs/2607.03886)

### 6.3 LLM-based CTR / 用户建模

- **Singleton CTR Prediction: Towards Single-User Modeling Paradigm with Large Language Models**（Chang 等，2025，WWW）
  - 核心思想：用 LLM 做"单用户级"CTR 建模（每个用户一个模型/上下文），探索 LLM 在点击预估中的新范式。
- **Generative Click-Through Rate Prediction with Applications to Search Advertising**（2025/2026，TechRxiv 预印本）
  - 核心思想：生成式 CTR 预估（输出点击分布的生成建模），应用于搜索广告。
  - 链接：[TechRxiv](https://www.techrxiv.org/doi/pdf/10.36227/techrxiv.176523089.94266134/v1)
- 附：**Toward a Benchmark for CTR Prediction in Online Advertising: Datasets, Evaluation Protocols and Perspectives**（2025，arXiv）：广告 CTR 基准化建设，为 LLM 时代 CTR 评估打基础。[arXiv:2512.01179](https://arxiv.org/abs/2512.01179)

### 6.4 LLM Bidder / 拍卖 Agent

- **LLM Bidders Preserve the Mechanism-Level Orderings of Human Bidders**（Anand V. Shah, Kehang Zhu, Yanchen Jiang, Jeffrey G. Wang, Arif K. Dayi, John J. Horton, David C. Parkes，2025，arXiv）
  - 核心思想：用 5 个 LLM 在 7 种实验室拍卖设置下当 bidder，与人类行为基准对比：LLM 保持"机制难度排序"（一价难于二价、升钟优于密封），说明 LLM 可作拍卖机制研究的低成本被试/代理。
  - 链接：[arXiv:2507.09083](https://arxiv.org/abs/2507.09083)
- **Large Language Models as Bidding Agents in Repeated HetNet Auction**（2025，IEEE）
  - 核心思想：LLM 在重复频谱拍卖中作竞价代理，验证其策略行为。
  - 链接：[IEEE Xplore](https://ieeexplore.ieee.org/document/11555327)

### 6.5 生成式广告创意 / 多模态

- **CTR-Driven Advertising Image Generation with Multimodal Large Language Models**（2025，arXiv）
  - 核心思想：以 CTR 为驱动目标，用多模态 LLM 生成/优化广告创意图片（指令化产品信息融入）。
  - 链接：[arXiv:2502.06823](https://arxiv.org/abs/2502.06823)
- **Generative AI for Dynamic Ad Copy Creation and Optimization in E-Commerce**（2025/2026，IEEE）
  - 核心思想：GenAI 动态生成与优化电商广告文案。
  - 链接：[IEEE Xplore](https://ieeexplore.ieee.org/abstract/document/11379485)
- **Generative AI Advertising as a Problem of Trustworthy Commercial Intervention**（2026，arXiv）
  - 核心思想：把生成式 AI 广告视为"商业干预"问题，讨论可信、可控与伦理框架。
  - 链接：[arXiv:2605.18673](https://arxiv.org/abs/2605.18673)
- **Image Matters: Jointly Train Advertising CTR Model with Image Representation of Ad and User Behavior**（Tiezheng Ge 等（阿里），2018，CIKM）
  - 核心思想：把广告图片的视觉表征与用户行为视觉表征联合进 CTR 模型（多模态广告预估的开创性工作）。

### 6.6 生成式检索（Generative Retrieval）用于广告/电商

- **Transformer Memory as a Differentiable Search Index（DSI）**（Yi Tay et al.（Google），2022，NeurIPS）
  - 核心思想：把整个文档索引"装进"Transformer 参数，query→docID 直接生成，取消显式索引/ANN。
  - 链接：[arXiv:2202.06991](https://arxiv.org/abs/2202.06991)
- **Recommendation as Language Processing (RLP): A Unified Pretrain, Personalized Prompt & Predict Paradigm (P5)**（Shijie Geng, Shuchang Liu, Zuohui Fu, Yingqiang Ge, Yongfeng Zhang，2022，ACM RecSys）
  - 核心思想：text-to-text 统一推荐（多任务+个性化 prompt），生成式推荐范式的重要代表。
  - 链接：[arXiv:2203.13366](https://arxiv.org/abs/2203.13366)
- **Recommender Systems with Generative Retrieval（TIGER）**（Shashank Rajput et al.（Google），2023，NeurIPS）
  - 核心思想：TIGER：用 RQ-VAE 给每个 item 生成"语义 ID"，seq2seq 直接生成下一 item 的语义 ID；生成式检索在推荐上的里程碑。
  - 链接：[arXiv:2305.05065](https://arxiv.org/abs/2305.05065)
- **Hi-Gen: Generative Retrieval for Large-Scale Personalized E-commerce Search**（Yanjing Wu, Yinfu Feng, et al.（Lazada/阿里），2024，ICDM）
  - 核心思想：面向电商个性化搜索的生成式检索：效率感知的语义编码 + 类别引导分层 docID + 位置感知损失；线上召回 3.3%–4.6% Recall@1 提升。
  - 链接：[arXiv:2404.15675](https://arxiv.org/abs/2404.15675)

### 6.7 端到端广告系统（工业动态，非正式学术文献）

- Google：AI Overviews/AI Mode 中植入搜索广告、Gemini 驱动的创意生成与智能出价（Performance Max）；2020 年前后广告拍卖由 GSP 向混合机制/一价演进（与 Deng et al. WWW 2021 理论一致）。
- Meta：Advantage+ 全自动投放（受众/创意/出价端到端自动）。
- 阿里/京东：OCPC 之后的"全域智能投放"+ LLM 创意生成（如京东零售广告创意生成落地，见开发者社区文章）。
- 学术端到端形态正在出现（生成式检索 + 生成式出价 agent + 生成式创意的统一 agent 化），尚无公认的旗舰论文，是 2025–2026 年的活跃空白点。

---

## 7. 高质量综述（Survey）推荐

1. **Auto-Bidding and Auctions in Online Advertising: A Survey**（Gagan Aggarwal, Ashwinkumar Badanidiyuru, Santiago R. Balseiro, Yuan Deng, et al.（Google 等），2023，*ACM SIGecom Exchanges* 22(1)）
   - 覆盖：auto-bidding 代理模型、预算/ROI 约束、GSP/VCG/一价机制、均衡与机制设计。是第 5 节领域最系统的综述。
   - 链接：[PDF](http://www.sigecom.org/exchanges/volume_22/1/AGGARWAL.pdf)；[ACM DL](https://dl.acm.org/doi/10.1145/3699824.3699838)
2. **Deep Learning for Click-Through Rate Estimation**（Weinan Zhang, Jiarui Qin, Wei Guo, Ruiming Tang, Xiuqiang He，2021，IJCAI Survey Track）
   - 覆盖：CTR 预估的完整技术栈（LR/FM/深度模型/行为序列/多任务/embedding 训练）。
   - 链接：[arXiv:2104.10584](https://arxiv.org/abs/2104.10584)；[IJCAI 2021](https://ijcai.org/proceedings/2021/bibtex/636)
3. **Sponsored Search Auctions: Recent Advances and Future Directions**（Tao Qin 等，2014，*ACM Transactions on Intelligent Systems and Technology* 5(4)）
   - 覆盖：搜索广告拍卖的机制与算法进展（微软亚洲研究院视角）。
   - 链接：[DBLP](https://dblp.org/rec/journals/tist/QinCL14.html)
4. **Learning in Repeated Auctions**（Nedelec, Calauzènes, El Karoui, Perchet，2022，FTML）——拍卖中学习的专著级综述。[DBLP](https://dblp.org/rec/journals/ftml/NedelecCKP22.html)
5. **How Can Recommender Systems Benefit from Large Language Models: A Survey**（Lin et al.，2025，ACM TOIS）——LLM×预估/推荐的综述。[arXiv:2306.05817](https://arxiv.org/abs/2306.05817)
6. **A Survey of Generative Search and Recommendation in the Era of Large Language Models**（Li et al.，2024，arXiv）——生成式检索/推荐综述。[arXiv:2404.16924](https://arxiv.org/abs/2404.16924)
7. （补充）**Sponsored Search Auctions（Chapter 28, Algorithmic Game Theory）**（Lahaie, Pennock, Saberi, Vohra，2007）与 **Sponsored Search Auctions: Research Opportunities in Marketing**（Yao & Mela，2009，*Foundations and Trends in Marketing* 3(2)）——经济学/营销学视角的经典综述。

---

## 附：来源 URL 清单

**拍卖机制**
- https://www.aeaweb.org/articles?id=10.1257/aer.97.1.242 （Edelman et al., AER 2007）
- http://www.sigecom.org/ec18/Test_of_time-award.pdf （GSP Test-of-Time）
- https://www.cambridge.org/core/books/abs/algorithmic-game-theory/sponsored-search-auctions/B872CED31D00F2EFAAAD4D97D8361F74 （Lahaie et al. 章节）
- https://dl.acm.org/doi/abs/10.1287/ijoc.1050.0135 （Feng et al. 2007）
- https://arxiv.org/abs/1706.03459 （RegretNet）

**CTR/CVR**
- https://dl.acm.org/doi/10.1145/1242572.1242643 （Richardson WWW 2007）
- https://discovery.ucl.ac.uk/id/eprint/1395202/ （Graepel ICML 2010）
- https://dblp.org/rec/conf/kdd/McMahanHSYEGNPDGCLWHBK13.html （McMahan KDD 2013）
- https://dl.acm.org/doi/10.1145/2648584.2648589 （Facebook ADKDD 2014）
- https://arxiv.org/abs/1606.07792 （Wide & Deep）
- https://arxiv.org/abs/1703.04247 （DeepFM）
- https://arxiv.org/abs/1611.00144 （PNN）
- https://arxiv.org/abs/1708.05123 （DCN）
- https://arxiv.org/abs/2008.13535 （DCN V2）
- https://arxiv.org/abs/1803.05170 （xDeepFM）
- https://arxiv.org/abs/1706.06978 （DIN）
- https://arxiv.org/abs/1809.03672 （DIEN）
- https://dl.acm.org/doi/abs/10.1145/3209978.3210104 （ESMM SIGIR 2018）
- https://arxiv.org/abs/1804.07931 （ESMM arXiv）
- https://arxiv.org/abs/1910.07099 （ESM²）
- https://dl.acm.org/doi/10.1145/3397271.3401443 （ESM² SIGIR 2020 版）
- https://dl.acm.org/doi/abs/10.1145/2623330.2623634 （Chapelle KDD 2014 延迟反馈）
- https://arxiv.org/abs/2011.11826 （ESDF）

**召回与匹配**
- https://dblp.org/db/conf/cikm/cikm2013.html （DSSM CIKM 2013）
- https://arxiv.org/abs/2006.11632 （Meta EBR KDD 2020）
- https://arxiv.org/abs/1801.02294 （TDM）
- https://arxiv.org/abs/1902.07565 （JTM）
- https://arxiv.org/abs/1603.09320 （HNSW）
- https://arxiv.org/abs/1702.08734 （Faiss）
- http://sites.computer.org/debull/A23sept/p89.pdf （ANN 综述 2023）

**竞价与出价**
- https://www.kdd.org/kdd2017/papers/view/optimized-cost-per-click-in-taobao-display-advertising （OCPC）
- https://arxiv.org/abs/1701.02490 （RTB RL WSDM 2017）
- https://arxiv.org/abs/1802.08365 （预算约束 RL CIKM 2018）
- https://arxiv.org/abs/1803.00259 （DRLB KDD 2018）
- https://dl.acm.org/doi/epdf/10.1145/2783258.2788615 （Smart Pacing KDD 2015）
- https://pubsonline.informs.org/doi/abs/10.1287/mnsc.2022.4310 （Pacing Equilibrium）
- https://arxiv.org/abs/1003.0146 （LinUCB WWW 2010）
- https://dl.acm.org/doi/abs/10.5555/2986459.2986710 （Thompson Sampling NeurIPS 2011）

**拍卖学习与 auto-bidding 理论**
- https://dblp.org/rec/journals/ftml/NedelecCKP22.html （Learning in repeated auctions）
- https://pubsonline.informs.org/doi/references/10.1287/opre.2020.0282 （No-regret 一价拍卖）
- https://rd.springer.com/chapter/10.1007/978-3-030-35389-6_2 （Autobidding with Constraints, WINE 2019）
- https://neurips.cc/virtual/2021/poster/28614 （Robust Auction Design, NeurIPS 2021）
- https://arxiv.org/abs/2310.03105 （GSP for Value Maximizers, WWW 2021/arXiv 2023）
- https://dl.acm.org/doi/pdf/10.1145/3589334.3645659 （Non-uniform Bid-scaling, WWW 2024）
- http://www.sigecom.org/exchanges/volume_22/1/AGGARWAL.pdf （Auto-bidding Survey）
- https://dl.acm.org/doi/10.1145/3699824.3699838 （Auto-bidding Survey ACM DL）

**LLM 与前沿**
- https://dl.acm.org/doi/10.1145/3678004 （LLM4Rec 综述 TOIS 2025）；https://arxiv.org/abs/2306.05817
- https://arxiv.org/abs/2404.16924 （生成式搜索/推荐综述）
- https://dl.acm.org/doi/pdf/10.1145/3583780.3615459 （Query Rewriting CIKM 2023）
- https://aclanthology.org/2025.emnlp-main.1473/ （LLM 商业意图广告召回 EMNLP 2025）
- https://dl.acm.org/doi/10.1145/3770854.3783951 （VALUE Query Rewriting 2026）
- https://arxiv.org/abs/2607.03886 （LLM 赞助搜索相关性 2026）
- https://arxiv.org/abs/2507.09083 （LLM Bidders）
- https://ieeexplore.ieee.org/document/11555327 （LLM Bidding Agents IEEE 2025）
- https://arxiv.org/abs/2502.06823 （CTR 驱动的广告图生成）
- https://ieeexplore.ieee.org/abstract/document/11379485 （GenAI 广告文案）
- https://arxiv.org/abs/2605.18673 （GenAI 广告可信干预 2026）
- https://www.techrxiv.org/doi/pdf/10.36227/techrxiv.176523089.94266134/v1 （Generative CTR）
- https://arxiv.org/abs/2512.01179 （CTR benchmark 2025）
- https://arxiv.org/abs/2202.06991 （DSI）
- https://arxiv.org/abs/2203.13366 （P5/RLP）
- https://arxiv.org/abs/2305.05065 （TIGER）
- https://arxiv.org/abs/2404.15675 （Hi-Gen ICDM 2024）

**综述**
- https://arxiv.org/abs/2104.10584 （Deep CTR Survey, IJCAI 2021）；https://ijcai.org/proceedings/2021/bibtex/636
- https://dblp.org/rec/journals/tist/QinCL14.html （Sponsored search auctions 综述 TIST 2014）

**其他参考**
- https://icml.cc/Conferences/2010/abstracts.html （ICML 2010）
- https://kdd.org/kdd2018/accepted-papers/view/deep-reinforcement-learning-for-sponsored-search-real-time-bidding （KDD 2018 DRLB）
