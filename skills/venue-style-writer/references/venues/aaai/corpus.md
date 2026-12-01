# AAAI コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字がどこから来たかと、読むときの注意をまとめる。作成日は 2026-12-01。

## 出典

- **最高評価の区分**：
  - **受賞**：Outstanding Paper（2024 年 3 本、2025 年 3 本、2026 年 5 本）と特別トラックの賞（AI for Social Impact、AI Alignment）。AAAI の受賞のページ（aaai.org の "AAAI Conference Paper Awards and Recognition"）から書き写し、`scripts/corpus.py` の `marks` の `titles` で付けた。
  - **Oral**：AAAI-25 と AAAI-26 の Main Technical Track の公式の発表スケジュール（PDF）に載っている論文。2025 年 600 本、2026 年 1,058 本で、採択論文の 2–3 割にあたる（2026 年の採択は 4,167 本）。
- **本文は arXiv の版**：公式の proceedings（ojs.aaai.org）はボット判定のページ（Anubis）で守られていて、スクリプトでは取れない。回避せず、著者が arXiv に置いた版を使った。
  - タイトルで arXiv の API を引いた（間を 3 秒以上あける）。PDF は robots.txt の Crawl-delay に合わせ 15 秒あけて取った。
  - **AAAI の採択版の書式の版だけを残した**：US レター判で、参考文献が 10 ページ目までに始まり（採択版は本文を 2 ページまで買い足せる）、1 ページ目に AAAI の著作権表示か AAAI の記載（arXiv のコメントを含む）があるもの。
  - 点検した 103 本のうち 31 本を外した（著作権表示も AAAI の記載も無い 15 本、拡張版 11 本、判が違う 5 本）。受賞は 16 本のうち arXiv にあったのが 13 本、書式を通ったのが 8 本。
- **要旨**：公式の要旨のデータは取れない（proceedings に入れない）ので、要旨とタイトルの「最高評価 vs それ以外」の比較はしていない。要旨の語数は本文の Abstract の節で数えた。
- **形式の規定**（2026-12-01 確認）：
  - AAAI-27 の Main Technical Track の Call for Papers、投稿の手引き（Submission Instructions、Supplementary Material、Review Process、Paper Publication）、著者向けの方針（生成 AI、倫理違反）。
  - AAAI-27 の Author Kit（`AuthorKit27.zip`：`AnonymousSubmission2027.tex`、`aaai2027.sty`、`ReproducibilityChecklist.tex`）。ユーザーの許可を得て 1 回だけ取得し、説明とテンプレートを読んだ。
  - 比較のため AAAI-25 の Call for Papers（LLM の方針が違う）。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 60（受賞 8 + Oral 52） | 受賞は書式を通った 8 本すべて（2024 年 1、2025 年 3、2026 年 4。うち 3 本が特別トラック）。Oral は各年 26 本で、セッションの名前から決めた分野（CV / ML / NLP / KR / 計画・探索・制約 / マルチエージェント・ゲーム理論 / データマイニング / その他）の比率を、その年の Oral の名簿の比率に合わせた（arXiv で見つかり書式を通った 72 本から、seed 0 で 60 本に絞った）。2026 年の CV は書式を通る版が少なかったので、CV だけ追加で探した。ユーザーが 60 本（約 0.1 GB）を選んだ。`scripts/corpus.py stats` / `families` |
| 精読 | 40（受賞 8 + Oral 32） | 精読エージェント 5 体が 8 本ずつ読んだ。各エージェントには担当の論文をファイル名で渡し、受賞を 1–2 本と、分野の違う Oral を混ぜた。依頼文は `references/analyst_brief.md` を元に AAAI 用の観点（7 ページの使い方、AI 全体の読者、再現性の書き方、受賞と Oral の違い、年による違い）を足したもの |
| ほかの学会との比較 | 9 学会の最高評価論文と IJCAI の 60 本 | それぞれのプロファイルの `stats.json` の値 |

- **見出しに番号が無い**：aaai.sty の既定では節に番号が付かない（60 本中 24 本が番号を付けていた）。`pdf_to_struct` に、全部が太字で本文より大きい字の行を見出しとみなす方法（`font_heads`）を足した。太字の判定はフォント名（Times 系の太字の "Medi"）でも行う。
- 1 ページ目の著作権表示と、arXiv の版の左余白の識別子は集計から除いた。
- References で止めているので、付録（arXiv の版に付いていることがある）は入らない。PDF はテキスト化と確認が済んだ後に消した。

## 限界

- **相関であって因果ではない**。分野の比率は Oral の名簿に合わせたが、arXiv に AAAI の書式の版を置く論文に偏る（CV の論文は、別の書式の版や拡張版を置くことが多かった）。
- **arXiv の版は採択版と少し違いうる**：本文を買い足した版や、採択後に手を入れた版が混じる。リンク（コード・データ）は採択版でだけ許されるので、リンクの頻度は投稿版の標準ではない。
- **受賞は 8 本しかない**（うち 3 本は特別トラック）。受賞と Oral の違いは傾向として読む。統計の大半は Oral の標準。
- 本文は 60 本。割合には ±6–12 ポイント程度の誤差を見込む。
- 理論の論文と実験中心の論文が混ざっているので、語数・図表の数などは分布が広い。

## 対象論文（本文を集計した 60 本。✓ は精読した 40 本）

| # | 年 | 区分 | セッション・賞 | タイトル（arXiv の版） | 精読 |
| --- | --- | --- | --- | --- | --- |
| 1 | 2024 | 受賞 | Outstanding Paper | [Reliable Conflictive Multi-View Learning](https://arxiv.org/abs/2402.16897v2) | ✓ |
| 2 | 2025 | 受賞 | Outstanding Paper | [Efficient Rectification of Neuro-Symbolic Reasoning Inconsistencies by Abductive Reflection](https://arxiv.org/abs/2412.08457v2) | ✓ |
| 3 | 2025 | 受賞 | Outstanding Paper | [Revelations: A Decidable Class of POMDPs with Omega-Regular Objectives](https://arxiv.org/abs/2412.12063v1) | ✓ |
| 4 | 2025 | 受賞 | Outstanding Paper, AI for Social Impact | [DivShift: Exploring Domain-Specific Distribution Shifts in Large-Scale, Volunteer-Collected Biodiversity Datasets](https://arxiv.org/abs/2410.19816v5) | ✓ |
| 5 | 2025 | Oral | Computer Vision | [CoDTS: Enhancing Sparsely Supervised Collaborative Perception with a Dual Teacher-Student Framework](https://arxiv.org/abs/2412.08344v4) |  |
| 6 | 2025 | Oral | Computer Vision - 3d Vision | [Topology-Aware 3D Gaussian Splatting: Leveraging Persistent Homology for Optimized Structural Integrity](https://arxiv.org/abs/2412.16619v4) |  |
| 7 | 2025 | Oral | Computer Vision - Language and Vision | [VidEvent: A Large Dataset for Understanding Dynamic Evolution of Events in Videos](https://arxiv.org/abs/2506.02448v1) |  |
| 8 | 2025 | Oral | Data Mining | [CognTKE: A Cognitive Temporal Knowledge Extrapolation Framework](https://arxiv.org/abs/2412.16557v1) | ✓ |
| 9 | 2025 | Oral | Data Mining - Recommendation and Graphs | [Addressing Cold-start Problem in Click-Through Rate Prediction via Supervised Diffusion Modeling](https://arxiv.org/abs/2504.06270v1) |  |
| 10 | 2025 | Oral | Data Mining - Spatiotemporal Data | [ST-FiT: Inductive Spatial-Temporal Forecasting with Limited Training Data](https://arxiv.org/abs/2412.10912v2) | ✓ |
| 11 | 2025 | Oral | Game Theory | [Equilibria of the Colonel Blotto Games with Costs](https://arxiv.org/abs/2412.08798v2) | ✓ |
| 12 | 2025 | Oral | Humans and AI | [Debiased Multimodal Understanding for Human Language Sequences](https://arxiv.org/abs/2403.05025v3) | ✓ |
| 13 | 2025 | Oral | Knowledge Representation and Reasoning | [Replacing Paths with Connection-Biased Attention for Knowledge Graph Completion](https://arxiv.org/abs/2410.00876v4) | ✓ |
| 14 | 2025 | Oral | Logic Programming | [Solving Epistemic Logic Programs using Generate-and-Test with Propagation](https://arxiv.org/abs/2410.22130v2) | ✓ |
| 15 | 2025 | Oral | Machine Learning | [A-VL: Adaptive Attention for Large Vision-Language Models](https://arxiv.org/abs/2409.14846v2) | ✓ |
| 16 | 2025 | Oral | Machine Learning | [Relational Neurosymbolic Markov Models](https://arxiv.org/abs/2412.13023v1) | ✓ |
| 17 | 2025 | Oral | Machine Learning - Clustering and Graphs | [Learning Regularization for Graph Inverse Problems](https://arxiv.org/abs/2408.10436v2) |  |
| 18 | 2025 | Oral | Machine Learning - Clustering and Graphs | [Unveiling the Threat of Fraud Gangs to Graph Neural Networks: Multi-Target Graph Injection Attacks Against GNN-Based Fraud Detectors](https://arxiv.org/abs/2412.18370v3) |  |
| 19 | 2025 | Oral | Multiagent Systems | [CoDe: Communication Delay-Tolerant Multi-Agent Collaboration via Dual Alignment of Intent and Timeliness](https://arxiv.org/abs/2501.05207v1) | ✓ |
| 20 | 2025 | Oral | Multiagent Systems | [Contract-based Design and Verification of Multi-Agent Systems with Quantitative Temporal Requirements](https://arxiv.org/abs/2412.13114v1) | ✓ |
| 21 | 2025 | Oral | Natural Language Processing | [EXCGEC: A Benchmark for Edit-Wise Explainable Chinese Grammatical Error Correction](https://arxiv.org/abs/2407.00924v2) |  |
| 22 | 2025 | Oral | Natural Language Processing | [Imitate Before Detect: Aligning Machine Stylistic Preference for Machine-Revised Text Detection](https://arxiv.org/abs/2412.10432v2) | ✓ |
| 23 | 2025 | Oral | Natural Language Processing | [Multilingual Mathematical Reasoning: Advancing Open-Source LLMs in Hindi and English](https://arxiv.org/abs/2412.18415v1) | ✓ |
| 24 | 2025 | Oral | Planning, Routing, and Scheduling | [ACPBench: Reasoning about Action, Change, and Planning](https://arxiv.org/abs/2410.05669v3) | ✓ |
| 25 | 2025 | Oral | Robotics | [FloNa: Floor Plan Guided Embodied Visual Navigation](https://arxiv.org/abs/2412.18335v2) |  |
| 26 | 2025 | Oral | Robotics | [FlowPolicy: Enabling Fast and Robust 3D Flow-based Policy via Consistency Flow Matching for Robot Manipulation](https://arxiv.org/abs/2412.04987v2) | ✓ |
| 27 | 2025 | Oral | Robotics | [Learning 2D Invariant Affordance Knowledge for 3D Affordance Grounding](https://arxiv.org/abs/2408.13024v3) |  |
| 28 | 2025 | Oral | Robotics | [MRBTP: Efficient Multi-Robot Behavior Tree Planning and Collaboration](https://arxiv.org/abs/2502.18072v1) | ✓ |
| 29 | 2025 | Oral | Robotics | [VLScene: Vision-Language Guidance Distillation for Camera-Based 3D Semantic Scene Completion](https://arxiv.org/abs/2503.06219v1) |  |
| 30 | 2025 | Oral | Search and Optimization | [Relaxed Rotational Equivariance via $G$-Biases in Vision](https://arxiv.org/abs/2408.12454v3) | ✓ |
| 31 | 2026 | 受賞 | Best Paper, AI for Social Impact | [Generalizable Slum Detection from Satellite Imagery with Mixture-of-Experts](https://arxiv.org/abs/2511.10300v1) | ✓ |
| 32 | 2026 | 受賞 | Best Paper, AI for Social Impact | [PlantTraitNet: An Uncertainty-Aware Multimodal Framework for Global-Scale Plant Trait Inference from Citizen Science Data](https://arxiv.org/abs/2511.06943v3) | ✓ |
| 33 | 2026 | 受賞 | Outstanding Paper | [Causal Structure Learning for Dynamical Systems with Theoretical Score Analysis](https://arxiv.org/abs/2512.14361v1) | ✓ |
| 34 | 2026 | 受賞 | Outstanding Paper | [LLM2CLIP: Powerful Language Model Unlocks Richer Cross-Modality Representation](https://arxiv.org/abs/2411.04997v6) | ✓ |
| 35 | 2026 | Oral | CV: 3D Computer Vision 1 (CV) | [Pb4U-GNet: Resolution-Adaptive Garment Simulation via Propagation-before-Update Graph Network](https://arxiv.org/abs/2601.15110v1) | ✓ |
| 36 | 2026 | Oral | CV: Low | [RealRep: Generalized SDR-to-HDR Conversion via Attribute-Disentangled Representation Learning](https://arxiv.org/abs/2505.07322v4) |  |
| 37 | 2026 | Oral | Cognitive Modeling & Systems 3 (CMS) Tourmaline 207-209 | [Personality-guided Public-Private Domain Disentangled Hypergraph-Former Network for Multimodal Depression Detection](https://arxiv.org/abs/2511.12460v1) | ✓ |
| 38 | 2026 | Oral | Computer Vision 18 (CV) | [Transferable Hypergraph Attack via Injecting Nodes into Pivotal Hyperedges](https://arxiv.org/abs/2511.10698v1) | ✓ |
| 39 | 2026 | Oral | Computer Vision 25 (CV) | [AerialMind: Towards Referring Multi-Object Tracking in UAV Scenarios](https://arxiv.org/abs/2511.21053v2) | ✓ |
| 40 | 2026 | Oral | Computer Vision 5 (CV) | [Learning Cell-Aware Hierarchical Multi-Modal Representations for Robust Molecular Modeling](https://arxiv.org/abs/2511.21120v1) | ✓ |
| 41 | 2026 | Oral | Computer Vision 7 (CV) | [SpatioTemporal Difference Network for Video Depth Super-Resolution](https://arxiv.org/abs/2508.01259v2) | ✓ |
| 42 | 2026 | Oral | Computer Vision 9 (CV) | [vMFCoOp: Towards Equilibrium on a Unified Hyperspherical Manifold for Prompting Biomedical VLMs](https://arxiv.org/abs/2511.09540v3) |  |
| 43 | 2026 | Oral | DMKM: Mining of Spatial, Temporal or Spatio- Temporal Data 1 | [AStar: Boosting Multimodal Reasoning with Automated Structured Thinking](https://arxiv.org/abs/2502.02339v5) | ✓ |
| 44 | 2026 | Oral | Data Mining and Knowledge Management 3 (DMKM) | [From Points to Coalitions: Hierarchical Contrastive Shapley Values for Prioritizing Data Samples](https://arxiv.org/abs/2512.19363v1) | ✓ |
| 45 | 2026 | Oral | Knowledge Representation & Reasoning 5 (KRR) | [GraphOracle: Efficient Fully-Inductive Knowledge Graph Reasoning via Relation-Dependency Graphs](https://arxiv.org/abs/2505.11125v2) | ✓ |
| 46 | 2026 | Oral | ML: Clustering 1 (ML) | [Towards Federated Clustering: A Client-wise Private Graph Aggregation Framework](https://arxiv.org/abs/2511.10915v1) |  |
| 47 | 2026 | Oral | ML: Graph-based Machine Learning 1 (ML) | [Breaking the Dyadic Barrier: Rethinking Fairness in Link Prediction Beyond Demographic Parity](https://arxiv.org/abs/2511.06568v2) |  |
| 48 | 2026 | Oral | ML: Reinforcement Learning 5 (ML) | [Context-Sensitive Abstractions for Reinforcement Learning with Parameterized Actions](https://arxiv.org/abs/2512.20831v2) |  |
| 49 | 2026 | Oral | Machine Learning 11 (ML) | [NADIR: Differential Attention Flow for Non-Autoregressive Transliteration in Indic Languages](https://arxiv.org/abs/2601.12389v1) | ✓ |
| 50 | 2026 | Oral | Machine Learning 2 (ML) | [Multi-Modal Style Transfer-based Prompt Tuning for Efficient Federated Domain Generalization](https://arxiv.org/abs/2601.05955v1) | ✓ |
| 51 | 2026 | Oral | Machine Learning 21 (ML) | [GloTok: Global Perspective Tokenizer for Image Reconstruction and Generation](https://arxiv.org/abs/2511.14184v3) |  |
| 52 | 2026 | Oral | Machine Learning 4 (ML) | [T3former: Temporal Graph Classification with Topological Machine Learning](https://arxiv.org/abs/2510.13789v1) |  |
| 53 | 2026 | Oral | Machine Learning 6 (ML) | [Detecting the Future: All-at-Once Event Sequence Forecasting with Horizon Matching](https://arxiv.org/abs/2408.13131v3) | ✓ |
| 54 | 2026 | Oral | NLP: Language Grounding & Multi-modal NLP 1 (NLP) | [PASS: Probabilistic Agentic Supernet Sampling for Interpretable and Adaptive Chest X-Ray Reasoning](https://arxiv.org/abs/2508.10501v4) | ✓ |
| 55 | 2026 | Oral | NLP: Safety and Robustness 1 (NLP) | [TruthfulRAG: Resolving Factual-level Conflicts in Retrieval-Augmented Generation with Knowledge Graphs](https://arxiv.org/abs/2511.10375v1) |  |
| 56 | 2026 | Oral | Natural Language Processing 10 (NLP) | [Importance-Aware Data Selection for Efficient LLM Instruction Tuning](https://arxiv.org/abs/2511.07074v1) |  |
| 57 | 2026 | Oral | Natural Language Processing 10 (NLP) | [KVmix: Gradient-Based Layer Importance-Aware Mixed-Precision Quantization for KV Cache](https://arxiv.org/abs/2506.08018v3) | ✓ |
| 58 | 2026 | Oral | Philosophy and Ethics of Artificial Intelligence 2 (PEAI) | [Cross-Modal Unlearning via Influential Neuron Path Editing in Multimodal Large Language Models](https://arxiv.org/abs/2511.06793v1) |  |
| 59 | 2026 | Oral | Planning, Routing and Scheduling 3 (PRS) | [Dynamic Gaussian Scene Reconstruction from Unsynchronized Videos](https://arxiv.org/abs/2511.11175v1) | ✓ |
| 60 | 2026 | Oral | ROB: Manipulation 1 (ROB) | [DexGraspVLA: A Vision-Language-Action Framework Towards General Dexterous Grasping](https://arxiv.org/abs/2502.20900v5) | ✓ |
