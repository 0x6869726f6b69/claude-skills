# COLT コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字がどこから来たかと、読むときの注意をまとめる。作成日は 2026-12-02。

## 出典

- **最高評価の区分**：COLT には Oral の区分が無い。論文賞は Best Paper と Best Student Paper（Mark Fulk Award）で、委員会は賞を出さないことも、複数の論文に分けることもできる。
  - 2024 年：Best Paper 2 本、Best Student Paper 1 本（公式の Awards のページ）。
  - 2025 年：Best Paper 1 本、Best Student Paper 2 本。公式サイトに受賞のページが無いので、受賞者の大学の発表（Yale、UW–Madison、清華大学）から取った。
  - 2026 年：Best Paper 1 本、Best Student Paper（Mark Fulk Award）1 本（公式の Awards のページ）。
  - 計 8 本を `scripts/corpus.py` の `marks` の `titles` に書き写した。
- **名簿と本文**：PMLR の巻（COLT 2024 は v247、2025 は v291、2026 は v336。オープンアクセス）。`scripts/corpus.py` の `load_pmlr_volume` が巻のページから名簿を作る。2024 年 170 本、2025 年 182 本、2026 年 197 本。
  - **外したもの**：Open Problem（2024 年 9 本、2025 年 5 本、2026 年 2 本。"Invited Open Problem" を含む）、序文、4 ページ未満の論文（著者が proceedings を辞退して 1–3 ページの要旨だけを載せたもの。2024 年 23 本、2025 年 31 本、2026 年 21 本）。
  - **受賞のうち 2 本は要旨だけ**だった（2024 年の Best Paper の 1 本と 2025 年の Best Paper）。arXiv の版を探し、COLT の書式のものだけを使った（`fetch --check colt`）。2024 年の 1 本は COLT の書式で通り、2025 年の 1 本は参考文献が 25 ページ目より後に始まる長い版だったので外した。
- **要旨**：名簿のページに要旨が無いので、要旨の「受賞 vs それ以外」の比較はしていない。要旨の語数は本文の Abstract の節で数えた。
- **形式の規定**（2026-12-02 確認）：COLT 2027 の Call for Papers（LLM の規定は「Coming soon」）と COLT 2026 の Call for Papers（LLM の規定あり）。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 60（受賞 7 + 採択 53） | 受賞は本文がある 7 本すべて。採択論文は、各年の名簿から seed 0 で 18 本ずつ無作為に選び、抽出に失敗した 3 本（見出しが取れなかった 2 本と、序文 1 本）と Open Problem 1 本を同じ年の別の論文に替え、年ごとに 20 本（受賞を含む）になるよう 2024 年の 1 本を外した。ユーザーが 60 本（約 0.05 GB）を選んだ。`scripts/corpus.py stats` / `families` |
| 精読 | 40（受賞 7 + 採択 33） | 精読エージェント 5 体が 8 本ずつ読んだ。採択は各年 11 本。各エージェントには担当の論文をファイル名で渡し、受賞を 1–2 本ずつ混ぜた。依頼文は `references/analyst_brief.md` を元に COLT 用の観点（主定理の置き方、技術の概要、12 ページの使い方、上界と下界、比較の表）を足したもの |
| ほかの学会との比較 | 14 学会のプロファイル | それぞれの `stats.json` の値 |

- **抽出**：PMLR の 1 ページ目の表示（"Proceedings of Machine Learning Research vol …"、"Editors: …"）は前付けとして本文の集計から外れる。長い論文の目次（"1 Introduction 3" の行）は `pdf_to_struct` が落とす（COLT で足した）。箇条書きの項目が見出しにならないよう、機能語で終わる見出しを退ける（COLT で足した）。
- **数式は崩れている**：PDF の抽出では記号・添字が欠ける。文長や語の数には数式の断片が混じるので、手法の節の数字は割り引いて読む。
- References で止めているので、付録（証明の大半）は入らない。PDF はテキスト化と確認が済んだ後に消した。

## 限界

- **相関であって因果ではない**。
- **受賞は 7 本しかない**。統計はほぼ採択論文の標準。受賞との違いは傾向として読む。
- 見出しの抽出が一部崩れた論文がある（目次の番号が残った見出し 1 本、アルゴリズムの行が見出しになった 1 本）。節の配分の数字は目安。
- 本文は 60 本。割合には ±6–12 ポイント程度の誤差を見込む。

## 対象論文（本文を集計した 60 本。✓ は精読した 40 本）

| # | 年 | 区分 | 賞 | タイトル | 精読 |
| --- | --- | --- | --- | --- | --- |
| 1 | 2024 | 受賞 | Best Student Paper | [Improved Hardness Results for Learning Intersections of Halfspaces](https://proceedings.mlr.press/v247/tiegel24a.html) | ✓ |
| 2 | 2024 | 受賞 | Best Paper | [Smoothed Analysis for Learning Concepts with Low Intrinsic Dimension](https://proceedings.mlr.press/v247/chandrasekaran24a.html) | ✓ |
| 3 | 2024 | 受賞 | Best Paper | [The Price of Adaptivity in Stochastic Convex Optimization](https://arxiv.org/abs/2402.10898v3) | ✓ |
| 4 | 2024 | 採択 |  | [Adversarially-Robust Inference on Trees via Belief Propagation](https://proceedings.mlr.press/v247/hopkins24a.html) | ✓ |
| 5 | 2024 | 採択 |  | [Convergence of Kinetic Langevin Monte Carlo on Lie groups](https://proceedings.mlr.press/v247/kong24a.html) | ✓ |
| 6 | 2024 | 採択 |  | [Dual VC Dimension Obstructs Sample Compression by Embeddings](https://proceedings.mlr.press/v247/chase24a.html) | ✓ |
| 7 | 2024 | 採択 |  | [Efficiently Learning One-Hidden-Layer ReLU Networks via SchurPolynomials](https://proceedings.mlr.press/v247/diakonikolas24c.html) | ✓ |
| 8 | 2024 | 採択 |  | [Faster Sampling without Isoperimetry via Diffusion-based Monte Carlo](https://proceedings.mlr.press/v247/huang24a.html) | ✓ |
| 9 | 2024 | 採択 |  | [Identification of mixtures of discrete product distributions in near-optimal sample and time complexity](https://proceedings.mlr.press/v247/gordon24a.html) |  |
| 10 | 2024 | 採択 |  | [Learning Intersections of Halfspaces with Distribution Shift: Improved Algorithms and SQ Lower Bounds](https://proceedings.mlr.press/v247/klivans24b.html) |  |
| 11 | 2024 | 採択 |  | [Low-degree phase transitions for detecting a planted clique in sublinear time](https://proceedings.mlr.press/v247/mardia24a.html) | ✓ |
| 12 | 2024 | 採択 |  | [Multiple-output composite quantile regression through an optimal transport lens](https://proceedings.mlr.press/v247/yang24a.html) | ✓ |
| 13 | 2024 | 採択 |  | [Nearly Optimal Regret for Decentralized Online Convex Optimization](https://proceedings.mlr.press/v247/wan24a.html) | ✓ |
| 14 | 2024 | 採択 |  | [Second Order Methods for Bandit Optimization and Control](https://proceedings.mlr.press/v247/suggala24a.html) |  |
| 15 | 2024 | 採択 |  | [Some Constructions of Private, Efficient, and Optimal $K$-Norm and Elliptic Gaussian Noise](https://proceedings.mlr.press/v247/joseph24a.html) |  |
| 16 | 2024 | 採択 |  | [Testable Learning of General Halfspaces with Adversarial Label Noise](https://proceedings.mlr.press/v247/diakonikolas24a.html) | ✓ |
| 17 | 2024 | 採択 |  | [The Best Arm Evades: Near-optimal Multi-pass Streaming Lower Bounds for Pure Exploration in Multi-armed Bandits](https://proceedings.mlr.press/v247/assadi24a.html) |  |
| 18 | 2024 | 採択 |  | [The role of randomness in quantum state certification with unentangled measurements](https://proceedings.mlr.press/v247/liu24a.html) | ✓ |
| 19 | 2024 | 採択 |  | [The sample complexity of multi-distribution learning](https://proceedings.mlr.press/v247/peng24b.html) |  |
| 20 | 2024 | 採択 |  | [Top-$K$ ranking with a monotone adversary](https://proceedings.mlr.press/v247/yang24b.html) | ✓ |
| 21 | 2025 | 受賞 | Best Student Paper (Mark Fulk Award) | [Faster Algorithms for Agnostically Learning Disjunctions and their Implications](https://proceedings.mlr.press/v291/diakonikolas25b.html) | ✓ |
| 22 | 2025 | 受賞 | Best Student Paper | [Solving Convex-Concave Problems with $\mathcal{O}(\epsilon^{-4/7})$ Second-Order Oracle Complexity](https://proceedings.mlr.press/v291/chen25a.html) | ✓ |
| 23 | 2025 | 採択 |  | [Beyond Worst-Case Online Classification: VC-Based Regret Bounds for Relaxed Benchmarks](https://proceedings.mlr.press/v291/montasser25a.html) |  |
| 24 | 2025 | 採択 |  | [Compression Barriers in Autoregressive Transformers](https://proceedings.mlr.press/v291/haris25a.html) | ✓ |
| 25 | 2025 | 採択 |  | [Computing High-dimensional Confidence Sets for Arbitrary Distributions](https://proceedings.mlr.press/v291/gao25b.html) | ✓ |
| 26 | 2025 | 採択 |  | [Detecting Arbitrary Planted Subgraphs in Random Graphs](https://proceedings.mlr.press/v291/elimelech25a.html) | ✓ |
| 27 | 2025 | 採択 |  | [Exploring Facets of Language Generation in the Limit](https://proceedings.mlr.press/v291/charikar25a.html) | ✓ |
| 28 | 2025 | 採択 |  | [Improved Margin Generalization Bounds for Voting Classifiers](https://proceedings.mlr.press/v291/hogsgaard-moller25a.html) | ✓ |
| 29 | 2025 | 採択 |  | [Learning Mixtures of Gaussians Using Diffusion Models](https://proceedings.mlr.press/v291/gatmiry25b.html) | ✓ |
| 30 | 2025 | 採択 |  | [Logarithmic regret of exploration in average reward Markov decision processes](https://proceedings.mlr.press/v291/boone25a.html) |  |
| 31 | 2025 | 採択 |  | [Lower Bounds for Private Estimation of Gaussian Covariance Matrices under All Reasonable Parameter Regimes](https://proceedings.mlr.press/v291/portella25a.html) | ✓ |
| 32 | 2025 | 採択 |  | [Mean-field analysis of polynomial-width two-layer neural network beyond finite time horizon](https://proceedings.mlr.press/v291/glasgow25a.html) |  |
| 33 | 2025 | 採択 |  | [Metric Clustering and Graph Optimization Problems using Weak Comparison Oracles](https://proceedings.mlr.press/v291/raychaudhury25a.html) |  |
| 34 | 2025 | 採択 |  | [New Lower Bounds for Non-Convex Stochastic Optimization through Divergence Decomposition](https://proceedings.mlr.press/v291/saad25a.html) | ✓ |
| 35 | 2025 | 採択 |  | [Online Convex Optimization with a Separation Oracle](https://proceedings.mlr.press/v291/mhammedi25a.html) | ✓ |
| 36 | 2025 | 採択 |  | [Optimal Online Bookmaking for Any Number of Outcomes](https://proceedings.mlr.press/v291/tal25a.html) | ✓ |
| 37 | 2025 | 採択 |  | [Optimization, Isoperimetric Inequalities, and Sampling via Lyapunov Potentials](https://proceedings.mlr.press/v291/chen25g.html) |  |
| 38 | 2025 | 採択 |  | [Testing Juntas and Junta Subclasses with Relative Error](https://proceedings.mlr.press/v291/chen25h.html) |  |
| 39 | 2025 | 採択 |  | [The Adaptive Complexity of Finding a Stationary Point](https://proceedings.mlr.press/v291/huanjian25a.html) |  |
| 40 | 2025 | 採択 |  | [Thompson Sampling for Bandit Convex Optimisation](https://proceedings.mlr.press/v291/bakhtiari25a.html) | ✓ |
| 41 | 2026 | 受賞 | Best Student Paper (Mark Fulk Award) | [Minimax Limits of $k$-Fold Cross-Validation via Majority](https://proceedings.mlr.press/v336/nachum26a.html) | ✓ |
| 42 | 2026 | 受賞 | Best Paper | [Optimal Reconstruction from Linear Queries](https://proceedings.mlr.press/v336/filmus26a.html) | ✓ |
| 43 | 2026 | 採択 |  | [A Perfectly Truthful Calibration Measure](https://proceedings.mlr.press/v336/hartline26a.html) |  |
| 44 | 2026 | 採択 |  | [Adaptive Matrix Online Learning through Smoothing with Guarantees for Nonsmooth Nonconvex Optimization](https://proceedings.mlr.press/v336/jiang26a.html) | ✓ |
| 45 | 2026 | 採択 |  | [Eigen-Spike Emergence and Quadratic Equivalents for Conjugate Kernels on Nonlinearly Separable Data](https://proceedings.mlr.press/v336/cranston26a.html) | ✓ |
| 46 | 2026 | 採択 |  | [Estimating Ising Models in Total Variation Distance](https://proceedings.mlr.press/v336/daskalakis26a.html) | ✓ |
| 47 | 2026 | 採択 |  | [Fast, Parallel, Query-Efficient Binary Classification](https://proceedings.mlr.press/v336/karmarkar26a.html) | ✓ |
| 48 | 2026 | 採択 |  | [High Probability Convergence Guarantees of Stochastic Gradient Descent Ascent in Structured Nonconvex Min-Max Games](https://proceedings.mlr.press/v336/ha26a.html) | ✓ |
| 49 | 2026 | 採択 |  | [Learning Conditional Averages](https://proceedings.mlr.press/v336/bressan26a.html) | ✓ |
| 50 | 2026 | 採択 |  | [Learning depth-3 circuits via quantum agnostic boosting](https://proceedings.mlr.press/v336/arunachalam26a.html) |  |
| 51 | 2026 | 採択 |  | [Learning with Simulators: No Regret in a Computationally Bounded World](https://proceedings.mlr.press/v336/voitovych26a.html) |  |
| 52 | 2026 | 採択 |  | [Limitations of SGD for Multi-Index Models Beyond Statistical Queries](https://proceedings.mlr.press/v336/barzilai26a.html) | ✓ |
| 53 | 2026 | 採択 |  | [Near-Optimal Regret for Distributed Adversarial Bandits: A Black-Box Approach](https://proceedings.mlr.press/v336/qiu26a.html) |  |
| 54 | 2026 | 採択 |  | [Nearly Linear-Time User-Level DP-SCO with Optimal Rates](https://proceedings.mlr.press/v336/ghazi26a.html) | ✓ |
| 55 | 2026 | 採択 |  | [On the Asymptotics of Self-Supervised Pre-training: Two-Stage M-Estimation and Representation Symmetry](https://proceedings.mlr.press/v336/tinati26a.html) |  |
| 56 | 2026 | 採択 |  | [Overlap Analysis of the Shortest Path Problem: Local Search, Landscapes, and Franz-Parisi Potential](https://proceedings.mlr.press/v336/koehler26a.html) | ✓ |
| 57 | 2026 | 採択 |  | [Second-Order Bounds for $[0,1]$-Valued Regression via Betting Loss](https://proceedings.mlr.press/v336/li26a.html) |  |
| 58 | 2026 | 採択 |  | [The Median is Easier than it Looks: Approximation with a Constant-Depth, Linear-Width ReLU Network](https://proceedings.mlr.press/v336/dutta26a.html) | ✓ |
| 59 | 2026 | 採択 |  | [Tight list replicability bounds via a novel sphere covering theorem](https://proceedings.mlr.press/v336/blondal26a.html) | ✓ |
| 60 | 2026 | 採択 |  | [Tight Sample Complexity of Transformers](https://proceedings.mlr.press/v336/yang26a.html) |  |
