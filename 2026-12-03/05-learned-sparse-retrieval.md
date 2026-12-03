# arXiv 论文记录

> 查询：learned sparse retrieval · 共 2 篇 · 生成 2026-12-03T21:07:43+08:00

| # | 标题 | 领域 | 发布时间 | 链接 |
|---|---|---|---|---|
| 1 | [Mistral-SPLADE: LLMs for better Learned Sparse Retrieval](https://arxiv.org/abs/2408.11119) | cs.IR | 2024-08-20 | [abs](https://arxiv.org/abs/2408.11119) · [pdf](https://arxiv.org/pdf/2408.11119) |
| 2 | [To Case or Not to Case: An Empirical Study in Learned Sparse Retrieval](https://arxiv.org/abs/2601.17500) | cs.IR | 2026-01-24 | [abs](https://arxiv.org/abs/2601.17500) · [pdf](https://arxiv.org/pdf/2601.17500) |

## 摘要

### 1. Mistral-SPLADE: LLMs for better Learned Sparse Retrieval

- 作者：Meet Doshi, Vishwajeet Kumar, Rudra Murthy, Vignesh P, Jaydeep Sen
- 领域：`cs.IR`（全部：cs.IR, cs.CL）
- 发布：2024-08-20 · 更新：2024-08-22
- 链接：https://arxiv.org/abs/2408.11119 · PDF：https://arxiv.org/pdf/2408.11119
- 入库：2026-12-03T21:07:43+08:00

> Learned Sparse Retrievers (LSR) have evolved into an effective retrieval strategy that can bridge the gap between traditional keyword-based sparse retrievers and embedding-based dense retrievers. At its core, learned sparse retrievers try to learn the most important semantic keyword expansions from a query and/or document which can facilitate better retrieval with overlapping keyword expansions. LSR like SPLADE has typically been using encoder only models with MLM (masked language modeling) style objective in conjunction with known ways of retrieval performance improvement such as hard negative mining, distillation, etc. In this work, we propose to use decoder-only model for learning semantic keyword expansion. We posit, decoder only models that have seen much higher magnitudes of data are better equipped to learn keyword expansions needed for improved retrieval. We use Mistral as the backbone to develop our Learned Sparse Retriever similar to SPLADE and train it on a subset of sentence-transformer data which is often used for training text embedding models. Our experiments support the hypothesis that a sparse retrieval model based on decoder only large language model (LLM) surpasses the performance of existing LSR systems, including SPLADE and all its variants. The LLM based model (Echo-Mistral-SPLADE) now stands as a state-of-the-art learned sparse retrieval model on the BEIR text retrieval benchmark.

### 2. To Case or Not to Case: An Empirical Study in Learned Sparse Retrieval

- 作者：Emmanouil Georgios Lionis, Jia-Huei Ju, Angelos Nalmpantis, Casper Thuis, Sean MacAvaney, Andrew Yates
- 领域：`cs.IR`（全部：cs.IR, cs.CL）
- 发布：2026-01-24 · 更新：2026-01-24
- 链接：https://arxiv.org/abs/2601.17500 · PDF：https://arxiv.org/pdf/2601.17500
- 备注：This preprint has not undergone peer review (when applicable) or any post-submission improvements or corrections. The Version of Record of this contribution is published in ECIR2026 (Part I) Advances in Information Retrieval
- 入库：2026-12-03T21:07:43+08:00

> Learned Sparse Retrieval (LSR) methods construct sparse lexical representations of queries and documents that can be efficiently searched using inverted indexes. Existing LSR approaches have relied almost exclusively on uncased backbone models, whose vocabularies exclude case-sensitive distinctions, thereby reducing vocabulary mismatch. However, the most recent state-of-the-art language models are only available in cased versions. Despite this shift, the impact of backbone model casing on LSR has not been studied, potentially posing a risk to the viability of the method going forward. To fill this gap, we systematically evaluate paired cased and uncased versions of the same backbone models across multiple datasets to assess their suitability for LSR. Our findings show that LSR models with cased backbone models by default perform substantially worse than their uncased counterparts; however, this gap can be eliminated by pre-processing the text to lowercase. Moreover, our token-level analysis reveals that, under lowercasing, cased models almost entirely suppress cased vocabulary items and behave effectively as uncased models, explaining their restored performance. This result broadens the applicability of recent cased models to the LSR setting and facilitates the integration of stronger backbone architectures into sparse retrieval. The complete code and implementation for this project are available at: https://github.com/lionisakis/Uncased-vs-cased-models-in-LSR
