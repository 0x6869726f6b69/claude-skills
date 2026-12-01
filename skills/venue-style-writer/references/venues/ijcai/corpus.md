# IJCAI コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字がどこから来たかと、読むときの注意をまとめる。作成日は 2026-12-01。

## 出典

- **最高評価の区分が無い**：IJCAI には Oral・Spotlight の区分が無く、本会議の論文の賞は **Distinguished Paper** だけ（毎年 3 本、開会式で発表）。
  - 2024（済州）、2025（モントリオール）、2026（IJCAI-ECAI、ブレーメン）の 9 本を、AIhub の発表記事から書き写し、`scripts/corpus.py` の `marks` の `titles` で付けた。
  - そのため、このプロファイルの統計は「IJCAI の Main Track の採択論文の標準」を表し、Distinguished Paper との違いは精読で傾向として見る。ほかの学会のプロファイル（最高評価論文だけから作った）とは性格が違う。
- **名簿と本文**：ijcai.org の proceedings のページ（`/proceedings/<年>/`）と、そこから張られた PDF。Main Track は 2024 年 790 本、2025 年 1,014 本、2026 年 694 本。特別トラック（AI for Good、Human-Centred AI、Survey、Sister Conferences、Journal、Demo など）は入れていない。
- **要旨**：proceedings の一覧ページには無い（論文ごとのページにある）ので、要旨とタイトルの「最高評価 vs それ以外」の比較はしていない。要旨の語数は本文の Abstract の節で数えた。
- **形式の規定**（2026-12-01 確認）：IJCAI-ECAI 2026 と IJCAI 2027 の Main Track の Call for Papers、IJCAI の Generative AI Policy（2026 年 11 月 11 日更新）、IJCAI 2027 の再現性のページ。テンプレート（Author's Kit）の中身は取得していない。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 60（Distinguished 9 + Main Track 51） | Distinguished Paper はすべて。Main Track は各年 17 本を無作為に選んだ（seed 0）。ユーザーが 60 本（約 0.06 GB）を選んだ。`scripts/corpus.py stats` / `families` |
| 精読 | 35（Distinguished 9 + Main Track 26） | 精読エージェント 5 体が 7 本ずつ読んだ。各エージェントには担当の論文をファイル名で渡し、Distinguished Paper を 1–2 本ずつ混ぜた。依頼文は `references/analyst_brief.md` を元に IJCAI 用の観点（7 ページの使い方、角括弧の著者・年の引用、分野をまたぐ読者、Distinguished と通常の採択の違い）を足したもの |
| ほかの学会との比較 | ICML 80 本、NeurIPS 60 本 | それぞれのプロファイルを作ったときのコーパスで、同じ指標を数えた |

- **本文の抽出**：IJCAI の 2 段組。1 ページ目の右段が 1 つの長いブロックになるので、最初は段組みの判定が外れ、右段（序論の続き）が要旨より前に読まれていた。左右の段の語数でも判定するよう `pdf_to_struct` を直し、全 60 本を抽出し直した。
- 各ページの柱（"Proceedings of the … International Joint Conference on Artificial Intelligence (IJCAI-24)"）が段落の頭に付いて抽出されるので、`FOOTER_RE` に足して集計から除いた。
- IJCAI の PDF 名は番号だけ（`0225.pdf`）で、年をまたぐとぶつかるので、`fetch` が年を付ける（`2024_0225`）。
- 付録は本文と別の補足資料なので入らない。PDF はテキスト化と確認が済んだ後に消した。

## 限界

- **相関であって因果ではない**。分野の偏り（KR・ゲーム理論・最適化の理論の論文が Distinguished Paper に多い）を含む。
- **Distinguished Paper は 9 本しかない**。通常の採択論文との違いは傾向として読む。統計の大半は通常の採択論文の標準。
- 本文は 60 本。割合には ±6–12 ポイント程度の誤差を見込む。
- 理論の論文と実験中心の論文が混ざっているので、語数・図表の数などは分布が広い。

## 対象論文（本文を集計した 60 本。✓ は精読した 35 本）

| # | 年 | 区分 | 分野 | タイトル | 精読 |
| --- | --- | --- | --- | --- | --- |
| 1 | 2024 | Distinguished | — | [Enhancing Controlled Query Evaluation through Epistemic Policies](https://www.ijcai.org/proceedings/2024/366) | ✓ |
| 2 | 2024 | Distinguished | — | [Online Combinatorial Optimization with Group Fairness Constraints](https://www.ijcai.org/proceedings/2024/44) | ✓ |
| 3 | 2024 | Distinguished | — | [Online Learning of Capacity-Based Preference Models](https://www.ijcai.org/proceedings/2024/787) | ✓ |
| 4 | 2024 | Main Track | Search | [A Swap Relaxation-Based Local Search for the Latin Square Completion Problem](https://www.ijcai.org/proceedings/2024/779) |  |
| 5 | 2024 | Main Track | Knowledge Representation and Reasoning | [A Tensor-Based Formalization of the Event Calculus](https://www.ijcai.org/proceedings/2024/397) | ✓ |
| 6 | 2024 | Main Track | Machine Learning | [DarkFed: A Data-Free Backdoor Attack in Federated Learning](https://www.ijcai.org/proceedings/2024/491) | ✓ |
| 7 | 2024 | Main Track | Game Theory and Economic Paradigms | [Determining Winners in Elections with Absent Votes](https://www.ijcai.org/proceedings/2024/312) | ✓ |
| 8 | 2024 | Main Track | Machine Learning | [Dual Contrastive Graph-Level Clustering with Multiple Cluster Perspectives Alignment](https://www.ijcai.org/proceedings/2024/417) |  |
| 9 | 2024 | Main Track | Machine Learning | [Efficient Offline Meta-Reinforcement Learning via Robust Task Representations and Adaptive Policy Generation](https://www.ijcai.org/proceedings/2024/500) | ✓ |
| 10 | 2024 | Main Track | Knowledge Representation and Reasoning | [Epistemic Logic Programs: Non-Ground and Counting Complexity](https://www.ijcai.org/proceedings/2024/369) | ✓ |
| 11 | 2024 | Main Track | Data Mining | [Estimating before Debiasing: A Bayesian Approach to Detaching Prior Bias in Federated Semi-Supervised Learning](https://www.ijcai.org/proceedings/2024/290) |  |
| 12 | 2024 | Main Track | Machine Learning | [FedGCS: A Generative Framework for Efficient Client Selection in Federated Learning via Gradient-based Optimization](https://www.ijcai.org/proceedings/2024/526) |  |
| 13 | 2024 | Main Track | Computer Vision | [FineFMPL: Fine-grained Feature Mining Prompt Learning for Few-Shot Class Incremental Learning](https://www.ijcai.org/proceedings/2024/144) |  |
| 14 | 2024 | Main Track | Data Mining | [Real-World Networks Are Low-Dimensional: Theoretical and Practical Assessment](https://www.ijcai.org/proceedings/2024/225) |  |
| 15 | 2024 | Main Track | Machine Learning | [Simple Contrastive Multi-View Clustering with Data-Level Fusion](https://www.ijcai.org/proceedings/2024/519) | ✓ |
| 16 | 2024 | Main Track | Data Mining | [Spatial-Temporal Perceiving: Deciphering User Hierarchical Intent in Session-Based Recommendation](https://www.ijcai.org/proceedings/2024/267) | ✓ |
| 17 | 2024 | Main Track | Machine Learning | [SpecAR-Net: Spectrogram Analysis and Representation Network for Time Series](https://www.ijcai.org/proceedings/2024/433) |  |
| 18 | 2024 | Main Track | Machine Learning | [Task-Agnostic Self-Distillation for Few-Shot Action Recognition](https://www.ijcai.org/proceedings/2024/600) | ✓ |
| 19 | 2024 | Main Track | AI Ethics, Trust, Fairness | [The Impact of Features Used by Algorithms on Perceptions of Fairness](https://www.ijcai.org/proceedings/2024/42) | ✓ |
| 20 | 2024 | Main Track | Computer Vision | [Who Looks like Me: Semantic Routed Image Harmonization](https://www.ijcai.org/proceedings/2024/145) |  |
| 21 | 2025 | Distinguished | — | [Boost Embodied AI Models with Robust Compression Boundary](https://www.ijcai.org/proceedings/2025/766) | ✓ |
| 22 | 2025 | Distinguished | — | [Combining MORL with Restraining Bolts to Learn Normative Behaviour](https://www.ijcai.org/proceedings/2025/514) | ✓ |
| 23 | 2025 | Distinguished | — | [Speeding Up Hyper-Heuristics With Markov-Chain Operator Selection and the Only-Worsening Acceptance Operator](https://www.ijcai.org/proceedings/2025/984) | ✓ |
| 24 | 2025 | Main Track | Knowledge Representation and Reasoning | [A Fine-Grained Complexity View on Propositional Abduction - Algorithms and Lower Bounds](https://www.ijcai.org/proceedings/2025/508) | ✓ |
| 25 | 2025 | Main Track | Knowledge Representation and Reasoning | [A Logic of General Attention Using Edge-Conditioned Event Models](https://www.ijcai.org/proceedings/2025/484) | ✓ |
| 26 | 2025 | Main Track | Multidisciplinary Topics and Applications | [Attention-based Conditional Random Field for Financial Fraud Detection](https://www.ijcai.org/proceedings/2025/870) |  |
| 27 | 2025 | Main Track | Machine Learning | [CRAFT: Time Series Forecasting with Cross-Future Behavior Awareness](https://www.ijcai.org/proceedings/2025/785) | ✓ |
| 28 | 2025 | Main Track | Machine Learning | [Dynamic and Adaptive Feature Generation with LLM](https://www.ijcai.org/proceedings/2025/782) | ✓ |
| 29 | 2025 | Main Track | Computer Vision | [Exploiting Position Information in Convolutional Kernels for Structural Re-parameterization](https://www.ijcai.org/proceedings/2025/121) | ✓ |
| 30 | 2025 | Main Track | Computer Vision | [External Memory Matters: Generalizable Object-Action Memory for Retrieval-Augmented Long-Term Video Understanding](https://www.ijcai.org/proceedings/2025/97) | ✓ |
| 31 | 2025 | Main Track | Data Mining | [Flow-based Time-aware Causal Structure Learning for Sequential Recommendation](https://www.ijcai.org/proceedings/2025/389) | ✓ |
| 32 | 2025 | Main Track | Computer Vision | [G3PT: Unleash the Power of Autoregressive Modeling in 3D Generation via Cross-Scale Querying Transformer](https://www.ijcai.org/proceedings/2025/262) |  |
| 33 | 2025 | Main Track | Computer Vision | [IE-PMMA:Point Cloud Completion Through Inverse Edge-aware Upsampling and Precise Multi-Modal Feature Alignment](https://www.ijcai.org/proceedings/2025/138) |  |
| 34 | 2025 | Main Track | Humans and AI | [ListenNet: A Lightweight Spatio-Temporal Enhancement Nested Network for Auditory Attention Detection](https://www.ijcai.org/proceedings/2025/461) |  |
| 35 | 2025 | Main Track | Machine Learning | [Multi-granularity Knowledge Transfer for Continual Reinforcement Learning](https://www.ijcai.org/proceedings/2025/669) | ✓ |
| 36 | 2025 | Main Track | Machine Learning | [Robust Graph Contrastive Learning for Incomplete Multi-view Clustering](https://www.ijcai.org/proceedings/2025/810) |  |
| 37 | 2025 | Main Track | Multidisciplinary Topics and Applications | [RRG-Mamba: Efficient Radiology Report Generation with State Space Model](https://www.ijcai.org/proceedings/2025/824) |  |
| 38 | 2025 | Main Track | Machine Learning | [SpectralGap: Graph-Level Out-of-Distribution Detection via Laplacian Eigenvalue Gaps](https://www.ijcai.org/proceedings/2025/584) |  |
| 39 | 2025 | Main Track | Computer Vision | [Wave-wise Discriminative Tracking by Phase-Amplitude Separation, Augmentation and Mixture](https://www.ijcai.org/proceedings/2025/215) | ✓ |
| 40 | 2025 | Main Track | AI Ethics, Trust, Fairness | [Weakly-supervised Audio Temporal Forgery Localization via Progressive Audio-language Co-learning Network](https://www.ijcai.org/proceedings/2025/65) |  |
| 41 | 2026 | Distinguished | — | [Approximate Strategyproofness in Approval-Based Budget Division](https://www.ijcai.org/proceedings/2026/371) | ✓ |
| 42 | 2026 | Distinguished | — | [StreamTimer: Efficient Inference for Long-Context Time Series Transformers](https://www.ijcai.org/proceedings/2026/327) | ✓ |
| 43 | 2026 | Distinguished | — | [Tuple Inconsistency Measures: Toward Explaining Query Answers](https://www.ijcai.org/proceedings/2026/430) | ✓ |
| 44 | 2026 | Main Track | Agent-based and Multi-agent Systems | [A Lightweight Traffic Map for Efficient Anytime LaCAM](https://www.ijcai.org/proceedings/2026/38) |  |
| 45 | 2026 | Main Track | Humans and AI | [An Emotion-Preserving Conditional Information Bottleneck for Domain-Generalizable Speech Emotion Recognition](https://www.ijcai.org/proceedings/2026/414) | ✓ |
| 46 | 2026 | Main Track | Multidisciplinary Topics and Applications | [BEACON: Budget-Efficient Discovery of Policy Violations in Large Language Models via Cognitive-Guided Monte Carlo Tree Search](https://www.ijcai.org/proceedings/2026/615) |  |
| 47 | 2026 | Main Track | Constraint Satisfaction and Optimization | [Beyond Hard Writes and Rigid Preservation: Soft Recursive Least-Squares for Lifelong LLM Editing](https://www.ijcai.org/proceedings/2026/265) | ✓ |
| 48 | 2026 | Main Track | Natural Language Processing | [COMPACT: Common-token Optimized Model Pruning Across Channels and Tokens](https://www.ijcai.org/proceedings/2026/641) |  |
| 49 | 2026 | Main Track | Knowledge Representation and Reasoning | [Counterfactual Estimation via Temporal-Aware Intervention Networks](https://www.ijcai.org/proceedings/2026/454) | ✓ |
| 50 | 2026 | Main Track | Computer Vision | [Distribution-Aware Energy Minimization: Physical-Inspired Efficient Active Learning and Quantum Potentials](https://www.ijcai.org/proceedings/2026/225) |  |
| 51 | 2026 | Main Track | AI Ethics, Trust, Fairnes | [Lookahead Branching for Neural Network Verification](https://www.ijcai.org/proceedings/2026/59) | ✓ |
| 52 | 2026 | Main Track | Computer Vision | [MLLM-ITM: Multimodal Large Language Model Promotes Inverse Tone Mapping](https://www.ijcai.org/proceedings/2026/169) | ✓ |
| 53 | 2026 | Main Track | Natural Language Processing | [ScholarSum: Student-Teacher Abstractive Summarization via Knowledge Graph Reasoning and Reflective Refinement](https://www.ijcai.org/proceedings/2026/675) |  |
| 54 | 2026 | Main Track | Game Theory and Economic Paradigms | [Stability Under Valuation Updates in Coalition Formation](https://www.ijcai.org/proceedings/2026/380) | ✓ |
| 55 | 2026 | Main Track | Search | [Theoretical Analysis of Multi-Objective Evolutionary Algorithms on Integer Spaces with Local Optima](https://www.ijcai.org/proceedings/2026/707) |  |
| 56 | 2026 | Main Track | AI Ethics, Trust, Fairnes | [Toward LoRA Copyright Protection with an Authorized Dual-Watermarking Framework](https://www.ijcai.org/proceedings/2026/96) |  |
| 57 | 2026 | Main Track | Natural Language Processing | [Toward Preference-aligned Large Language Models via Residual-based Model Steering](https://www.ijcai.org/proceedings/2026/642) | ✓ |
| 58 | 2026 | Main Track | AI Ethics, Trust, Fairnes | [Towards Fair Graph Learning Without Demographic Supervision](https://www.ijcai.org/proceedings/2026/89) |  |
| 59 | 2026 | Main Track | Computer Vision | [Transferable Attacks on Open-Vocabulary Video Instance Segmentation via Dual-Objective Triggers](https://www.ijcai.org/proceedings/2026/180) | ✓ |
| 60 | 2026 | Main Track | Data Mining | [Two-Stage Fine-Grained Trajectory Generation Constrained by Road Networks](https://www.ijcai.org/proceedings/2026/324) |  |
