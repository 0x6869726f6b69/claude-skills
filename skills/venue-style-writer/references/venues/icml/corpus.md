# ICML コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字の出どころと、読むときの注意。作成日 2026-11-30。

## 出典

- 採択区分と要旨：ICML 公式バーチャルサイトの `icml-2025-orals-posters.json` と `icml-2026-orals-posters.json`（`decision` 欄と Oral の発表枠）。2026 年の要旨は `icml-2026-abstracts.json`。
  - ICML 2025：Oral 120 本、Spotlight poster 224 本、Poster 約 3,000 本（採択 3,339 本）
  - ICML 2026：Spotlight 589 本（うち Oral の発表枠に選ばれた 168 本を Oral とした）、Regular 約 6,000 本（採択 6,644 本）
- 本文：PMLR の Proceedings（ICML 2025 は v267、2026 は v306）の PDF。タイトルで照合し、2025 年は 342/344 本、2026 年は 529/590 本が見つかった（見つからない 61 本の多くは Position 論文）。
- 形式の規定：ICML 2026 Call for Papers、Author Instructions、Reviewer Instructions、スタイルファイル（`icml2026.zip` の `example_paper.tex`）。ICML 2025 の Call for Papers でも、ページ数・Impact Statement・生成 AI の方針は同じことを確かめた。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 80（各年 Oral 20 + Spotlight 20） | 各区分から無作為抽出（seed 0、年ごとに別の乱数）。`scripts/corpus.py stats` / `families` |
| 精読 | 40（各年 Oral 10 + Spotlight 10） | Oral は発表セッション（分野）が重ならないように選んだ。精読エージェント 5 体が 8 本ずつ（`references/analyst_brief.md` に ICML 用の観点を追加：定理の示し方、関連研究の位置と引用の形、Impact Statement、Position 論文、実験の統計） |
| 要旨の比較 | 9,982 | 最高評価（Oral + Spotlight 933 本）とそれ以外（9,049 本）。Position 論文（最高評価 62 本、それ以外 228 本）を除いた比較（871 本 vs 8,825 本）も取り、`style.md` 1 と `stats.json`（`check` が使う）はこちらの値 |

本文の抽出は ICCV と同じ方法（`../iccv/corpus.md` の「本文の抽出」）。PMLR 版の PDF は 1 ページ目の脚注（会議名・ライセンス）が段落に混ざるので、集計の前に取り除いた。付録は References で止めるので入らない。

## 限界

- **相関であって因果ではない**。分野の偏り（2026 年は LLM・エージェント・AI for Science の Oral が多い）を含む。
- 本文は 80 本で、ICCV（127 本）より少ない。節の分量や頻度の割合は ±5–10 ポイント程度の誤差を見込む。
- ICML の最高評価には **Position 論文**（主張を述べる論文。本文の統計では 80 本中 6 本）が含まれる。数字は Position 論文を含むが、型は `structure.md` 9 で分けて書いた。
- 2026 年の Oral は「Spotlight のうち Oral 発表に選ばれたもの」で、2025 年の Oral（独立した採択区分）と定義が少し違う。
- 本文の比較は最高評価の論文だけで、通常の採択論文の本文とは比べていない（比較は要旨だけ）。

## 対象論文（本文を集計した 80 本。✓ は精読した 40 本）

| # | 年 | 区分 | Oral セッション | タイトル | 精読 |
| --- | --- | --- | --- | --- | --- |
| 1 | 2025 | Oral | Algorithms | [Expected Variational Inequalities](https://proceedings.mlr.press/v267/zhang25a.html) |  |
| 2 | 2025 | Oral | Applications in Science and Language | [Learning Time-Varying Multi-Region Brain Communications  via Scalable Markovian Gaussian Processes](https://proceedings.mlr.press/v267/li25ck.html) |  |
| 3 | 2025 | Oral | Applications in Science and Language | [Long-Form Speech Generation with Spoken Language Models](https://proceedings.mlr.press/v267/park25k.html) | ✓ |
| 4 | 2025 | Oral | Data-Centric ML | [Improving the Scaling Laws of Synthetic Data with Deliberate Practice](https://proceedings.mlr.press/v267/askari-hemmat25a.html) |  |
| 5 | 2025 | Oral | Deep Learning Algorithms | [DistiLLM-2: A Contrastive Approach Boosts the Distillation of LLMs](https://proceedings.mlr.press/v267/ko25a.html) | ✓ |
| 6 | 2025 | Oral | Deep Learning Algorithms | [From Weight-Based to State-Based Fine-Tuning: Further Memory Reduction on LoRA with Parallel Control](https://proceedings.mlr.press/v267/zhang25au.html) |  |
| 7 | 2025 | Oral | Deep Learning Architectures | [In-Context Denoising with One-Layer Transformers: Connections between Attention and Associative Memory Retrieval](https://proceedings.mlr.press/v267/smart25a.html) | ✓ |
| 8 | 2025 | Oral | Diffusion Models | [Train for the Worst, Plan for the Best: Understanding Token Ordering in Masked Diffusions](https://proceedings.mlr.press/v267/kim25ah.html) | ✓ |
| 9 | 2025 | Oral | Efficient ML | [AdaSplash: Adaptive Sparse Flash Attention](https://proceedings.mlr.press/v267/goncalves25a.html) | ✓ |
| 10 | 2025 | Oral | Efficient ML | [ConceptAttention: Diffusion Transformers Learn Highly Interpretable Features](https://proceedings.mlr.press/v267/helbling25a.html) |  |
| 11 | 2025 | Oral | Evaluation | [On Path to Multimodal Generalist: General-Level and General-Bench](https://proceedings.mlr.press/v267/fei25a.html) | ✓ |
| 12 | 2025 | Oral | Learning Dynamics 2 | [LoRA Training Provably Converges to a Low-Rank Global Minimum Or It Fails Loudly (But it Probably Won't Fail)](https://proceedings.mlr.press/v267/kim25n.html) | ✓ |
| 13 | 2025 | Oral | Positions: Better Ways to Do Machine Learning | [Position: Certified Robustness Does Not (Yet) Imply Model Security](https://proceedings.mlr.press/v267/cullen25a.html) |  |
| 14 | 2025 | Oral | Positions: Generative AI Evaluation | [Position: Principles of Animal Cognition to Improve LLM Evaluations](https://proceedings.mlr.press/v267/rane25a.html) | ✓ |
| 15 | 2025 | Oral | Probablistic Models | [Rényi Neural Processes](https://proceedings.mlr.press/v267/wang25ew.html) |  |
| 16 | 2025 | Oral | Probablistic Models | [Score Matching with Missing Data](https://proceedings.mlr.press/v267/givens25a.html) | ✓ |
| 17 | 2025 | Oral | Reasoning | [rStar-Math: Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](https://proceedings.mlr.press/v267/guan25f.html) |  |
| 18 | 2025 | Oral | Reinforcement Learning | [Network Sparsity Unlocks the Scaling Potential of Deep Reinforcement Learning](https://proceedings.mlr.press/v267/ma25l.html) | ✓ |
| 19 | 2025 | Oral | Representations 1 | [Blink of an eye: a simple theory for feature localization in generative models](https://proceedings.mlr.press/v267/li25at.html) |  |
| 20 | 2025 | Oral | Safety and Security | [AutoAdvExBench: Benchmarking Autonomous Exploitation of Adversarial Example Defenses](https://proceedings.mlr.press/v267/carlini25a.html) |  |
| 21 | 2025 | Spotlight |  | [ActionPiece: Contextually Tokenizing Action Sequences for Generative Recommendation](https://proceedings.mlr.press/v267/hou25f.html) |  |
| 22 | 2025 | Spotlight |  | [Bridging Layout and RTL: Knowledge Distillation based Timing Prediction](https://proceedings.mlr.press/v267/wang25dn.html) |  |
| 23 | 2025 | Spotlight |  | [Counterfactual Graphical Models: Constraints and Inference](https://proceedings.mlr.press/v267/correa25a.html) |  |
| 24 | 2025 | Spotlight |  | [Data-Juicer Sandbox: A Feedback-Driven Suite for Multimodal Data-Model Co-development](https://proceedings.mlr.press/v267/chen25bm.html) | ✓ |
| 25 | 2025 | Spotlight |  | [Do We Really Need Message Passing in Brain Network Modeling?](https://proceedings.mlr.press/v267/yang25r.html) | ✓ |
| 26 | 2025 | Spotlight |  | [Efficient Source-free Unlearning via Energy-Guided Data Synthesis and Discrimination-Aware Multitask Optimization](https://proceedings.mlr.press/v267/wang25m.html) | ✓ |
| 27 | 2025 | Spotlight |  | [Efficient and Separate Authentication Image Steganography Network](https://proceedings.mlr.press/v267/zhou25p.html) |  |
| 28 | 2025 | Spotlight |  | [Efficiently Vectorized MCMC on Modern Accelerators](https://proceedings.mlr.press/v267/dance25a.html) | ✓ |
| 29 | 2025 | Spotlight |  | [Emergence and Effectiveness of Task Vectors in In-Context Learning: An Encoder Decoder Perspective](https://proceedings.mlr.press/v267/han25h.html) |  |
| 30 | 2025 | Spotlight |  | [Fishers for Free? Approximating the Fisher Information Matrix by Recycling the Squared Gradient Accumulator](https://proceedings.mlr.press/v267/li25j.html) |  |
| 31 | 2025 | Spotlight |  | [G-Designer: Architecting Multi-agent Communication Topologies via Graph Neural Networks](https://proceedings.mlr.press/v267/zhang25cu.html) | ✓ |
| 32 | 2025 | Spotlight |  | [Great Models Think Alike and this Undermines AI Oversight](https://proceedings.mlr.press/v267/goel25b.html) | ✓ |
| 33 | 2025 | Spotlight |  | [Hide & Seek: Transformer Symmetries Obscure Sharpness & Riemannian Geometry Finds It](https://proceedings.mlr.press/v267/silva25a.html) |  |
| 34 | 2025 | Spotlight |  | [Hyperspherical Normalization for Scalable Deep Reinforcement Learning](https://proceedings.mlr.press/v267/lee25u.html) |  |
| 35 | 2025 | Spotlight |  | [Lightweight Protocols for Distributed Private Quantile Estimation](https://proceedings.mlr.press/v267/aamand25a.html) |  |
| 36 | 2025 | Spotlight |  | [On the Guidance of Flow Matching](https://proceedings.mlr.press/v267/feng25s.html) | ✓ |
| 37 | 2025 | Spotlight |  | [Provable Benefits of Unsupervised Pre-training and Transfer Learning via Single-Index Models](https://proceedings.mlr.press/v267/jones-mccormick25a.html) | ✓ |
| 38 | 2025 | Spotlight |  | [Scaling Trends in Language Model Robustness](https://proceedings.mlr.press/v267/howe25a.html) |  |
| 39 | 2025 | Spotlight |  | [When and How Does CLIP Enable Domain and Compositional Generalization?](https://proceedings.mlr.press/v267/kempf25a.html) | ✓ |
| 40 | 2025 | Spotlight |  | [scSSL-Bench: Benchmarking Self-Supervised Learning for Single-Cell Data](https://proceedings.mlr.press/v267/ovcharenko25a.html) | ✓ |
| 41 | 2026 | Oral | AI Safety & Alignment | [The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes](https://proceedings.mlr.press/v306/taufeeque26a.html) | ✓ |
| 42 | 2026 | Oral | AI for Science: Differential Equations & Molecular Modeling | [Towards Sub-Second Molecular Docking as a Structural Primitive: A Quantized Consistency Diffusion Framework](https://proceedings.mlr.press/v306/zhang26ew.html) | ✓ |
| 43 | 2026 | Oral | AI for Science: Proteins and Genomic Sequences | [FLIP2: Expanding Protein Fitness Landscape Benchmarks for Real-World Machine Learning Applications](https://proceedings.mlr.press/v306/didi26a.html) |  |
| 44 | 2026 | Oral | AI for Science: Proteins and Genomic Sequences | [Protein Autoregressive Modeling via Multiscale Structure Generation](https://proceedings.mlr.press/v306/qu26b.html) | ✓ |
| 45 | 2026 | Oral | Agentic Systems | [OMAC: A Holistic Optimization Framework for LLM-Based Multi-Agent Collaboration](https://proceedings.mlr.press/v306/li26bf.html) | ✓ |
| 46 | 2026 | Oral | DL: Representations & Distributions | [LASER: Learning Active Sensing for Continuum Field Reconstruction](https://proceedings.mlr.press/v306/deng26y.html) |  |
| 47 | 2026 | Oral | Data-efficient Learning & Distillation | [On the Difficulty of Learning a Meta-network for Training Data Selection](https://proceedings.mlr.press/v306/du26u.html) | ✓ |
| 48 | 2026 | Oral | Diffusion Models | [Error Propagation Mechanisms and Compensation Strategies for Quantized Diffusion Models](https://proceedings.mlr.press/v306/liu26fv.html) |  |
| 49 | 2026 | Oral | Graph & Federated Learning | [PhenoBrain: Phenotype-Conditioned Long-Range Communication for Multi-Modal Brain Network Analysis](https://proceedings.mlr.press/v306/meng26f.html) |  |
| 50 | 2026 | Oral | LLM Alignment & Reliability | [Position: The Alignment Community is Unintentionally Building a Censor’s Toolkit](https://proceedings.mlr.press/v306/ball26c.html) | ✓ |
| 51 | 2026 | Oral | LLM Training & Inference Efficiency | [TokSuite: Measuring the Impact of Tokenizer Choice on Language Model Behavior](https://proceedings.mlr.press/v306/altintas26a.html) |  |
| 52 | 2026 | Oral | Reinforcement Learning: Theory | [Optimal Decision-Making Based on Prediction Sets](https://proceedings.mlr.press/v306/wang26ar.html) | ✓ |
| 53 | 2026 | Oral | Robotics and Multi-agent RL | [Optimal and Scalable MAPF via Multi-Marginal Optimal Transport and Schrödinger Bridges](https://proceedings.mlr.press/v306/khan26a.html) |  |
| 54 | 2026 | Oral | Scalability, Software, Hardware | [FlashSinkhorn: IO-Aware Entropic Optimal Transport on GPU](https://proceedings.mlr.press/v306/ye26l.html) |  |
| 55 | 2026 | Oral | Theory | [Exact Functional ANOVA Decomposition for Categorical Inputs Models](https://proceedings.mlr.press/v306/ferrere26a.html) | ✓ |
| 56 | 2026 | Oral | Theory | [Joint Learning in the Gaussian Single Index Model](https://proceedings.mlr.press/v306/pillaud-vivien26a.html) |  |
| 57 | 2026 | Oral | Theory: Deep Learning Expressivity | [Foundations of Equivariant Deep Learning: Unifying Graph and Sheaf Neural Networks](https://proceedings.mlr.press/v306/maruyama26a.html) | ✓ |
| 58 | 2026 | Oral | Time Series Modeling & Sampling | [ConFlux: Multivariate Time Series in Flux, One Unified Forecast in Confluence](https://proceedings.mlr.press/v306/wang26fy.html) |  |
| 59 | 2026 | Oral | Understanding: Interpretability & Cognition | [A Systematic Study of Behavioral Cloning for Scientific Data Annotation](https://proceedings.mlr.press/v306/chandok26a.html) |  |
| 60 | 2026 | Oral | Vision-Language Models & Video | [PhotoAgent: Exploratory Visual Aesthetic Planning with Large Vision Models](https://proceedings.mlr.press/v306/yao26r.html) | ✓ |
| 61 | 2026 | Spotlight |  | [A Constrained Optimization Perspective of Unrolled Transformers](https://proceedings.mlr.press/v306/porras-valenzuela26a.html) |  |
| 62 | 2026 | Spotlight |  | [A Factorized Low-Rank RNN Framework for Uncovering Independent Neural Latent Dynamics and Connectivity](https://proceedings.mlr.press/v306/li26ha.html) | ✓ |
| 63 | 2026 | Spotlight |  | [EcoVLA: Environment-Aware Adaptive Pruning with Interleaved Inference Orchestration for Vision-Language-Action Models](https://proceedings.mlr.press/v306/huang26h.html) |  |
| 64 | 2026 | Spotlight |  | [End-to-End Autoregressive Image Generation with 1D Semantic Tokenizer](https://proceedings.mlr.press/v306/chu26b.html) | ✓ |
| 65 | 2026 | Spotlight |  | [FIRE: Multi-fidelity Regression with Distribution-conditioned In-context Learning using Tabular Foundation Models](https://proceedings.mlr.press/v306/yu26au.html) | ✓ |
| 66 | 2026 | Spotlight |  | [Incremental BPE Tokenization](https://proceedings.mlr.press/v306/jiang26l.html) | ✓ |
| 67 | 2026 | Spotlight |  | [LaST$_{0}$: Latent Spatio-Temporal Chain-of-Thought for Robotic Vision-Language-Action Model](https://proceedings.mlr.press/v306/liu26ch.html) | ✓ |
| 68 | 2026 | Spotlight |  | [Linguistic Nepotism: Trading-off Quality for Language Preference in Multilingual RAG](https://proceedings.mlr.press/v306/ki26a.html) |  |
| 69 | 2026 | Spotlight |  | [Local Redundancy: An Information-Theoretic Measure of Plasticity from Synthetic Memorization](https://proceedings.mlr.press/v306/cheng26i.html) |  |
| 70 | 2026 | Spotlight |  | [MEnvAgent: Scalable Polyglot Environment Construction for Verifiable Software Engineering](https://proceedings.mlr.press/v306/guo26aa.html) |  |
| 71 | 2026 | Spotlight |  | [Neuro-evolutionary Continual Reinforcement Learning](https://proceedings.mlr.press/v306/li26gb.html) | ✓ |
| 72 | 2026 | Spotlight |  | [NeuronCtrl: Geometry-Aware Safe Closed-Loop Generative Control for Neuronal Microenvironment Dynamics](https://proceedings.mlr.press/v306/xu26d.html) | ✓ |
| 73 | 2026 | Spotlight |  | [Position: Assistive Agents Need Accessibility Alignment](https://proceedings.mlr.press/v306/hu26bl.html) |  |
| 74 | 2026 | Spotlight |  | [Position: Responsible AI for AI companions must actively combat violence toward intimate partners](https://proceedings.mlr.press/v306/ghoshal26a.html) | ✓ |
| 75 | 2026 | Spotlight |  | [Position: Universal Aesthetic Alignment Narrows Artistic Expression](https://proceedings.mlr.press/v306/guo26ao.html) |  |
| 76 | 2026 | Spotlight |  | [Prototype-guided Bilateral Alignment Multimodal Federated Learning](https://proceedings.mlr.press/v306/liao26b.html) |  |
| 77 | 2026 | Spotlight |  | [RED-HDP-HMM: Observation-Dependent Durations for Bayesian Nonparametric Sequential Models](https://proceedings.mlr.press/v306/slupinski26a.html) |  |
| 78 | 2026 | Spotlight |  | [Reverse Flow Matching: A Unified Framework for Online Reinforcement Learning with Diffusion and Flow Policies](https://proceedings.mlr.press/v306/li26fw.html) | ✓ |
| 79 | 2026 | Spotlight |  | [Understanding Self-Supervised Learning via Latent Distribution Matching](https://proceedings.mlr.press/v306/mikulasch26a.html) | ✓ |
| 80 | 2026 | Spotlight |  | [Variational Learning for Insertion-based Generation](https://proceedings.mlr.press/v306/zhang26fx.html) |  |
