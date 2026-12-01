# NeurIPS コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字の出どころと、読むときの注意。作成日 2026-12-01。

## 出典

- 採択区分と要旨：NeurIPS 公式バーチャルサイトの `neurips-2025-orals-posters.json`（`decision` 欄と、OpenReview の group から分かる track）。
  - main track：Oral 77 本、Spotlight 687 本、Poster 4,523 本
  - Datasets & Benchmarks track（D&B）：Oral 7 本、Spotlight 56 本、Poster 434 本
  - Position Paper track：Oral 9 本、そのほかの採択 31 本
- 本文：proceedings.neurips.cc（NeurIPS 2025 = Advances in Neural Information Processing Systems 38）の PDF。タイトルで照合し、main の Oral 76/77 本、Spotlight 681/687 本、D&B と Position は全部が見つかった。
- 形式の規定：NeurIPS 2025 の Call for Papers、Call for Datasets & Benchmarks、Call for Position Papers、Paper Checklist Guidelines、LLM Policy、Reviewer Guidelines、FAQ（2026-12-01 確認）。スタイルファイル（`Styles.zip`）は取得していない。

**2026 年を含めていない理由**：NeurIPS 2026 は 12 月に開催で、proceedings がまだ出ていない。OpenReview はスクリプトからの PDF の取得を拒む（403）。arXiv 版で代える案もあったが、査読前の版が混ざるので、ユーザーと相談して 2025 年だけにした。2026 年の proceedings が出たら、`scripts/corpus.py` の `VENUES` に `neurips2026` を足して同じ手順で作り直せる。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 60（main Oral 32 + main Spotlight 16 + D&B Oral 4 + Position Oral 8） | track と区分ごとに無作為抽出（seed 0）。`scripts/corpus.py stats` / `families` |
| 精読 | 40（main Oral 18 + main Spotlight 10 + D&B 4 + Position 8） | main の Oral は発表セッション（分野）が重ならないように選んだ。精読エージェント 5 体が 8 本ずつ（`references/analyst_brief.md` を元に NeurIPS 用の観点を足した依頼文で：引用の形式、定理の示し方、限界の置き場所、再現性の記述、意義の主張、D&B と Position の型） |
| 要旨の比較 | 5,849 | 最高評価（Oral 90 + Spotlight 743 = 833 本）とそれ以外（5,016 本）。タイトルが "Position:" で始まる論文は除いた（"Position:" を付けない Position 論文は残っている） |

本文の抽出は ICCV と同じ方法（`../iccv/corpus.md` の「本文の抽出」）。NeurIPS の PDF は 1 段組なので、ページごとに 1 段組か 2 段組かを判定して読む順を決めた（このプロファイルを作るときに `pdf_to_struct` に足した処理）。1 ページ目の脚注（`39th Conference on Neural Information Processing Systems (NeurIPS 2025).`）は集計の前に取り除いた。付録とチェックリストは References の後ろにあるので入らない。

## 限界

- **相関であって因果ではない**。分野の偏り（理論・生成モデル・強化学習・マルチモーダルが Oral に多い）を含む。
- 本文は 60 本で、ICCV（127 本）・ICML（80 本）より少ない。節の分量や頻度の割合は ±6–12 ポイント程度の誤差を見込む。D&B（4 本）と Position（8 本）は型を読む材料で、数字の代表にはならない。
- 1 年分（2025）だけ。
- **限界・broader impact は付録やチェックリストに置かれることが多く、本文の抽出では数え落とす**。本文に限界の節があるかどうかは数えられるが、論文全体に限界の記述があるかどうかは分からない。
- 本文の比較は最高評価の論文だけで、通常の採択論文の本文とは比べていない（比較は要旨とタイトルだけ）。

## 対象論文（本文を集計した 60 本。✓ は精読した 40 本）

| # | track | 区分 | Oral セッション | タイトル | 精読 |
| --- | --- | --- | --- | --- | --- |
| 1 | main | Oral | Reinforcement/State-space 3 | [1000 Layer Networks for Self-Supervised RL: Scaling Depth Can Enable New Goal-Reaching Capabilities](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e74ee34cc0f2d0780f34ee77d8fba25b-Abstract-Conference.html) | ✓ |
| 2 | main | Oral | Reinforcement/State-space 2 | [A Clean Slate for Offline Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ebd3fdd63c57df59a8ba523655e6c86f-Abstract-Conference.html) | ✓ |
| 3 | main | Oral | Deep Learning 1 | [A multiscale analysis of mean-field transformers in the moderate interaction regime](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c13b1fc8720cb1f465cd263914054e19-Abstract-Conference.html) |  |
| 4 | main | Oral | Reinforcement/State-space 3 | [A Snapshot of Influence: A Local Data Attribution Framework for Online Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/377d0752059d3d4686aa021b664a25dd-Abstract-Conference.html) |  |
| 5 | main | Oral | Algorithm 1 | [Adjoint Schrödinger Bridge Sampler](https://proceedings.neurips.cc/paper_files/paper/2025/hash/174692c52dc84fad2b2e99dd8637ce6a-Abstract-Conference.html) | ✓ |
| 6 | main | Oral | Theory 2 | [Agnostic Active Learning Is Always Better Than Passive Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e58dfd0157cb9de91e7a513d3148aad5-Abstract-Conference.html) |  |
| 7 | main | Oral | Optimization | [Analog In-memory Training on General Non-ideal Resistive Elements: The Impact of Response Functions](https://proceedings.neurips.cc/paper_files/paper/2025/hash/97b5b0b91d34b84fc0951560e803caee-Abstract-Conference.html) |  |
| 8 | main | Oral | Deep Learning 2 | [Auto-Compressing Networks](https://proceedings.neurips.cc/paper_files/paper/2025/hash/9ff1ac9a659085fed0735362cafe5e53-Abstract-Conference.html) | ✓ |
| 9 | main | Oral | Multimodel 3 | [Boosting Knowledge Utilization in Multimodal Large Language Models via Adaptive Logits Fusion and Attention Reallocation](https://proceedings.neurips.cc/paper_files/paper/2025/hash/34e1dbe95d34d7ebaf99b9bcaeb5b2be-Abstract-Conference.html) |  |
| 10 | main | Oral | Application 2 | [ControlFusion: A Controllable Image Fusion Network with Language-Vision Degradation Prompts](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ab96f6d04380de817ed3a1bad9b92f2e-Abstract-Conference.html) |  |
| 11 | main | Oral | Graph | [Discovering Opinion Intervals from Conflicts in Signed Graphs](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fe4326696299485549b1896c4a1afe32-Abstract-Conference.html) |  |
| 12 | main | Oral | Multimodal 1 | [Dynam3D: Dynamic Layered 3D Tokens Empower VLM for Vision-and-Language Navigation](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e1a1847e39a7b79b41199176b152f0e6-Abstract-Conference.html) |  |
| 13 | main | Oral | Theory 2 | [Dynamical Decoupling of Generalization and Overfitting in Large Two-Layer Networks](https://proceedings.neurips.cc/paper_files/paper/2025/hash/261a154e3de61a0a8a1303c8a6c81ac7-Abstract-Conference.html) | ✓ |
| 14 | main | Oral | Deep Learning 2 | [Dynamical Low-Rank Compression of Neural Networks with Robustness under Adversarial Attacks](https://proceedings.neurips.cc/paper_files/paper/2025/hash/cd5c450b7b3a004380cba0ff704a0cc9-Abstract-Conference.html) |  |
| 15 | main | Oral | Multimodal 4 | [ElasticMM: Efficient Multimodal LLMs Serving with Elastic Multimodal Parallelism](https://proceedings.neurips.cc/paper_files/paper/2025/hash/87726969ce38e9a676ca1fd4459ba77d-Abstract-Conference.html) | ✓ |
| 16 | main | Oral | Optimization | [Generalized Gradient Norm Clipping & Non-Euclidean $(L_0,L_1)$-Smoothness](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1e6e0c2edb159b2ad2f9419b898f56d3-Abstract-Conference.html) | ✓ |
| 17 | main | Oral | Graph | [GnnXemplar: Exemplars to Explanations - Natural Language Rules for Global GNN Interpretability](https://proceedings.neurips.cc/paper_files/paper/2025/hash/698b6c484ca4988c9aa21f8d965a7f90-Abstract-Conference.html) | ✓ |
| 18 | main | Oral | Theory 4 | [Improved Regret Bounds for Gaussian Process Upper Confidence Bound in Bayesian Optimization](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bc099666677ded6cdd0b8fbcfe0a4eb-Abstract-Conference.html) |  |
| 19 | main | Oral | Generation/Simulation 3 | [InfinityStar: Unified Spacetime AutoRegressive Modeling for Visual Generation](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f832f6d70ea73779369142dac61a389f-Abstract-Conference.html) | ✓ |
| 20 | main | Oral | Multimodal 1 | [Interactive Cross-modal Learning for Text-3D Scene Retrieval](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8ce0b141fb61bb847898d0b6258f9acf-Abstract-Conference.html) |  |
| 21 | main | Oral | Deep Learning 3 | [Learning (Approximately) Equivariant Networks via Constrained Optimization](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d4ee9e805cc90f636c66778225181036-Abstract-Conference.html) | ✓ |
| 22 | main | Oral | Generation/Simulation 2 | [Mean Flows for One-step Generative Modeling](https://proceedings.neurips.cc/paper_files/paper/2025/hash/6d13e085b79d454da5910e4ca82a3d9d-Abstract-Conference.html) | ✓ |
| 23 | main | Oral | Generation/Simulation 1 | [On the Closed-Form of Flow Matching: Generalization Does Not Arise from Target Stochasticity](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0ca819b3e8126e19a008c38cd0c371ea-Abstract-Conference.html) | ✓ |
| 24 | main | Oral | Theory 1 | [Optimal Mistake Bounds for Transductive Online Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/df59090e951681e0f98d40f131c4b628-Abstract-Conference.html) | ✓ |
| 25 | main | Oral | Multimodal 1 | [Perception Encoder: The best visual embeddings are not at the output of the network](https://proceedings.neurips.cc/paper_files/paper/2025/hash/57bc0a850255e2041341bf74c7e2b9fa-Abstract-Conference.html) | ✓ |
| 26 | main | Oral | Application 1 | [PhySense: Sensor Placement Optimization for Accurate Physics Sensing](https://proceedings.neurips.cc/paper_files/paper/2025/hash/332b4fbe322e11a71fa39d91c664d8fa-Abstract-Conference.html) | ✓ |
| 27 | main | Oral | Application 3 | [QoQ-Med: Building Multimodal Clinical Foundation Models with Domain-Aware GRPO Training](https://proceedings.neurips.cc/paper_files/paper/2025/hash/359ffa88712bd688963a0ca641d8330b-Abstract-Conference.html) | ✓ |
| 28 | main | Oral | Graph | [RAG4GFM: Bridging Knowledge Gaps in Graph Foundation Models through Graph Retrieval Augmented Generation](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0c3ce12ad831324fff8144c8025eb17b-Abstract-Conference.html) |  |
| 29 | main | Oral | Multimodel 3 | [Rethinking Multimodal Learning from the Perspective of Mitigating Classification Ability Disproportion](https://proceedings.neurips.cc/paper_files/paper/2025/hash/bc1e2f74256538e3549e55c995dd59cf-Abstract-Conference.html) |  |
| 30 | main | Oral | Reinforcement/State-space 1 | [SAGE: A Unified Framework for Generalizable Object State Recognition with State-Action Graph Embedding](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5623c35f3ab5e2c72aeb3abce27dc28f-Abstract-Conference.html) | ✓ |
| 31 | main | Oral | Theory 4 | [Spectral Perturbation Bounds for Low-Rank Approximation with Applications to Privacy](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0e2cf47a9f948f8e8f283d06c118e3ae-Abstract-Conference.html) |  |
| 32 | main | Oral | Neuroscience | [Task-Optimized Convolutional Recurrent Networks Align with Tactile Processing in the Rodent Brain](https://proceedings.neurips.cc/paper_files/paper/2025/hash/639fa41231488ce73d8c4d6bb2886e81-Abstract-Conference.html) | ✓ |
| 33 | main | Spotlight |  | [BevSplat: Resolving Height Ambiguity via Feature-Based Gaussian Primitives for Weakly-Supervised Cross-View Localization](https://proceedings.neurips.cc/paper_files/paper/2025/hash/e5ba3d6d93213db6b1d1931c6517fe1a-Abstract-Conference.html) |  |
| 34 | main | Spotlight |  | [Compositional Monte Carlo Tree Diffusion for Extendable Planning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/afbe068bd0469f4cd778c0f8106181b6-Abstract-Conference.html) | ✓ |
| 35 | main | Spotlight |  | [Efficient Knowledge Transfer in Federated Recommendation for Joint Venture Ecosystem](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b4f9b809750373d111728b8a5f649ece-Abstract-Conference.html) |  |
| 36 | main | Spotlight |  | [Fast Projection-Free Approach (without Optimization Oracle) for Optimization over Compact Convex Set](https://proceedings.neurips.cc/paper_files/paper/2025/hash/654a49a2e6e71dfc7a8bbb06e0ed462c-Abstract-Conference.html) |  |
| 37 | main | Spotlight |  | [FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving](https://proceedings.neurips.cc/paper_files/paper/2025/hash/61466f2c7a87edfa5898665c70af0e90-Abstract-Conference.html) | ✓ |
| 38 | main | Spotlight |  | [Is Noise Conditioning Necessary? A Unified Theory of Unconditional Graph Diffusion Models](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3b00db522fbd628390f41a010d0eaf1f-Abstract-Conference.html) | ✓ |
| 39 | main | Spotlight |  | [Measuring and Controlling Solution Degeneracy across Task-Trained Recurrent Neural Networks](https://proceedings.neurips.cc/paper_files/paper/2025/hash/979d5a0ecc2cc3653928c5b793fc416b-Abstract-Conference.html) | ✓ |
| 40 | main | Spotlight |  | [OpenCUA: Open Foundations for Computer-Use Agents](https://proceedings.neurips.cc/paper_files/paper/2025/hash/cc7ae529e945226b0d52ea4ac478c4f3-Abstract-Conference.html) | ✓ |
| 41 | main | Spotlight |  | [Practical do-Shapley Explanations with Estimand-Agnostic Causal Inference](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fa6d414c39a91ce41152dedd9fe6d144-Abstract-Conference.html) | ✓ |
| 42 | main | Spotlight |  | [RGB-Only Supervised Camera Parameter Optimization in Dynamic Scenes](https://proceedings.neurips.cc/paper_files/paper/2025/hash/546888acdf5dd477333d6ebb88ff72bf-Abstract-Conference.html) |  |
| 43 | main | Spotlight |  | [Robust learning of halfspaces under log-concave marginals](https://proceedings.neurips.cc/paper_files/paper/2025/hash/91a5bb5e5939cb075f5f2464d7b8bbf0-Abstract-Conference.html) | ✓ |
| 44 | main | Spotlight |  | [Self-Perturbed Anomaly-Aware Graph Dynamics for Multivariate Time-Series Anomaly Detection](https://proceedings.neurips.cc/paper_files/paper/2025/hash/7a7fb67a148a9aac94cc6d85989d7757-Abstract-Conference.html) |  |
| 45 | main | Spotlight |  | [Some Optimizers are More Equal: Understanding the Role of Optimizers in Group Fairness](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1395b425d06a50e42fafe91cf04f3a98-Abstract-Conference.html) | ✓ |
| 46 | main | Spotlight |  | [Towards Building Model/Prompt-Transferable Attackers against Large Vision-Language Models](https://proceedings.neurips.cc/paper_files/paper/2025/hash/fe5e73e8817e3b4d4d0a2b9a7396495f-Abstract-Conference.html) | ✓ |
| 47 | main | Spotlight |  | [Utility Engineering: Analyzing and Controlling Emergent Value Systems in AIs](https://proceedings.neurips.cc/paper_files/paper/2025/hash/cde63e648cd586a2a9b5764c73ce15ee-Abstract-Conference.html) | ✓ |
| 48 | main | Spotlight |  | [Vanish into Thin Air: Cross-prompt Universal Adversarial Attacks for SAM2](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d2511dfb731fa336739782ba825cd98c-Abstract-Conference.html) |  |
| 49 | D&B | Oral | Generation/Simulation 3 | [BEDLAM2.0: Synthetic humans and cameras in motion](https://proceedings.neurips.cc/paper_files/paper/2025/hash/459284de95cf45c8070aa9ef72d0085c-Abstract-Datasets_and_Benchmarks_Track.html) | ✓ |
| 50 | D&B | Oral | Multimodal 2 | [CoralVQA: A Large-Scale Visual Question Answering Dataset for Coral Reef Image Understanding](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5089f437efe0333903559a1010904579-Abstract-Datasets_and_Benchmarks_Track.html) | ✓ |
| 51 | D&B | Oral | Application 3 | [NOVA: A Benchmark for Rare Anomaly Localization and Clinical Reasoning in Brain MRI](https://proceedings.neurips.cc/paper_files/paper/2025/hash/96a9caf416c8951812a666eca742e050-Abstract-Datasets_and_Benchmarks_Track.html) | ✓ |
| 52 | D&B | Oral | Application 1 | [OrthoLoC: UAV 6-DoF Localization and Calibration Using Orthographic Geodata](https://proceedings.neurips.cc/paper_files/paper/2025/hash/2f6a83edafb6b37a80487ce0a6a47e96-Abstract-Datasets_and_Benchmarks_Track.html) | ✓ |
| 53 | Position | Oral |  | [Machine Unlearning Doesn't Do What You Think:  Lessons for Generative AI Policy and Research](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8110ef9878e4642ad848ca583d37d7ca-Abstract-Position_Paper_Track.html) | ✓ |
| 54 | Position | Oral | Position Paper Orals | [More effort is needed to protect pedestrian privacy in the era of AI](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1bd54ea731f963008675ba5daed25ca4-Abstract-Position_Paper_Track.html) | ✓ |
| 55 | Position | Oral |  | [NeurIPS should lead scientific consensus on AI policy](https://proceedings.neurips.cc/paper_files/paper/2025/hash/331ce18a6412fa4b1f8215ad5c60db58-Abstract-Position_Paper_Track.html) | ✓ |
| 56 | Position | Oral |  | [Position: Bridge the Gaps between Machine Unlearning and AI Regulation](https://proceedings.neurips.cc/paper_files/paper/2025/hash/9ded239c04ffa90ba51125d13c6c0c39-Abstract-Position_Paper_Track.html) | ✓ |
| 57 | Position | Oral | Position Paper Orals | [Position: If Innovation in AI systematically Violates Fundamental Rights, Is It Innovation at All?](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1ae5c1db7569a6c2f395020765b119a4-Abstract-Position_Paper_Track.html) | ✓ |
| 58 | Position | Oral |  | [Position: Machine Learning Conferences Should Establish a "Refutations and Critiques" Track](https://proceedings.neurips.cc/paper_files/paper/2025/hash/9118ad115831e52cfeec1acd40c6e0f3-Abstract-Position_Paper_Track.html) | ✓ |
| 59 | Position | Oral | Position Paper Orals | [Real-Time Hyper-Personalized Generative AI Should Be Regulated to Prevent the Rise of "Digital Heroin"](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b64401e90a03f04dbfb2b6caf8691d1a-Abstract-Position_Paper_Track.html) | ✓ |
| 60 | Position | Oral |  | [Stop the Nonconsensual Use of Nude Images in Research](https://proceedings.neurips.cc/paper_files/paper/2025/hash/657f1d2c3b933f534f3737125f7b6429-Abstract-Position_Paper_Track.html) | ✓ |
