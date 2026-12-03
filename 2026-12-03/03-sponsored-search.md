# arXiv 论文记录

> 查询：sponsored search · 共 7 篇 · 生成 2026-12-03T14:35:20+08:00

| # | 标题 | 领域 | 发布时间 | 链接 |
|---|---|---|---|---|
| 1 | [Enhancement of E-commerce Sponsored Search Relevancy with LLM](https://arxiv.org/abs/2607.03886) | cs.IR | 2026-07-04 | [abs](https://arxiv.org/abs/2607.03886) · [pdf](https://arxiv.org/pdf/2607.03886) |
| 2 | [Adaptive Ad Load Design for Sponsored Search Markets: Evidence, Theory, and Deployment](https://arxiv.org/abs/2607.14418) | cs.LG | 2026-07-15 | [abs](https://arxiv.org/abs/2607.14418) · [pdf](https://arxiv.org/pdf/2607.14418) |
| 3 | [Align before Search: Aligning Ads Image to Text for Accurate Cross-Modal Sponsored Search](https://arxiv.org/abs/2309.16141) | cs.CV | 2023-09-28 | [abs](https://arxiv.org/abs/2309.16141) · [pdf](https://arxiv.org/pdf/2309.16141) |
| 4 | [Individually-Fair Auctions for Multi-Slot Sponsored Search](https://arxiv.org/abs/2204.04136) | cs.GT | 2022-04-08 | [abs](https://arxiv.org/abs/2204.04136) · [pdf](https://arxiv.org/pdf/2204.04136) |
| 5 | [KP-Agent: Keyword Pruning in Sponsored Search Advertising via LLM-Powered Contextual Bandits](https://arxiv.org/abs/2601.05257) | cs.IR | 2025-10-20 | [abs](https://arxiv.org/abs/2601.05257) · [pdf](https://arxiv.org/pdf/2601.05257) |
| 6 | [Keyword Optimization in Sponsored Search Advertising: A Multi-Level Computational Framework](https://arxiv.org/abs/2202.13506) | cs.IR | 2022-02-28 | [abs](https://arxiv.org/abs/2202.13506) · [pdf](https://arxiv.org/pdf/2202.13506) |
| 7 | [Hybrid Advertising in the Sponsored Search](https://arxiv.org/abs/2507.07711) | cs.GT | 2025-07-10 | [abs](https://arxiv.org/abs/2507.07711) · [pdf](https://arxiv.org/pdf/2507.07711) |

## 摘要

### 1. Enhancement of E-commerce Sponsored Search Relevancy with LLM

- 作者：Md Omar Faruk Rokon, Andrei Simion, Weizhi Du, Musen Wen, Hong Yao, Kuang-chih Lee
- 领域：`cs.IR`（全部：cs.IR, cs.AI）
- 发布：2026-07-04 · 更新：2026-07-04
- 链接：https://arxiv.org/abs/2607.03886 · PDF：https://arxiv.org/pdf/2607.03886
- 备注：eCom 24: ACM SIGIR Workshop on eCommerce, July 18, 2024, Washington, DC, USA
- 入库：2026-12-03T14:35:20+08:00

> Sponsored search plays a crucial role as a revenue stream for search engines, wherein advertisers competitively bid on keywords that align with the users' search queries. The task of matching relevant keywords to these queries is complicated by the vast and ever-evolving space of keywords, the ambiguity of user and advertiser intentions, and the wide range of topics and languages involved. Consequently, ensuring that ads are pertinent to user queries presents significant challenges. In the fast-paced world of e-commerce, the accuracy of sponsored search results is vital for boosting user satisfaction and optimizing business operations. This paper presents the development of an advanced Ad Relevance Model within a sponsored search framework, utilizing the power of a pretrained large language model. We detail a pioneering adaptation of the LLAMA2 7B model through Low-Rank Adaptation (LoRA), which markedly enhances search precision and operational efficiency, thus opening new avenues for improving user interactions in extensive online marketplaces such as Walmart.com. We introduce a novel query and ad title classifier, which discerns the relevance of search interactions across three categories: Relevant, Partially Relevant, and Irrelevant. Our approach involved adapting the pretrained model specifically for the e-commerce sponsored search context, training it on a large dataset. The fine-tuned model demonstrated a marked improvement in ad relevance accuracy, achieving 89.43% accuracy on a comprehensive test dataset -- outperforming both the baseline model and other advanced language models like GPT-4. The integration of LoRA with the based model represents a significant stride in customizing language models for e-commerce applications, resulting in enhanced search accuracy, cost efficiency, and operational privacy -- a triad essential for the modern digital marketplace.

### 2. Adaptive Ad Load Design for Sponsored Search Markets: Evidence, Theory, and Deployment

- 作者：Mohammad Rashid, Hema Yoganarasimhan
- 领域：`cs.LG`（全部：cs.LG, econ.GN）
- 发布：2026-07-15 · 更新：2026-07-15
- 链接：https://arxiv.org/abs/2607.14418 · PDF：https://arxiv.org/pdf/2607.14418
- 备注：54 pages
- 入库：2026-12-03T14:35:20+08:00

> Ad-load design is a central supply-side decision in sponsored search: more sponsored slots can raise revenue, but may crowd out organic results and degrade user outcomes. We study this trade-off using a large-scale randomized field experiment on an Android app store, where over five million users are exposed to one through six sponsored slots. Increasing ad load raises revenue by up to 43%, but reduces total search conversions by up to 5% and daily engagement by up to 2.2%. These average effects mask substantial heterogeneity: additional slots generate large revenue gains for high-ad-conversion queries, but little or negative marginal revenue for low-conversion queries. The trade-off also shifts within query as advertiser composition changes, such as brand-advertiser presence. Motivated by these findings, we design and deploy a novel adaptive algorithm -- exploration-augmented Locally Adaptive Ad Load (e-LAAL). e-LAAL combines LAAL, a model-free query-level decision rule that updates ad-load recommendations using recent outcomes, with static exploration arms that maintain support and provide fixed-policy counterfactual benchmarks. We provide a finite-time dynamic-regret guarantee for the e-LAAL architecture. In a platform-level production deployment serving 22.3 million users and 77.6 million searches, e-LAAL improves the empirical revenue--conversion trade-off relative to deployed static benchmarks and outperforms uniform and historical query-dependent static benchmarks.

### 3. Align before Search: Aligning Ads Image to Text for Accurate Cross-Modal Sponsored Search

- 作者：Yuanmin Tang, Jing Yu, Keke Gai, Yujing Wang, Yue Hu, Gang Xiong, Qi Wu
- 领域：`cs.CV`（全部：cs.CV）
- 发布：2023-09-28 · 更新：2023-09-28
- 链接：https://arxiv.org/abs/2309.16141 · PDF：https://arxiv.org/pdf/2309.16141
- 入库：2026-12-03T14:35:20+08:00

> Cross-Modal sponsored search displays multi-modal advertisements (ads) when consumers look for desired products by natural language queries in search engines. Since multi-modal ads bring complementary details for query-ads matching, the ability to align ads-specific information in both images and texts is crucial for accurate and flexible sponsored search. Conventional research mainly studies from the view of modeling the implicit correlations between images and texts for query-ads matching, ignoring the alignment of detailed product information and resulting in suboptimal search performance.In this work, we propose a simple alignment network for explicitly mapping fine-grained visual parts in ads images to the corresponding text, which leverages the co-occurrence structure consistency between vision and language spaces without requiring expensive labeled training data. Moreover, we propose a novel model for cross-modal sponsored search that effectively conducts the cross-modal alignment and query-ads matching in two separate processes. In this way, the model matches the multi-modal input in the same language space, resulting in a superior performance with merely half of the training data. Our model outperforms the state-of-the-art models by 2.57% on a large commercial dataset. Besides sponsored search, our alignment method is applicable for general cross-modal search. We study a typical cross-modal retrieval task on the MSCOCO dataset, which achieves consistent performance improvement and proves the generalization ability of our method. Our code is available at https://github.com/Pter61/AlignCMSS/

### 4. Individually-Fair Auctions for Multi-Slot Sponsored Search

- 作者：Shuchi Chawla, Rojin Rezvan, Nathaniel Sauerberg
- 领域：`cs.GT`（全部：cs.GT）
- 发布：2022-04-08 · 更新：2022-04-08
- 链接：https://arxiv.org/abs/2204.04136 · PDF：https://arxiv.org/pdf/2204.04136
- 入库：2026-12-03T14:35:20+08:00

> We design fair sponsored search auctions that achieve a near-optimal tradeoff between fairness and quality. Our work builds upon the model and auction design of Chawla and Jagadeesan \cite{CJ22}, who considered the special case of a single slot. We consider sponsored search settings with multiple slots and the standard model of click through rates that are multiplicatively separable into an advertiser-specific component and a slot-specific component. When similar users have similar advertiser-specific click through rates, our auctions achieve the same near-optimal tradeoff between fairness and quality as in \cite{CJ22}. When similar users can have different advertiser-specific preferences, we show that a preference-based fairness guarantee holds. Finally, we provide a computationally efficient algorithm for computing payments for our auctions as well as those in previous work, resolving another open direction from \cite{CJ22}.

### 5. KP-Agent: Keyword Pruning in Sponsored Search Advertising via LLM-Powered Contextual Bandits

- 作者：Hou-Wan Long, Yicheng Song, Zidong Wang, Tianshu Sun
- 领域：`cs.IR`（全部：cs.IR, cs.AI）
- 发布：2025-10-20 · 更新：2025-10-20
- 链接：https://arxiv.org/abs/2601.05257 · PDF：https://arxiv.org/pdf/2601.05257
- 入库：2026-12-03T14:35:20+08:00

> Sponsored search advertising (SSA) requires advertisers to constantly adjust keyword strategies. While bid adjustment and keyword generation are well-studied, keyword pruning-refining keyword sets to enhance campaign performance-remains under-explored. This paper addresses critical inefficiencies in current practices as evidenced by a dataset containing 0.5 million SSA records from a pharmaceutical advertiser on search engine Meituan, China's largest delivery platform. We propose KP-Agent, an LLM agentic system with domain tool set and a memory module. By modeling keyword pruning within a contextual bandit framework, KP-Agent generates code snippets to refine keyword sets through reinforcement learning. Experiments show KP-Agent improves cumulative profit by up to 49.28% over baselines.

### 6. Keyword Optimization in Sponsored Search Advertising: A Multi-Level Computational Framework

- 作者：Yanwu Yang, Bernard J. Jansen, Yinghui Yang, Xunhua Guo, Daniel Zeng
- 领域：`cs.IR`（全部：cs.IR, cs.AI）
- 发布：2022-02-28 · 更新：2022-02-28
- 链接：https://arxiv.org/abs/2202.13506 · PDF：https://arxiv.org/pdf/2202.13506
- 备注：21 pages, 3 figures,1 table
- 期刊/会议：IEEE Intelligent Systems, 34(1), 32 - 42 (2019)
- DOI：10.1109/MIS.2019.2893590
- 入库：2026-12-03T14:35:20+08:00

> In sponsored search advertising, keywords serve as an essential bridge linking advertisers, search users and search engines. Advertisers have to deal with a series of keyword decisions throughout the entire lifecycle of search advertising campaigns. This paper proposes a multi-level and closed-form computational framework for keyword optimization (MKOF) to support various keyword decisions. Based on this framework, we develop corresponding optimization strategies for keyword targeting, keyword assignment and keyword grouping at different levels (e.g., market, campaign and adgroup). With two real-world datasets obtained from past search advertising campaigns, we conduct computational experiments to evaluate our keyword optimization framework and instantiated strategies. Experimental results show that our method can approach the optimal solution in a steady way, and it outperforms two baseline keyword strategies commonly used in practice. The proposed MKOF framework also provides a valid experimental environment to implement and assess various keyword strategies in sponsored search advertising.

### 7. Hybrid Advertising in the Sponsored Search

- 作者：Zhen Zhang, Weian Li, Yuhan Wang, Qi Qi, Kun Huang
- 领域：`cs.GT`（全部：cs.GT）
- 发布：2025-07-10 · 更新：2025-07-10
- 链接：https://arxiv.org/abs/2507.07711 · PDF：https://arxiv.org/pdf/2507.07711
- 入库：2026-12-03T14:35:20+08:00

> Online advertisements are a primary revenue source for e-commerce platforms. Traditional advertising models are store-centric, selecting winning stores through auction mechanisms. Recently, a new approach known as joint advertising has emerged, which presents sponsored bundles combining one store and one brand in ad slots. Unlike traditional models, joint advertising allows platforms to collect payments from both brands and stores. However, each of these two advertising models appeals to distinct user groups, leading to low click-through rates when users encounter an undesirable advertising model. To address this limitation and enhance generality, we propose a novel advertising model called ''Hybrid Advertising''. In this model, each ad slot can be allocated to either an independent store or a bundle. To find the optimal auction mechanisms in hybrid advertising, while ensuring nearly dominant strategy incentive compatibility and individual rationality, we introduce the Hybrid Regret Network (HRegNet), a neural network architecture designed for this purpose. Extensive experiments on both synthetic and real-world data demonstrate that the mechanisms generated by HRegNet significantly improve platform revenue compared to established baseline methods.
