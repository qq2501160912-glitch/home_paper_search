# arXiv 论文记录

> 查询：delayed feedback · 共 3 篇 · 生成 2026-12-03T14:35:05+08:00

| # | 标题 | 领域 | 发布时间 | 链接 |
|---|---|---|---|---|
| 1 | [Entire Space Cascade Delayed Feedback Modeling for Effective Conversion Rate Prediction](https://arxiv.org/abs/2308.04768) | cs.IR | 2023-08-09 | [abs](https://arxiv.org/abs/2308.04768) · [pdf](https://arxiv.org/pdf/2308.04768) |
| 2 | [Delayed Feedback Modeling for the Entire Space Conversion Rate Prediction](https://arxiv.org/abs/2011.11826) | cs.LG | 2020-11-24 | [abs](https://arxiv.org/abs/2011.11826) · [pdf](https://arxiv.org/pdf/2011.11826) |
| 3 | [Unbiased Delayed Feedback Label Correction for Conversion Rate Prediction](https://arxiv.org/abs/2307.12756) | cs.IR | 2023-07-24 | [abs](https://arxiv.org/abs/2307.12756) · [pdf](https://arxiv.org/pdf/2307.12756) |

## 摘要

### 1. Entire Space Cascade Delayed Feedback Modeling for Effective Conversion Rate Prediction

- 作者：Yunfeng Zhao, Xu Yan, Xiaoqiang Gui, Shuguang Han, Xiang-Rong Sheng, Guoxian Yu, Jufeng Chen, Zhao Xu, Bo Zheng
- 领域：`cs.IR`（全部：cs.IR）
- 发布：2023-08-09 · 更新：2023-08-09
- 链接：https://arxiv.org/abs/2308.04768 · PDF：https://arxiv.org/pdf/2308.04768
- 备注：Accepted to CIKM'23
- 入库：2026-12-03T14:35:05+08:00

> Conversion rate (CVR) prediction is an essential task for large-scale e-commerce platforms. However, refund behaviors frequently occur after conversion in online shopping systems, which drives us to pay attention to effective conversion for building healthier shopping services. This paper defines the probability of item purchasing without any subsequent refund as an effective conversion rate (ECVR). A simple paradigm for ECVR prediction is to decompose it into two sub-tasks: CVR prediction and post-conversion refund rate (RFR) prediction. However, RFR prediction suffers from data sparsity (DS) and sample selection bias (SSB) issues, as the refund behaviors are only available after user purchase. Furthermore, there is delayed feedback in both conversion and refund events and they are sequentially dependent, named cascade delayed feedback (CDF), which significantly harms data freshness for model training. Previous studies mainly focus on tackling DS and SSB or delayed feedback for a single event. To jointly tackle these issues in ECVR prediction, we propose an Entire space CAscade Delayed feedback modeling (ECAD) method. Specifically, ECAD deals with DS and SSB by constructing two tasks including CVR prediction and conversion \& refund rate (CVRFR) prediction using the entire space modeling framework. In addition, it carefully schedules auxiliary tasks to leverage both conversion and refund time within data to alleviate CDF. Experimental results on the offline industrial dataset and online A/B testing demonstrate the effectiveness of ECAD. In addition, ECAD has been deployed in one of the recommender systems in Alibaba, contributing to a significant improvement of ECVR.

### 2. Delayed Feedback Modeling for the Entire Space Conversion Rate Prediction

- 作者：Yanshi Wang, Jie Zhang, Qing Da, Anxiang Zeng
- 领域：`cs.LG`（全部：cs.LG）
- 发布：2020-11-24 · 更新：2020-11-24
- 链接：https://arxiv.org/abs/2011.11826 · PDF：https://arxiv.org/pdf/2011.11826
- 入库：2026-12-03T14:35:05+08:00

> Estimating post-click conversion rate (CVR) accurately is crucial in E-commerce. However, CVR prediction usually suffers from three major challenges in practice: i) data sparsity: compared with impressions, conversion samples are often extremely scarce; ii) sample selection bias: conventional CVR models are trained with clicked impressions while making inference on the entire space of all impressions; iii) delayed feedback: many conversions can only be observed after a relatively long and random delay since clicks happened, resulting in many false negative labels during training. Previous studies mainly focus on one or two issues while ignoring the others. In this paper, we propose a novel neural network framework ESDF to tackle the above three challenges simultaneously. Unlike existing methods, ESDF models the CVR prediction from a perspective of entire space, and combines the advantage of user sequential behavior pattern and the time delay factor. Specifically, ESDF utilizes sequential behavior of user actions on the entire space with all impressions to alleviate the sample selection bias problem. By sharing the embedding parameters between CTR and CVR networks, data sparsity problem is greatly relieved. Different from conventional delayed feedback methods, ESDF does not make any special assumption about the delay distribution. We discretize the delay time by day slot and model the probability based on survival analysis with deep neural network, which is more practical and suitable for industrial situations. Extensive experiments are conducted to evaluate the effectiveness of our method. To the best of our knowledge, ESDF is the first attempt to unitedly solve the above three challenges in CVR prediction area.

### 3. Unbiased Delayed Feedback Label Correction for Conversion Rate Prediction

- 作者：Yifan Wang, Peijie Sun, Min Zhang, Qinglin Jia, Jingjie Li, Shaoping Ma
- 领域：`cs.IR`（全部：cs.IR）
- 发布：2023-07-24 · 更新：2023-07-24
- 链接：https://arxiv.org/abs/2307.12756 · PDF：https://arxiv.org/pdf/2307.12756
- 备注：accepted by KDD 2023
- DOI：10.1145/3580305.3599536
- 入库：2026-12-03T14:35:05+08:00

> Conversion rate prediction is critical to many online applications such as digital display advertising. To capture dynamic data distribution, industrial systems often require retraining models on recent data daily or weekly. However, the delay of conversion behavior usually leads to incorrect labeling, which is called delayed feedback problem. Existing work may fail to introduce the correct information about false negative samples due to data sparsity and dynamic data distribution. To directly introduce the correct feedback label information, we propose an Unbiased delayed feedback Label Correction framework (ULC), which uses an auxiliary model to correct labels for observed negative feedback samples. Firstly, we theoretically prove that the label-corrected loss is an unbiased estimate of the oracle loss using true labels. Then, as there are no ready training data for label correction, counterfactual labeling is used to construct artificial training data. Furthermore, since counterfactual labeling utilizes only partial training data, we design an embedding-based alternative training method to enhance performance. Comparative experiments on both public and private datasets and detailed analyses show that our proposed approach effectively alleviates the delayed feedback problem and consistently outperforms the previous state-of-the-art methods.
