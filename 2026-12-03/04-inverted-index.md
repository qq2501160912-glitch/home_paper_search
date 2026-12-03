# arXiv 论文记录

> 查询：inverted index · 共 6 篇 · 生成 2026-12-03T21:07:07+08:00

| # | 标题 | 领域 | 发布时间 | 链接 |
|---|---|---|---|---|
| 1 | [Searching Dense Representations with Inverted Indexes](https://arxiv.org/abs/2312.01556) | cs.IR | 2023-12-04 | [abs](https://arxiv.org/abs/2312.01556) · [pdf](https://arxiv.org/pdf/2312.01556) |
| 2 | [Efficient Inverted Indexes for Approximate Retrieval over Learned Sparse Representations](https://arxiv.org/abs/2404.18812) | cs.IR | 2024-04-29 | [abs](https://arxiv.org/abs/2404.18812) · [pdf](https://arxiv.org/pdf/2404.18812) |
| 3 | [RISE: A Rust Library for Inverted Index Search Engines](https://arxiv.org/abs/2606.07187) | cs.IR | 2026-06-05 | [abs](https://arxiv.org/abs/2606.07187) · [pdf](https://arxiv.org/pdf/2606.07187) |
| 4 | [GPUSparse: Fast and Exact Learned Sparse Retrieval on a GPU-Resident Inverted Index](https://arxiv.org/abs/2606.26441) | cs.IR | 2026-06-24 | [abs](https://arxiv.org/abs/2606.26441) · [pdf](https://arxiv.org/pdf/2606.26441) |
| 5 | [Hybrid Inverted Index Is a Robust Accelerator for Dense Retrieval](https://arxiv.org/abs/2210.05521) | cs.IR | 2022-10-11 | [abs](https://arxiv.org/abs/2210.05521) · [pdf](https://arxiv.org/pdf/2210.05521) |
| 6 | [Speeding Up Question Answering Task of Language Models via Inverted Index](https://arxiv.org/abs/2210.13578) | cs.CL | 2022-10-24 | [abs](https://arxiv.org/abs/2210.13578) · [pdf](https://arxiv.org/pdf/2210.13578) |

## 摘要

### 1. Searching Dense Representations with Inverted Indexes

- 作者：Jimmy Lin, Tommaso Teofili
- 领域：`cs.IR`（全部：cs.IR）
- 发布：2023-12-04 · 更新：2023-12-04
- 链接：https://arxiv.org/abs/2312.01556 · PDF：https://arxiv.org/pdf/2312.01556
- 入库：2026-12-03T21:07:07+08:00

> Nearly all implementations of top-$k$ retrieval with dense vector representations today take advantage of hierarchical navigable small-world network (HNSW) indexes. However, the generation of vector representations and efficiently searching large collections of vectors are distinct challenges that can be decoupled. In this work, we explore the contrarian approach of performing top-$k$ retrieval on dense vector representations using inverted indexes. We present experiments on the MS MARCO passage ranking dataset, evaluating three dimensions of interest: output quality, speed, and index size. Results show that searching dense representations using inverted indexes is possible. Our approach exhibits reasonable effectiveness with compact indexes, but is impractically slow. Thus, while workable, our solution does not provide a compelling tradeoff and is perhaps best characterized today as a "technical curiosity".

### 2. Efficient Inverted Indexes for Approximate Retrieval over Learned Sparse Representations

- 作者：Sebastian Bruch, Franco Maria Nardini, Cosimo Rulli, Rossano Venturini
- 领域：`cs.IR`（全部：cs.IR）
- 发布：2024-04-29 · 更新：2024-04-29
- 链接：https://arxiv.org/abs/2404.18812 · PDF：https://arxiv.org/pdf/2404.18812
- DOI：10.1145/3626772.3657769
- 入库：2026-12-03T21:07:07+08:00

> Learned sparse representations form an attractive class of contextual embeddings for text retrieval. That is so because they are effective models of relevance and are interpretable by design. Despite their apparent compatibility with inverted indexes, however, retrieval over sparse embeddings remains challenging. That is due to the distributional differences between learned embeddings and term frequency-based lexical models of relevance such as BM25. Recognizing this challenge, a great deal of research has gone into, among other things, designing retrieval algorithms tailored to the properties of learned sparse representations, including approximate retrieval systems. In fact, this task featured prominently in the latest BigANN Challenge at NeurIPS 2023, where approximate algorithms were evaluated on a large benchmark dataset by throughput and recall. In this work, we propose a novel organization of the inverted index that enables fast yet effective approximate retrieval over learned sparse embeddings. Our approach organizes inverted lists into geometrically-cohesive blocks, each equipped with a summary vector. During query processing, we quickly determine if a block must be evaluated using the summaries. As we show experimentally, single-threaded query processing using our method, Seismic, reaches sub-millisecond per-query latency on various sparse embeddings of the MS MARCO dataset while maintaining high recall. Our results indicate that Seismic is one to two orders of magnitude faster than state-of-the-art inverted index-based solutions and further outperforms the winning (graph-based) submissions to the BigANN Challenge by a significant margin.

### 3. RISE: A Rust Library for Inverted Index Search Engines

- 作者：Angelo Savino, Rossano Venturini
- 领域：`cs.IR`（全部：cs.IR）
- 发布：2026-06-05 · 更新：2026-06-05
- 链接：https://arxiv.org/abs/2606.07187 · PDF：https://arxiv.org/pdf/2606.07187
- 入库：2026-12-03T21:07:07+08:00

> Inverted indexes are a crucial data structure for efficient information retrieval in large text corpora. They enable fast full-text search by mapping each term to the documents in which it appears, on top of which efficient algorithms quickly retrieve the documents relevant to a user query. We present RISE, a novel inverted index library implemented in Rust, designed to deliver high performance and efficiency for information retrieval tasks. RISE leverages Rust's safety and performance to provide a robust solution for building and querying inverted indexes, while offering accessible extensibility through its expressive trait system. While developing RISE, we revisited the inverted-index literature, thereby reproducing numerous prior works using this new test bench. We evaluated RISE against existing libraries, demonstrating competitive query performance across various datasets and workloads, with speedups of up to 2x over the current state of the art. Our results indicate that RISE is a promising tool for researchers and practitioners in the field of information retrieval.

### 4. GPUSparse: Fast and Exact Learned Sparse Retrieval on a GPU-Resident Inverted Index

- 作者：Ashutosh Sharma
- 领域：`cs.IR`（全部：cs.IR, cs.DC）
- 发布：2026-06-24 · 更新：2026-10-30
- 链接：https://arxiv.org/abs/2606.26441 · PDF：https://arxiv.org/pdf/2606.26441
- 入库：2026-12-03T21:07:07+08:00

> Learned sparse models such as SPLADE match the quality of dense bi-encoders and keep the exact-match behavior of lexical retrieval. They are served on CPUs, using inverted-index traversal algorithms such as WAND. These algorithms are fast because they prune: they skip documents that cannot enter the top-k. Pruning makes the result approximate, and its control flow is sequential and datadependent, which suits a CPU and not a GPU. We argue that a GPU should not run a faster traversal. It should remove traversal altogether. A GPU has enough memory bandwidth to score every posting, so exactness need not be traded for speed. We present GPUSparse, which keeps the inverted index in GPU memory and scores queries with one fused scatter-add kernel. Nothing is pruned. GPUSparse searches all 8.8M MS MARCO passages in 1.27 ms per query, at 787 queries per second on one H100. Its results are exact: Recall@10, @100 and @1000 against an exhaustive FP32 reference are all 1.000, and quality at full scale matches Pyserini's exact SPLADE retrieval to three decimals. Exactness costs hardware rather than latency. Under core pinning, one H100 is worth about seven CPU cores. GPUSparse is 5.6x faster than one core and 2.8x slower than a 32-core socket. A CPU socket is therefore cheaper for approximate serving. The GPU is the better choice when exactness is required, where GPUSparse is 3.0x faster than exact CPU block-max pruning. We also decompose GPU latency. Traversal takes 55 to 80% of it and selection 18 to 38%, and the split moves with scale, which reconciles three conflicting published reports.

### 5. Hybrid Inverted Index Is a Robust Accelerator for Dense Retrieval

- 作者：Peitian Zhang, Zheng Liu, Shitao Xiao, Zhicheng Dou, Jing Yao
- 领域：`cs.IR`（全部：cs.IR, cs.AI）
- 发布：2022-10-11 · 更新：2023-10-17
- 链接：https://arxiv.org/abs/2210.05521 · PDF：https://arxiv.org/pdf/2210.05521
- 入库：2026-12-03T21:07:07+08:00

> Inverted file structure is a common technique for accelerating dense retrieval. It clusters documents based on their embeddings; during searching, it probes nearby clusters w.r.t. an input query and only evaluates documents within them by subsequent codecs, thus avoiding the expensive cost of exhaustive traversal. However, the clustering is always lossy, which results in the miss of relevant documents in the probed clusters and hence degrades retrieval quality. In contrast, lexical matching, such as overlaps of salient terms, tends to be strong feature for identifying relevant documents. In this work, we present the Hybrid Inverted Index (HI$^2$), where the embedding clusters and salient terms work collaboratively to accelerate dense retrieval. To make best of both effectiveness and efficiency, we devise a cluster selector and a term selector, to construct compact inverted lists and efficiently searching through them. Moreover, we leverage simple unsupervised algorithms as well as end-to-end knowledge distillation to learn these two modules, with the latter further boosting the effectiveness. Based on comprehensive experiments on popular retrieval benchmarks, we verify that clusters and terms indeed complement each other, enabling HI$^2$ to achieve lossless retrieval quality with competitive efficiency across various index settings. Our code and checkpoint are publicly available at https://github.com/namespace-Pt/Adon/tree/HI2.

### 6. Speeding Up Question Answering Task of Language Models via Inverted Index

- 作者：Xiang Ji, Yesim Sungu-Eryilmaz, Elaheh Momeni, Reza Rawassizadeh
- 领域：`cs.CL`（全部：cs.CL, cs.IR, cs.LG）
- 发布：2022-10-24 · 更新：2022-10-24
- 链接：https://arxiv.org/abs/2210.13578 · PDF：https://arxiv.org/pdf/2210.13578
- 入库：2026-12-03T21:07:07+08:00

> Natural language processing applications, such as conversational agents and their question-answering capabilities, are widely used in the real world. Despite the wide popularity of large language models (LLMs), few real-world conversational agents take advantage of LLMs. Extensive resources consumed by LLMs disable developers from integrating them into end-user applications. In this study, we leverage an inverted indexing mechanism combined with LLMs to improve the efficiency of question-answering models for closed-domain questions. Our experiments show that using the index improves the average response time by 97.44%. In addition, due to the reduced search scope, the average BLEU score improved by 0.23 while using the inverted index.
