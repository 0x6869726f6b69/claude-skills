# KDD コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字がどこから来たかと、読むときの注意をまとめる。作成日は 2026-12-01。

## 出典

- **最高評価の区分**：KDD には Oral の区分が無い。論文賞は 4 つのトラックにある（公式サイトの Awards のページ、2025 年と 2026 年）。
  - Research：Best Paper・Runner-up・Honorable Mention と Best Student Paper（・Runner-up・Honorable Mention）。
  - Applied Data Science（ADS）：Best Paper・Runner-up・Honorable Mention。
  - Datasets and Benchmarks：Best Paper・Runner-up・Honorable Mention。
  - AI for Sciences（2026 年から）：Best Paper・Runner-up。
  - 2025 年 13 本、2026 年 12 本、計 25 本を `scripts/corpus.py` の `marks` の `titles` に書き写した。
- **名簿**：KDD 2025 の公式サイトの Research Track の採択論文の一覧（2 月と 8 月の 2 回の締め切り、552 本）。`scripts/corpus.py` の `roster_pages` で読む。
- **本文は arXiv の版**：公式の proceedings（ACM Digital Library）はボット判定（Cloudflare）で守られていて、スクリプトでは取れない。回避せず、著者が arXiv に置いた版を使った。
  - タイトルで arXiv の API を引き（間を 3 秒以上あける）、PDF は robots.txt の Crawl-delay に合わせ 15 秒あけて取った。
  - **KDD の採択版の書式の版だけを残した**（`fetch --check kdd`）：US レター判で、参考文献が 10 ページ目までに始まり、1 ページ目に KDD の年の表示（"KDD '25"）か arXiv のコメントの KDD の記載があり、ACM Reference Format か CCS Concepts がある版。
  - 点検した 94 本のうち 15 本を外した（KDD の表示が無い 8 本、ACM の書式でない 4 本、拡張版か別の書式 3 本）。受賞は 25 本のうち arXiv にあったのが 19 本、書式を通ったのが 13 本。
- **要旨**：名簿のページに要旨が無いので、要旨とタイトルの「受賞 vs それ以外」の比較はしていない。要旨の語数は本文の Abstract の節で数えた。
- **形式の規定**（2026-12-01 確認）：KDD 2027 の Research Track の Call for Papers。ACM の生成 AI の方針は ACM の FAQ と Policy on Authorship の要約（acm.org もボット判定で守られていて直接は取らなかった）。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 60（受賞 13 + Research の採択 47） | 受賞は書式を通った 13 本すべて（2025 年 8、2026 年 5。Research 5、ADS 4、Datasets and Benchmarks 3、AI for Sciences 1）。採択論文は、KDD 2025 の Research Track の名簿から無作為に arXiv を引き、書式を通った 66 本から seed 0 で 47 本を選んだ（見出しが抽出できなかった 1 本を別の 1 本に替えた）。ユーザーが 60 本（約 0.1 GB）を選んだ。`scripts/corpus.py stats` / `families` |
| 精読 | 40（受賞 13 + 採択 27） | 精読エージェント 5 体が 8 本ずつ読んだ。各エージェントには担当の論文をファイル名で渡し、受賞を 2–3 本ずつ混ぜた。依頼文は `references/analyst_brief.md` を元に KDD 用の観点（8 ページの使い方、規模と実運用、効率と理論、受賞とトラックによる違い）を足したもの |
| ほかの学会との比較 | 11 学会のプロファイル | それぞれの `stats.json` の値 |

- **ACM の書式の抽出**：1 ページ目の CCS Concepts・Keywords・ACM Reference Format・ライセンスと著作権の表示、各ページの柱（"KDD '25, August 3–7, 2025, Toronto, ON, Canada"）は `is_boilerplate` で除いた。節の見出しは番号つきの大文字。
- References で止めているので、付録は入らない。PDF はテキスト化と確認が済んだ後に消した。

## 限界

- **相関であって因果ではない**。トラックによって論文の性格が大きく違う（ADS は産業の実運用、Datasets and Benchmarks は資源）。
- **受賞は 13 本しかない**。統計の大半は KDD 2025 の Research Track の採択論文の標準。受賞との違いは傾向として読む。2026 年の採択論文は名簿が取れなかったので入れていない。
- **arXiv の版は採択版と少し違いうる**。arXiv に KDD の書式の版を置く論文に偏る（ADS の産業の論文は arXiv に無いものが多かった）。
- 本文は 60 本。割合には ±6–12 ポイント程度の誤差を見込む。

## 対象論文（本文を集計した 60 本。✓ は精読した 40 本）

| # | 年 | 区分 | 賞・トラック | タイトル（arXiv の版） | 精読 |
| --- | --- | --- | --- | --- | --- |
| 1 | 2025 | 受賞 | Best Paper Runner-up, ADS | [Put Teacher in Student's Shoes: Cross-Distillation for Ultra-compact Model Compression Framework](https://arxiv.org/abs/2507.04636v1) | ✓ |
| 2 | 2025 | 受賞 | Best Paper Runner-up, Datasets and Benchmarks | [A Guide to Misinformation Detection Data and Evaluation](https://arxiv.org/abs/2411.05060v5) | ✓ |
| 3 | 2025 | 受賞 | Best Paper Runner-up, Research | [Monitoring Robustness and Individual Fairness](https://arxiv.org/abs/2506.00496v1) | ✓ |
| 4 | 2025 | 受賞 | Best Paper, ADS | [Evaluating Decision Rules Across Many Weak Experiments](https://arxiv.org/abs/2502.08763v2) | ✓ |
| 5 | 2025 | 受賞 | Best Paper, Datasets and Benchmarks | [When Heterophily Meets Heterogeneity: Challenges and a New Large-Scale Graph Benchmark](https://arxiv.org/abs/2407.10916v2) | ✓ |
| 6 | 2025 | 受賞 | Best Paper, Research | [Improving Group Robustness on Spurious Correlation via Evidential Alignment](https://arxiv.org/abs/2506.11347v3) | ✓ |
| 7 | 2025 | 受賞 | Best Student Paper Runner-up, Research | [Brain Effective Connectivity Estimation via Fourier Spatiotemporal Attention](https://arxiv.org/abs/2503.11283v1) | ✓ |
| 8 | 2025 | 受賞 | Best Student Paper, Research | [Taming Recommendation Bias with Causal Intervention on Evolving Personal Popularity](https://arxiv.org/abs/2505.14310v2) | ✓ |
| 9 | 2025 | 採択 | Research | [A Diffusion-Based Method for Learning the Multi-Outcome Distribution of Medical Treatments](https://arxiv.org/abs/2506.01533v1) | ✓ |
| 10 | 2025 | 採択 | Research | [A Unified Invariant Learning Framework for Graph Classification](https://arxiv.org/abs/2501.12595v1) |  |
| 11 | 2025 | 採択 | Research | [Advancing Tool-Augmented Large Language Models via Meta-Verification and Reflection Learning](https://arxiv.org/abs/2506.04625v1) |  |
| 12 | 2025 | 採択 | Research | [Are You Using Reliable Graph Prompts? Trojan Prompt Attacks on Graph Neural Networks](https://arxiv.org/abs/2410.13974v2) | ✓ |
| 13 | 2025 | 採択 | Research | [Attribute-Enhanced Similarity Ranking for Sparse Link Prediction](https://arxiv.org/abs/2412.00261v1) | ✓ |
| 14 | 2025 | 採択 | Research | [Blurred Encoding for Trajectory Representation Learning](https://arxiv.org/abs/2511.13741v1) | ✓ |
| 15 | 2025 | 採択 | Research | [Boosting Bot Detection via Heterophily-Aware Representation Learning and Prototype-Guided Cluster Discovery](https://arxiv.org/abs/2506.00989v1) |  |
| 16 | 2025 | 採択 | Research | [Boosting Explainability through Selective Rationalization in Pre-trained Language Models](https://arxiv.org/abs/2501.03182v1) | ✓ |
| 17 | 2025 | 採択 | Research | [Can Large Language Models Improve the Adversarial Robustness of Graph Neural Networks?](https://arxiv.org/abs/2408.08685v3) |  |
| 18 | 2025 | 採択 | Research | [CellCLAT: Preserving Topology and Trimming Redundancy in Self-Supervised Cellular Contrastive Learning](https://arxiv.org/abs/2505.21587v1) | ✓ |
| 19 | 2025 | 採択 | Research | [Correlation-Aware Graph Convolutional Networks for Multi-Label Node Classification](https://arxiv.org/abs/2411.17350v3) |  |
| 20 | 2025 | 採択 | Research | [D-Tracker: Modeling Interest Diffusion in Social Activity Tensor Data Streams](https://arxiv.org/abs/2505.00242v1) | ✓ |
| 21 | 2025 | 採択 | Research | [Diffmv: A Unified Diffusion Framework for Healthcare Predictions with Random Missing Views and View Laziness](https://arxiv.org/abs/2505.11802v1) |  |
| 22 | 2025 | 採択 | Research | [EVINET: Towards Open-World Graph Learning via Evidential Reasoning Network](https://arxiv.org/abs/2506.07288v3) |  |
| 23 | 2025 | 採択 | Research | [Efficient Large-Scale Traffic Forecasting with Transformers: A Spatial Data Management Perspective](https://arxiv.org/abs/2412.09972v2) | ✓ |
| 24 | 2025 | 採択 | Research | [Enhancing Homophily-Heterophily Separation: Relation-Aware Learning in Heterogeneous Graphs](https://arxiv.org/abs/2506.20980v1) | ✓ |
| 25 | 2025 | 採択 | Research | [Enhancing Large Language Models for Mobility Analytics with Semantic Location Tokenization](https://arxiv.org/abs/2506.11109v1) |  |
| 26 | 2025 | 採択 | Research | [FABind+: Enhancing Molecular Docking through Improved Pocket Prediction and Pose Generation](https://arxiv.org/abs/2403.20261v4) | ✓ |
| 27 | 2025 | 採択 | Research | [Fair Set Cover](https://arxiv.org/abs/2405.11639v3) |  |
| 28 | 2025 | 採択 | Research | [FedAPM: Federated Learning via ADMM with Partial Model Personalization](https://arxiv.org/abs/2506.04672v1) |  |
| 29 | 2025 | 採択 | Research | [FedSC: Federated Learning with Semantic-Aware Collaboration](https://arxiv.org/abs/2506.21012v1) | ✓ |
| 30 | 2025 | 採択 | Research | [Forward Once for All: Structural Parameterized Adaptation for Efficient Cloud-coordinated On-device Recommendation](https://arxiv.org/abs/2501.02837v1) | ✓ |
| 31 | 2025 | 採択 | Research | [FreRA: A Frequency-Refined Augmentation for Contrastive Learning on Time Series Classification](https://arxiv.org/abs/2505.23181v1) |  |
| 32 | 2025 | 採択 | Research | [From Swath to Full-Disc: Advancing Precipitation Retrieval with Multimodal Knowledge Expansion](https://arxiv.org/abs/2506.07050v1) | ✓ |
| 33 | 2025 | 採択 | Research | [Generating Long Semantic IDs in Parallel for Recommendation](https://arxiv.org/abs/2506.05781v1) |  |
| 34 | 2025 | 採択 | Research | [Gradients as an Action: Towards Communication-Efficient Federated Recommender Systems via Adaptive Action Sharing](https://arxiv.org/abs/2507.08842v1) | ✓ |
| 35 | 2025 | 採択 | Research | [Improving Subgraph Matching by Combining Algorithms and Graph Neural Networks](https://arxiv.org/abs/2507.20226v2) | ✓ |
| 36 | 2025 | 採択 | Research | [KnowTrace: Bootstrapping Iterative Retrieval-Augmented Generation with Structured Knowledge Tracing](https://arxiv.org/abs/2505.20245v1) | ✓ |
| 37 | 2025 | 採択 | Research | [Knowledge-to-Jailbreak: Investigating Knowledge-driven Jailbreaking Attacks for Large Language Models](https://arxiv.org/abs/2406.11682v2) | ✓ |
| 38 | 2025 | 採択 | Research | [Learnable-Differentiable Finite Volume Solver for Accelerated Simulation of Flows](https://arxiv.org/abs/2507.01975v1) |  |
| 39 | 2025 | 採択 | Research | [Maximum Degree-Based Quasi-Clique Search via an Iterative Framework](https://arxiv.org/abs/2505.15118v2) | ✓ |
| 40 | 2025 | 採択 | Research | [MockLLM: A Multi-Agent Behavior Collaboration Framework for Online Job Seeking and Recruiting](https://arxiv.org/abs/2405.18113v2) | ✓ |
| 41 | 2025 | 採択 | Research | [Non-exchangeable Conformal Prediction for Temporal Graph Neural Networks](https://arxiv.org/abs/2507.02151v1) |  |
| 42 | 2025 | 採択 | Research | [Oldie but Goodie: Re-illuminating Label Propagation on Graphs with Partially Observed Features](https://arxiv.org/abs/2508.01209v1) | ✓ |
| 43 | 2025 | 採択 | Research | [Partition-wise Graph Filtering: A Unified Perspective Through the Lens of Graph Coarsening](https://arxiv.org/abs/2505.14033v2) |  |
| 44 | 2025 | 採択 | Research | [Physics-Guided Learning of Meteorological Dynamics for Weather Downscaling and Forecasting](https://arxiv.org/abs/2505.14555v2) |  |
| 45 | 2025 | 採択 | Research | [Revisiting Clustering of Neural Bandits: Selective Reinitialization for Mitigating Loss of Plasticity](https://arxiv.org/abs/2506.12389v3) | ✓ |
| 46 | 2025 | 採択 | Research | [Robust Fast Adaptation from Adversarially Explicit Task Distribution Generation](https://arxiv.org/abs/2407.19523v4) | ✓ |
| 47 | 2025 | 採択 | Research | [Scaling Transformers for Discriminative Recommendation via Generative Pretraining](https://arxiv.org/abs/2506.03699v2) | ✓ |
| 48 | 2025 | 採択 | Research | [Shapley Value-driven Data Pruning for Recommender Systems](https://arxiv.org/abs/2505.22057v1) |  |
| 49 | 2025 | 採択 | Research | [Simple yet Effective Graph Distillation via Clustering](https://arxiv.org/abs/2505.20807v1) |  |
| 50 | 2025 | 採択 | Research | [SurvUnc: A Meta-Model Based Uncertainty Quantification Framework for Survival Analysis](https://arxiv.org/abs/2505.14803v2) |  |
| 51 | 2025 | 採択 | Research | [Time Matters: Enhancing Sequential Recommendations with Time-Guided Graph Neural ODEs](https://arxiv.org/abs/2511.18347v1) | ✓ |
| 52 | 2025 | 採択 | Research | [TimeCapsule: Solving the Jigsaw Puzzle of Long-Term Time Series Forecasting with Compressed Predictive Representations](https://arxiv.org/abs/2504.12721v3) | ✓ |
| 53 | 2025 | 採択 | Research | [Towards Efficient Few-shot Graph Neural Architecture Search via Partitioning Gradient Contribution](https://arxiv.org/abs/2506.01231v2) | ✓ |
| 54 | 2025 | 採択 | Research | [Towards Interpretable Drug-Drug Interaction Prediction: A Graph-Based Approach with Molecular and Network-Level Explanations](https://arxiv.org/abs/2507.09173v1) |  |
| 55 | 2025 | 採択 | Research | [UniGraph: Learning a Unified Cross-Domain Foundation Model for Text-Attributed Graphs](https://arxiv.org/abs/2402.13630v3) | ✓ |
| 56 | 2026 | 受賞 | Best Paper Honorable Mention, ADS | [DeGRe: Dense-supervised Generative Reranking for Recommendation](https://arxiv.org/abs/2605.25749v2) | ✓ |
| 57 | 2026 | 受賞 | Best Paper Runner-up, ADS | [Deep-learning Causal Retrieval Optimization for Efficient e-commerce Distribution in Pinterest](https://arxiv.org/abs/2607.14161v2) | ✓ |
| 58 | 2026 | 受賞 | Best Paper Runner-up, Datasets and Benchmarks | [FireSentry: A Multi-Modal Spatio-temporal Benchmark Dataset for Fine-Grained Wildfire Spread Forecasting](https://arxiv.org/abs/2512.03369v1) | ✓ |
| 59 | 2026 | 受賞 | Best Paper, AI4Science | [Epistemic-aware Vision-Language Foundation Model for Fetal Ultrasound Interpretation](https://arxiv.org/abs/2510.12953v5) | ✓ |
| 60 | 2026 | 受賞 | Best Student Paper, Research | [SCOPE: Cost-Efficient Model Selection for Compound AI Systems under Quality Constraints](https://arxiv.org/abs/2606.00774v2) | ✓ |
