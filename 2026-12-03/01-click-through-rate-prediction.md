# arXiv 论文记录

> 查询：click through rate prediction · 共 5 篇 · 生成 2026-12-03T14:34:32+08:00

| # | 标题 | 领域 | 发布时间 | 链接 |
|---|---|---|---|---|
| 1 | [Generative Click-through Rate Prediction with Applications to Search Advertising](https://arxiv.org/abs/2507.11246) | cs.LG | 2025-07-15 | [abs](https://arxiv.org/abs/2507.11246) · [pdf](https://arxiv.org/pdf/2507.11246) |
| 2 | [RAT: Retrieval-Augmented Transformer for Click-Through Rate Prediction](https://arxiv.org/abs/2404.02249) | cs.IR | 2024-04-02 | [abs](https://arxiv.org/abs/2404.02249) · [pdf](https://arxiv.org/pdf/2404.02249) |
| 3 | [MAP: A Model-agnostic Pretraining Framework for Click-through Rate Prediction](https://arxiv.org/abs/2308.01737) | cs.IR | 2023-08-03 | [abs](https://arxiv.org/abs/2308.01737) · [pdf](https://arxiv.org/pdf/2308.01737) |
| 4 | [Diffusion-based Multi-modal Synergy Interest Network for Click-through Rate Prediction](https://arxiv.org/abs/2508.21460) | cs.IR | 2025-08-29 | [abs](https://arxiv.org/abs/2508.21460) · [pdf](https://arxiv.org/pdf/2508.21460) |
| 5 | [Deep Multi-Representation Model for Click-Through Rate Prediction](https://arxiv.org/abs/2210.10664) | cs.IR | 2022-10-18 | [abs](https://arxiv.org/abs/2210.10664) · [pdf](https://arxiv.org/pdf/2210.10664) |

## 摘要

### 1. Generative Click-through Rate Prediction with Applications to Search Advertising

- 作者：Lingwei Kong, Lu Wang, Changping Peng, Zhangang Lin, Ching Law, Jingping Shao
- 领域：`cs.LG`（全部：cs.LG）
- 发布：2025-07-15 · 更新：2025-07-15
- 链接：https://arxiv.org/abs/2507.11246 · PDF：https://arxiv.org/pdf/2507.11246
- 备注：This work was first submitted on February 9, 2024
- 入库：2026-12-03T14:34:32+08:00

> Click-Through Rate (CTR) prediction models are integral to a myriad of industrial settings, such as personalized search advertising. Current methods typically involve feature extraction from users' historical behavior sequences combined with product information, feeding into a discriminative model that is trained on user feedback to estimate CTR. With the success of models such as GPT, the potential for generative models to enrich expressive power beyond discriminative models has become apparent. In light of this, we introduce a novel model that leverages generative models to enhance the precision of CTR predictions in discriminative models. To reconcile the disparate data aggregation needs of both model types, we design a two-stage training process: 1) Generative pre-training for next-item prediction with the given item category in user behavior sequences; 2) Fine-tuning the well-trained generative model within a discriminative CTR prediction framework. Our method's efficacy is substantiated through extensive experiments on a new dataset, and its significant utility is further corroborated by online A/B testing results. Currently, the model is deployed on one of the world's largest e-commerce platforms, and we intend to release the associated code and dataset in the future.

### 2. RAT: Retrieval-Augmented Transformer for Click-Through Rate Prediction

- 作者：Yushen Li, Jinpeng Wang, Tao Dai, Jieming Zhu, Jun Yuan, Rui Zhang, Shu-Tao Xia
- 领域：`cs.IR`（全部：cs.IR, cs.AI, cs.LG, cs.SI）
- 发布：2024-04-02 · 更新：2024-04-05
- 链接：https://arxiv.org/abs/2404.02249 · PDF：https://arxiv.org/pdf/2404.02249
- 备注：Accepted to The ACM Web Conference 2024 (WWW'24, short paper). Data and code are available
- DOI：10.1145/3589335.3651550
- 入库：2026-12-03T14:34:32+08:00

> Predicting click-through rates (CTR) is a fundamental task for Web applications, where a key issue is to devise effective models for feature interactions. Current methodologies predominantly concentrate on modeling feature interactions within an individual sample, while overlooking the potential cross-sample relationships that can serve as a reference context to enhance the prediction. To make up for such deficiency, this paper develops a Retrieval-Augmented Transformer (RAT), aiming to acquire fine-grained feature interactions within and across samples. By retrieving similar samples, we construct augmented input for each target sample. We then build Transformer layers with cascaded attention to capture both intra- and cross-sample feature interactions, facilitating comprehensive reasoning for improved CTR prediction while retaining efficiency. Extensive experiments on real-world datasets substantiate the effectiveness of RAT and suggest its advantage in long-tail scenarios. The code has been open-sourced at \url{https://github.com/YushenLi807/WWW24-RAT}.

### 3. MAP: A Model-agnostic Pretraining Framework for Click-through Rate Prediction

- 作者：Jianghao Lin, Yanru Qu, Wei Guo, Xinyi Dai, Ruiming Tang, Yong Yu, Weinan Zhang
- 领域：`cs.IR`（全部：cs.IR, cs.AI, cs.LG）
- 发布：2023-08-03 · 更新：2023-08-03
- 链接：https://arxiv.org/abs/2308.01737 · PDF：https://arxiv.org/pdf/2308.01737
- 备注：KDD 2023
- 入库：2026-12-03T14:34:32+08:00

> With the widespread application of personalized online services, click-through rate (CTR) prediction has received more and more attention and research. The most prominent features of CTR prediction are its multi-field categorical data format, and vast and daily-growing data volume. The large capacity of neural models helps digest such massive amounts of data under the supervised learning paradigm, yet they fail to utilize the substantial data to its full potential, since the 1-bit click signal is not sufficient to guide the model to learn capable representations of features and instances. The self-supervised learning paradigm provides a more promising pretrain-finetune solution to better exploit the large amount of user click logs, and learn more generalized and effective representations. However, self-supervised learning for CTR prediction is still an open question, since current works on this line are only preliminary and rudimentary. To this end, we propose a Model-agnostic pretraining (MAP) framework that applies feature corruption and recovery on multi-field categorical data, and more specifically, we derive two practical algorithms: masked feature prediction (MFP) and replaced feature detection (RFD). MFP digs into feature interactions within each instance through masking and predicting a small portion of input features, and introduces noise contrastive estimation (NCE) to handle large feature spaces. RFD further turns MFP into a binary classification mode through replacing and detecting changes in input features, making it even simpler and more effective for CTR pretraining. Our extensive experiments on two real-world large-scale datasets (i.e., Avazu, Criteo) demonstrate the advantages of these two methods on several strong backbones (e.g., DCNv2, DeepFM), and achieve new state-of-the-art performance in terms of both effectiveness and efficiency for CTR prediction.

### 4. Diffusion-based Multi-modal Synergy Interest Network for Click-through Rate Prediction

- 作者：Xiaoxi Cui, Weihai Lu, Yu Tong, Yiheng Li, Zhejun Zhao
- 领域：`cs.IR`（全部：cs.IR, cs.AI）
- 发布：2025-08-29 · 更新：2025-08-29
- 链接：https://arxiv.org/abs/2508.21460 · PDF：https://arxiv.org/pdf/2508.21460
- 备注：SIGIR 2025
- 期刊/会议：SIGIR 2025: Proceedings of the 48th International ACM SIGIR Conference on Research and Development in Information Retrieval Pages 581 - 591
- DOI：10.1145/3726302.3729949
- 入库：2026-12-03T14:34:32+08:00

> In click-through rate prediction, click-through rate prediction is used to model users' interests. However, most of the existing CTR prediction methods are mainly based on the ID modality. As a result, they are unable to comprehensively model users' multi-modal preferences. Therefore, it is necessary to introduce multi-modal CTR prediction. Although it seems appealing to directly apply the existing multi-modal fusion methods to click-through rate prediction models, these methods (1) fail to effectively disentangle commonalities and specificities across different modalities; (2) fail to consider the synergistic effects between modalities and model the complex interactions between modalities. To address the above issues, this paper proposes the Diffusion-based Multi-modal Synergy Interest Network (Diff-MSIN) framework for click-through prediction. This framework introduces three innovative modules: the Multi-modal Feature Enhancement (MFE) Module Synergistic Relationship Capture (SRC) Module, and the Feature Dynamic Adaptive Fusion (FDAF) Module. The MFE Module and SRC Module extract synergistic, common, and special information among different modalities. They effectively enhances the representation of the modalities, improving the overall quality of the fusion. To encourage distinctiveness among different features, we design a Knowledge Decoupling method. Additionally, the FDAF Module focuses on capturing user preferences and reducing fusion noise. To validate the effectiveness of the Diff-MSIN framework, we conducted extensive experiments using the Rec-Tmall and three Amazon datasets. The results demonstrate that our approach yields a significant improvement of at least 1.67% compared to the baseline, highlighting its potential for enhancing multi-modal recommendation systems. Our code is available at the following link: https://github.com/Cxx-0/Diff-MSIN.

### 5. Deep Multi-Representation Model for Click-Through Rate Prediction

- 作者：Shereen Elsayed, Lars Schmidt-Thieme
- 领域：`cs.IR`（全部：cs.IR, cs.AI, cs.LG）
- 发布：2022-10-18 · 更新：2022-10-25
- 链接：https://arxiv.org/abs/2210.10664 · PDF：https://arxiv.org/pdf/2210.10664
- 入库：2026-12-03T14:34:32+08:00

> Click-Through Rate prediction (CTR) is a crucial task in recommender systems, and it gained considerable attention in the past few years. The primary purpose of recent research emphasizes obtaining meaningful and powerful representations through mining low and high feature interactions using various components such as Deep Neural Networks (DNN), CrossNets, or transformer blocks. In this work, we propose the Deep Multi-Representation model (DeepMR) that jointly trains a mixture of two powerful feature representation learning components, namely DNNs and multi-head self-attentions. Furthermore, DeepMR integrates the novel residual with zero initialization (ReZero) connections to the DNN and the multi-head self-attention components for learning superior input representations. Experiments on three real-world datasets show that the proposed model significantly outperforms all state-of-the-art models in the task of click-through rate prediction.
