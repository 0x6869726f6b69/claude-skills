# PAKDD コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字がどこから来たかと、読むときの注意をまとめる。作成日は 2026-12-02。

## 出典

- **最高評価の区分**：PAKDD には意味のある Oral の区分が無い（2024 年は採択の約 75% が Oral、2025・2026 年の一覧には区分が無い）。論文賞は毎年 2–4 本（Best Paper、Best Paper Runner-up、Best Student Paper、2025 年からは Best Survey Paper）。
  - 受賞の一覧は PAKDD の常設サイト（pakdd.org/awards.html）。2024 年 4 本、2025 年 2 本、2026 年 2 本（Survey Track の賞を除く）を `scripts/corpus.py` の `marks` の `titles` に書き写した。
  - 2026 年の Best Student Paper は、そのページでは 2025 年の論文の題名が写し間違えて載っていた。著者から 2026 年の採択一覧の題名（Dodgersort）を取った。
- **名簿**：各年の公式サイトの採択論文の一覧（`roster_pages`）。Research Track（2024 年は Oral と Poster の両方）と、LLM の特別トラック（2025・2026 年）。2024 年 175 本、2025 年 158 本、2026 年 172 本。Survey Track（18 ページ）と 2026 年の Special Session on DSFA は入れていない。
- **本文は arXiv の版**：proceedings は Springer の LNAI で、PDF は有料。著者が arXiv に置いた版を使った。
  - タイトルで arXiv の API を引き（間を 3 秒以上あける）、PDF は robots.txt の Crawl-delay に合わせ 15 秒あけて取った。
  - **LNCS の書式の版だけを残した**（`fetch --check pakdd`）：参考文献が 13 ページ目までに始まり、1 ページ目に Keywords があり（LNCS）、2–4 ページ目が 2 段組でない版。
  - 点検した 61 本のうち 22 本を外した（Keywords が無い 15 本、2 段組 6 本、参考文献が遅い 1 本）。受賞は 8 本のうち arXiv にあったのが 4 本、書式を通ったのが 3 本（2024 年の Best Paper の arXiv の版は ACL 形式の 2 段組の別の原稿だった）。
- **要旨**：名簿のページに要旨が無いので、要旨の「受賞 vs それ以外」の比較はしていない。要旨の語数は本文の Abstract の節で数えた。
- **形式の規定**（2026-12-02 確認）：PAKDD 2027 の Author's Kit、Research Track の Call for Papers、Important Dates のページ。2025・2026 年の Author's Kit も比べた（生成 AI の規定が年ごとに厳しくなっている）。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 39（受賞 3 + 採択 36） | 受賞は書式を通った 3 本すべて。採択論文は、各年の名簿（Research と LLM の特別トラック）から無作為に arXiv を引き、書式を通ったものすべて（2024 年 13、2025 年 11、2026 年 12。うち LLM の特別トラック 5）。ユーザーが 40 本（約 0.07 GB）を選び、受賞が 4 本から 3 本に減ったので 39 本になった。`scripts/corpus.py stats` / `families` |
| 精読 | 39（全部） | 精読エージェント 5 体が 7–8 本ずつ読んだ。各エージェントには担当の論文をファイル名で渡し、受賞を 1 本ずつ混ぜ、年を混ぜた。依頼文は `references/analyst_brief.md` を元に PAKDD 用の観点（12 ページの使い方、200 語の要旨、LNCS の書式、英語の誤りの型、著者が自分で点検する項目）を足したもの |
| ほかの学会との比較 | 13 学会のプロファイル | それぞれの `stats.json` の値 |

- **LNCS の抽出**：偶数ページの柱（「ページ番号 + 著者名の一覧」や LNCS の既定の "Authors Suppressed Due to Excessive Length"）は、2 ページ以上の上端で同じ文字列が出るものとして除いた。ページ下の脚注（本文より小さい字で番号から始まるもの）は除き、URL を含む脚注だけを段落として残した。要旨の後の Keywords の行も除いた。最初の抽出ではこれらが節の見出しになっていたので、直してから取り直した。
- References で止めているので、付録は入らない（PAKDD の付録は 12 ページに含まれるので、もともと少ない）。PDF はテキスト化と確認が済んだ後に消した。

## 限界

- **相関であって因果ではない**。
- **受賞は 3 本しかない**。統計はほぼ採択論文の標準。受賞との違いは傾向として読む。
- **arXiv の版は採択版と少し違いうる**。arXiv に LNCS の版を置く論文に偏る（採択論文の arXiv での見つかりやすさは約 4 割）。
- 本文は 39 本。割合には ±8–15 ポイント程度の誤差を見込む。

## 対象論文（本文を集計し、すべて精読した 39 本）

| # | 年 | 区分 | 賞・トラック | タイトル（arXiv の版） |
| --- | --- | --- | --- | --- |
| 1 | 2024 | 受賞 | Best Paper Runner-up | [Adversarial-Robust Transfer Learning for Medical Imaging via Domain Assimilation](https://arxiv.org/abs/2402.16005v1) |
| 2 | 2024 | 採択 | Research | [CMed-GPT: Prompt Tuning for Entity-Aware Chinese Medical Dialogue Generation](https://arxiv.org/abs/2311.14539v1) |
| 3 | 2024 | 採択 | Research | [DALLMi: Domain Adaption for LLM-based Multi-label Classifier](https://arxiv.org/abs/2405.01883v1) |
| 4 | 2024 | 採択 | Research | [DEGNN: Dual Experts Graph Neural Network Handling Both Edge and Node Feature Noise](https://arxiv.org/abs/2404.09207v1) |
| 5 | 2024 | 採択 | Research | [Enhancing Continuous Domain Adaptation with Multi-Path Transfer Curriculum](https://arxiv.org/abs/2402.16681v2) |
| 6 | 2024 | 採択 | Research | [Graph Neural Network Approach to Semantic Type Detection in Tables](https://arxiv.org/abs/2405.00123v1) |
| 7 | 2024 | 採択 | Research | [Material Microstructure Design Using VAE-Regression with a Multimodal Prior](https://arxiv.org/abs/2402.17806v1) |
| 8 | 2024 | 採択 | Research | [NetEffect: Discovery and Exploitation of Generalized Network Effects](https://arxiv.org/abs/2301.00270v3) |
| 9 | 2024 | 採択 | Research | [Neural Additive and Basis Models with Feature Selection and Interactions](https://arxiv.org/abs/2606.19850v1) |
| 10 | 2024 | 採択 | Research | [Query-decision Regression between Shortest Path and Minimum Steiner Tree](https://arxiv.org/abs/2402.02211v1) |
| 11 | 2024 | 採択 | Research | [QWalkVec: Node Embedding by Quantum Walk](https://arxiv.org/abs/2408.08534v1) |
| 12 | 2024 | 採択 | Research | [Re-thinking Human Activity Recognition with Hierarchy-aware Label Relationship Modeling](https://arxiv.org/abs/2403.05557v1) |
| 13 | 2024 | 採択 | Research | [Unlearnable Examples For Time Series](https://arxiv.org/abs/2402.02028v1) |
| 14 | 2024 | 採択 | Research | [Unveiling Backdoor Risks Brought by Foundation Models in Heterogeneous Federated Learning](https://arxiv.org/abs/2311.18350v1) |
| 15 | 2025 | 受賞 | Best Paper | [LiSA: Leveraging Link Recommender to Attack Graph Neural Networks via Subgraph Injection](https://arxiv.org/abs/2502.09271v3) |
| 16 | 2025 | 採択 | Research | [AugWard: Augmentation-Aware Representation Learning for Accurate Graph Classification](https://arxiv.org/abs/2503.21105v1) |
| 17 | 2025 | 採択 | Research | [Causal Discovery with Inverted Self-attention for Multivariate Time Series](https://arxiv.org/abs/2607.28212v1) |
| 18 | 2025 | 採択 | Research | [Clustering-based Meta Bayesian Optimization with Theoretical Guarantee](https://arxiv.org/abs/2503.06093v1) |
| 19 | 2025 | 採択 | Research | [ComFairGNN: Community Fair Graph Neural Network](https://arxiv.org/abs/2411.04371v3) |
| 20 | 2025 | 採択 | Research | [Dynamical Label Augmentation and Calibration for Noisy Electronic Health Records](https://arxiv.org/abs/2505.07320v2) |
| 21 | 2025 | 採択 | Research | [Fairness Driven Slot Allocation Problem in Billboard Advertisement](https://arxiv.org/abs/2502.05851v1) |
| 22 | 2025 | 採択 | Research | [From Persona to Person: Enhancing the Naturalness with Multiple Discourse Relations Graph Learning in Personalized Dialogue Generation](https://arxiv.org/abs/2506.11557v1) |
| 23 | 2025 | 採択 | Research | [LITA: An Efficient LLM-assisted Iterative Topic Augmentation Framework](https://arxiv.org/abs/2412.12459v2) |
| 24 | 2025 | 採択 | Research | [Modeling Data Diversity for Joint Instance and Verbalizer Selection in Cold-Start Scenarios](https://arxiv.org/abs/2507.00330v1) |
| 25 | 2025 | 採択 | Research | [Representing Higher-Order Networks with Spectral Moments](https://arxiv.org/abs/2505.23691v1) |
| 26 | 2025 | 採択 | Research | [TrojanTime: Backdoor Attacks on Time Series Classification](https://arxiv.org/abs/2502.00646v1) |
| 27 | 2026 | 受賞 | Best Student Paper（LLM の特別トラック） | [Dodgersort: Uncertainty-Aware VLM-Guided Human-in-the-Loop Pairwise Ranking](https://arxiv.org/abs/2603.20839v1) |
| 28 | 2026 | 採択 | Research | [A Novel Hierarchical Multi-Agent System for Payments Using LLMs](https://arxiv.org/abs/2602.24068v1) |
| 29 | 2026 | 採択 | Research | [Class-Conditioned Gaussian Mixture Modeling for Imbalanced Time Series Quantification](https://arxiv.org/abs/2608.21473v1) |
| 30 | 2026 | 採択 | LLM | [DIALEVAL: Automated Type-Theoretic Evaluation of LLM Instruction Following](https://arxiv.org/abs/2603.03321v1) |
| 31 | 2026 | 採択 | Research | [Differentiable Zero-One Loss via Hypersimplex Projections](https://arxiv.org/abs/2602.23336v1) |
| 32 | 2026 | 採択 | Research | [Distillation-based Scenario-Adaptive Mixture-of-Experts for the Matching Stage of Multi-scenario Recommendation](https://arxiv.org/abs/2601.02368v1) |
| 33 | 2026 | 採択 | LLM | [Evaluating Social Bias in RAG Systems: When External Context Helps and Reasoning Hurts](https://arxiv.org/abs/2602.09442v1) |
| 34 | 2026 | 採択 | LLM | [MACA: A Framework for Distilling Trustworthy LLMs into Efficient Retrievers](https://arxiv.org/abs/2601.00926v1) |
| 35 | 2026 | 採択 | Research | [NANSDE-Net: A NEURAL SDE FRAMEWORK FOR GENERATING TIME SERIES WITH MEMORY](https://arxiv.org/abs/2602.08182v1) |
| 36 | 2026 | 採択 | Research | [Neuro-Symbolic Learning for Predictive Process Monitoring via Two-Stage Logic Tensor Networks with Rule Pruning](https://arxiv.org/abs/2603.26944v1) |
| 37 | 2026 | 採択 | LLM | [Selective Forgetting for Large Reasoning Models](https://arxiv.org/abs/2604.03571v1) |
| 38 | 2026 | 採択 | Research | [ShipTraj-R1: Reinforcing Ship Trajectory Prediction in Large Language Models via Group Relative Policy Optimization](https://arxiv.org/abs/2603.02939v1) |
| 39 | 2026 | 採択 | LLM | [Uncertainty-aware Language Guidance for Concept Bottleneck Models](https://arxiv.org/abs/2602.23495v1) |
