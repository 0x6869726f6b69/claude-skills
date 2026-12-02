# AISTATS コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字がどこから来たかと、読むときの注意をまとめる。作成日は 2026-12-02。

## 出典

- **最高評価の区分**：採択論文はすべて Poster で、一部が Oral（口頭発表）に選ばれる。区分は virtual.aistats.org の miniconf JSON（`aistats-<年>-orals-posters.json` の `decision` と、Oral の発表枠）から取った。
  - 2024 年：Oral 40 本。2025 年：Oral 37 本。2026 年：Oral 8 本（8 つの Oral セッションに 1 本ずつ。2026 年は Oral を大きく絞った）。
  - 2026 年の JSON では、Oral の 2 本が先に Poster の枠で載っているので、Oral の発表枠で区分を決める（`oral_event`）。
- **論文賞**：公式の発表から `scripts/corpus.py` の `marks` の `titles` に書き写した。
  - 2024 年：Best Paper は無く、Oral の中から学生の論文 7 本を "Outstanding Student Paper Highlights" に選んだ（aistats.org の Awards のページ）。
  - 2025 年：Best Paper 1 本と Best Student Paper 1 本（aistats.org の Awards のページ。どちらも Oral）。
  - 2026 年：Best Paper 1 本と Best Student Paper 1 本（virtual.aistats.org の Awards のページに 2 本が載り、どちらの賞かは受賞者の大学の発表〔UC Irvine、UBC〕から取った。2 本とも Oral の一覧には無い）。
  - Test of Time Award は 10 年前の論文が対象なので入れていない。
- **名簿と本文**：PMLR の巻（AISTATS 2024 は v238、2025 は v258、2026 は v300。オープンアクセス）。miniconf の論文を PMLR の巻のタイトルと照合して PDF を取った（LaTeX の命令の表記の揺れ〔`$\mu$P` と `$μ$P`〕は照合で無視する）。照合できなかった論文は Poster だけ（2024 年 8 本、2025 年 3 本、2026 年 26 本）で、受賞と Oral はすべて照合できた。
- **要旨**：miniconf JSON の要旨で、最高評価（受賞と Oral）85 本とそれ以外 1,061 本を比べた（`abstracts`）。2026 年の JSON には Poster の要旨が無いので、比較は主に 2024・2025 年。
- **形式の規定**（2026-12-02 確認）：AISTATS 2027 の Call for Papers と Submission FAQ（virtual.aistats.org）。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 86（受賞 11 + Oral 75） | 受賞と Oral の全部 87 本（ユーザーが約 0.24 GB の 87 本を選んだ）から、PDF の 5–8 ページが画像で文字の無い 1 本（Reparameterized Variational Rejection Sampling。実験と結論が読めない）を除いた。`scripts/corpus.py stats` / `families` |
| 精読 | 40（受賞 11 + Oral 29） | 精読エージェント 5 体が 8 本ずつ読んだ。受賞は全部、Oral は seed 0 で 2024 年 10 本、2025 年 13 本、2026 年 6 本を選んだ（統計から除いた 1 本は、読めた 1–6 節だけを精読した）。各エージェントには担当の論文をファイル名で渡し、受賞を 2–3 本ずつ混ぜた。依頼文は `references/analyst_brief.md` を元に AISTATS 用の観点（統計と ML の両方の読者、理論と実験の配分、2027 年の AI の規定）を足したもの |
| 要旨の比較 | 最高評価 85 / それ以外 1,061 | `scripts/corpus.py abstracts` |
| ほかの学会との比較 | 15 学会のプロファイル | それぞれの `stats.json` の値 |

- **抽出**：AISTATS の 2 段組の PDF。References（"Bibliography" と書く論文もある）で止めるので、付録（証明の大半、追加実験、チェックリスト）は入らない。PDF はテキスト化と確認が済んだ後に消した。
- **見出しの誤認の対策**（AISTATS で足した）：序論の番号つきの箇条書きの項目（"2 Negative feedback. The user …"、"3 Empirical Validation (Section 5): We conduct …"）が節の見出しと誤認されたので、`pdf_to_struct` に次を足した：文が続く見出し・ハイフンで切れた見出し・談話の副詞で始まる見出しを退ける。節の見出しを大文字で書く論文で大文字でない見出しが混じったら、それを退けて読み直し、同じ番号の大文字の見出しが現れたときだけ採る。12 本を取り直した。
- **数式は崩れている**：PDF の抽出では記号・添字が欠ける。文長や語の数には数式の断片が混じるので、手法の節の数字は割り引いて読む。
- 番号の引用（`[12]`）の割合は、区間（`[0, 1]`）も数えてしまうので当てにならない。

## 限界

- **相関であって因果ではない**。
- 受賞は 11 本で、そのうち 7 本は 2024 年の学生論文。受賞と Oral の差は傾向として読む。
- 2026 年は Oral が 8 本と少ないので、年ごとの比較は 2024・2025 年が中心。
- 本文は 86 本。割合には ±5–10 ポイント程度の誤差を見込む。
- 見出しの抽出が一部崩れた論文がある（節の番号が 1 つ抜けた論文など）。節の配分の数字は目安。
- AI Use Statement は 2027 年からの規定なので、コーパスには例が無い（0 本）。型は Call for Papers の説明から作った。

## 対象論文（87 本。統計は 86 本。✓ は精読した 40 本）

| # | 年 | 区分 | 賞 | タイトル | 精読 |
| --- | --- | --- | --- | --- | --- |
| 1 | 2024 | 受賞 | Outstanding Student Paper Highlight | [Deep Classifier Mimicry without Data Access](https://proceedings.mlr.press/v238/braun24b.html) | ✓ |
| 2 | 2024 | 受賞 | Outstanding Student Paper Highlight | [End-to-end Feature Selection Approach for Learning Skinny Trees](https://proceedings.mlr.press/v238/ibrahim24a.html) | ✓ |
| 3 | 2024 | 受賞 | Outstanding Student Paper Highlight | [Functional Flow Matching](https://proceedings.mlr.press/v238/kerrigan24a.html) | ✓ |
| 4 | 2024 | 受賞 | Outstanding Student Paper Highlight | [Learning to Defer to a Population: A Meta-Learning Approach](https://proceedings.mlr.press/v238/tailor24a.html) | ✓ |
| 5 | 2024 | 受賞 | Outstanding Student Paper Highlight | [Learning-Based Algorithms for Graph Searching Problems](https://proceedings.mlr.press/v238/depavia24a.html) | ✓ |
| 6 | 2024 | 受賞 | Outstanding Student Paper Highlight | [Mixed Models with Multiple Instance Learning](https://proceedings.mlr.press/v238/engelmann24a.html) | ✓ |
| 7 | 2024 | 受賞 | Outstanding Student Paper Highlight | [Online Learning of Decision Trees with Thompson Sampling](https://proceedings.mlr.press/v238/chaouki24a.html) | ✓ |
| 8 | 2024 | Oral |  | [Absence of spurious solutions far from ground truth: A low-rank analysis with high-order losses](https://proceedings.mlr.press/v238/ma24a.html) |  |
| 9 | 2024 | Oral |  | [An Impossibility Theorem for Node Embedding](https://proceedings.mlr.press/v238/mitchell-roddenberry24a.html) | ✓ |
| 10 | 2024 | Oral |  | [Approximate Leave-one-out Cross Validation for Regression with $\ell_1$ Regularizers](https://proceedings.mlr.press/v238/auddy24a.html) |  |
| 11 | 2024 | Oral |  | [Best-of-Both-Worlds Algorithms for Linear Contextual Bandits](https://proceedings.mlr.press/v238/kuroki24a.html) |  |
| 12 | 2024 | Oral |  | [Causal Modeling with Stationary Diffusions](https://proceedings.mlr.press/v238/lorch24a.html) | ✓ |
| 13 | 2024 | Oral |  | [Conformal Contextual Robust Optimization](https://proceedings.mlr.press/v238/patel24a.html) |  |
| 14 | 2024 | Oral |  | [Efficient Data Shapley for Weighted Nearest Neighbor Algorithms](https://proceedings.mlr.press/v238/wang24e.html) |  |
| 15 | 2024 | Oral |  | [Equivariant bootstrapping for uncertainty quantification in imaging inverse problems](https://proceedings.mlr.press/v238/pereyra24a.html) |  |
| 16 | 2024 | Oral |  | [Exploration via linearly perturbed loss minimisation](https://proceedings.mlr.press/v238/janz24a.html) | ✓ |
| 17 | 2024 | Oral |  | [Failures and Successes of Cross-Validation for Early-Stopped Gradient Descent](https://proceedings.mlr.press/v238/patil24a.html) |  |
| 18 | 2024 | Oral |  | [General Identifiability and Achievability for Causal Representation Learning](https://proceedings.mlr.press/v238/varici24a.html) | ✓ |
| 19 | 2024 | Oral |  | [Generative Flow Networks as Entropy-Regularized RL](https://proceedings.mlr.press/v238/tiapkin24a.html) | ✓ |
| 20 | 2024 | Oral |  | [Graph Partitioning with a Move Budget](https://proceedings.mlr.press/v238/dalirrooyfard24a.html) |  |
| 21 | 2024 | Oral |  | [Intrinsic Gaussian Vector Fields on Manifolds](https://proceedings.mlr.press/v238/robert-nicoud24a.html) |  |
| 22 | 2024 | Oral |  | [Is this model reliable for everyone? Testing for strong calibration](https://proceedings.mlr.press/v238/feng24a.html) |  |
| 23 | 2024 | Oral |  | [Joint Selection: Adaptively Incorporating Public Information for Private Synthetic Data](https://proceedings.mlr.press/v238/fuentes24a.html) |  |
| 24 | 2024 | Oral |  | [Membership Testing in Markov Equivalence Classes via Independence Queries](https://proceedings.mlr.press/v238/zhang24k.html) |  |
| 25 | 2024 | Oral |  | [Mind the GAP: Improving Robustness to Subpopulation Shifts with Group-Aware Priors](https://proceedings.mlr.press/v238/rudner24a.html) |  |
| 26 | 2024 | Oral |  | [Model-based Policy Optimization under Approximate Bayesian Inference](https://proceedings.mlr.press/v238/wang24g.html) |  |
| 27 | 2024 | Oral |  | [Multi-Resolution Active Learning of Fourier Neural Operators](https://proceedings.mlr.press/v238/li24k.html) |  |
| 28 | 2024 | Oral |  | [Near-Optimal Policy Optimization for Correlated Equilibrium in General-Sum Markov Games](https://proceedings.mlr.press/v238/cai24a.html) | ✓ |
| 29 | 2024 | Oral |  | [Neural McKean-Vlasov Processes: Distributional Dependence in Diffusion Processes](https://proceedings.mlr.press/v238/yang24a.html) |  |
| 30 | 2024 | Oral |  | [On Counterfactual Metrics for Social Welfare: Incentives, Ranking, and Information Asymmetry](https://proceedings.mlr.press/v238/wang24b.html) | ✓ |
| 31 | 2024 | Oral |  | [On the Misspecification of Linear Assumptions in Synthetic Controls](https://proceedings.mlr.press/v238/nazaret24a.html) |  |
| 32 | 2024 | Oral |  | [Policy Learning for Localized Interventions from Observational Data](https://proceedings.mlr.press/v238/marmarelis24a.html) |  |
| 33 | 2024 | Oral |  | [Positivity-free Policy Learning with Observational Data](https://proceedings.mlr.press/v238/zhao24a.html) |  |
| 34 | 2024 | Oral |  | [Probabilistic Modeling for Sequences of Sets in Continuous-Time](https://proceedings.mlr.press/v238/chang24a.html) |  |
| 35 | 2024 | Oral |  | [Reparameterized Variational Rejection Sampling（統計から除外：PDF の 5–8 ページが画像）](https://proceedings.mlr.press/v238/jankowiak24a.html) | ✓（1–6 節） |
| 36 | 2024 | Oral |  | [Robust Approximate Sampling via Stochastic Gradient Barker Dynamics](https://proceedings.mlr.press/v238/mauri24a.html) | ✓ |
| 37 | 2024 | Oral |  | [Stochastic Methods in Variational Inequalities: Ergodicity, Bias and Refinements](https://proceedings.mlr.press/v238/vasileios-vlatakis-gkaragkounis24a.html) | ✓ |
| 38 | 2024 | Oral |  | [Testing exchangeability by pairwise betting](https://proceedings.mlr.press/v238/saha24b.html) |  |
| 39 | 2024 | Oral |  | [The sample complexity of ERMs in stochastic convex optimization](https://proceedings.mlr.press/v238/carmon24a.html) |  |
| 40 | 2024 | Oral |  | [Transductive conformal inference with adaptive scores](https://proceedings.mlr.press/v238/gazin24a.html) |  |
| 41 | 2025 | 受賞 | Best Student Paper | [Pick-to-Learn and Self-Certified Gaussian Process Approximations](https://proceedings.mlr.press/v258/marks25a.html) | ✓ |
| 42 | 2025 | 受賞 | Best Paper | [Variational Inference in Location-Scale Families: Exact Recovery of the Mean and Correlation Matrix](https://proceedings.mlr.press/v258/margossian25a.html) | ✓ |
| 43 | 2025 | Oral |  | [A Novel Convex Gaussian Min Max Theorem for Repeated Features](https://proceedings.mlr.press/v258/bosch25a.html) | ✓ |
| 44 | 2025 | Oral |  | [A Random Matrix Theory Perspective on the Spectrum of Learned Features and Asymptotic Generalization Capabilities](https://proceedings.mlr.press/v258/dandi25a.html) |  |
| 45 | 2025 | Oral |  | [A Robust Kernel Statistical Test of Invariance: Detecting Subtle Asymmetries](https://proceedings.mlr.press/v258/soleymani25a.html) |  |
| 46 | 2025 | Oral |  | [Additive Model Boosting: New Insights and Path(ologie)s](https://proceedings.mlr.press/v258/schulte25a.html) | ✓ |
| 47 | 2025 | Oral |  | [Almost linear time differentially private release of synthetic graphs](https://proceedings.mlr.press/v258/zou25a.html) | ✓ |
| 48 | 2025 | Oral |  | [Balls-and-Bins Sampling for DP-SGD](https://proceedings.mlr.press/v258/chua25a.html) |  |
| 49 | 2025 | Oral |  | [Causal discovery in mixed additive noise models](https://proceedings.mlr.press/v258/yao25a.html) |  |
| 50 | 2025 | Oral |  | [Certifiably Quantisation-Robust training and inference of Neural Networks](https://proceedings.mlr.press/v258/dang25a.html) | ✓ |
| 51 | 2025 | Oral |  | [Corruption Robust Offline Reinforcement Learning with Human Feedback](https://proceedings.mlr.press/v258/mandal25b.html) |  |
| 52 | 2025 | Oral |  | [Cubic regularized subspace Newton for non-convex optimization](https://proceedings.mlr.press/v258/zhao25a.html) |  |
| 53 | 2025 | Oral |  | [Distributional Counterfactual Explanations With Optimal Transport](https://proceedings.mlr.press/v258/you25a.html) | ✓ |
| 54 | 2025 | Oral |  | [Entropic Matching for Expectation Propagation of Markov Jump Processes](https://proceedings.mlr.press/v258/eich25a.html) | ✓ |
| 55 | 2025 | Oral |  | [Hybrid Transfer Reinforcement Learning: Provable Sample Efficiency from Shifted-Dynamics Data](https://proceedings.mlr.press/v258/qu25a.html) | ✓ |
| 56 | 2025 | Oral |  | [Implicit Diffusion: Efficient optimization through stochastic sampling](https://proceedings.mlr.press/v258/marion25a.html) | ✓ |
| 57 | 2025 | Oral |  | [Importance-weighted Positive-unlabeled Learning for Distribution Shift Adaptation](https://proceedings.mlr.press/v258/kumagai25a.html) |  |
| 58 | 2025 | Oral |  | [Information Transfer Across Clinical Tasks via Adaptive Parameter Optimisation](https://proceedings.mlr.press/v258/thakur25b.html) |  |
| 59 | 2025 | Oral |  | [Learning from biased positive-unlabeled data via threshold calibration](https://proceedings.mlr.press/v258/teisseyre25a.html) |  |
| 60 | 2025 | Oral |  | [Learning Graph Node Embeddings by Smooth Pair Sampling](https://proceedings.mlr.press/v258/kutzkov25a.html) | ✓ |
| 61 | 2025 | Oral |  | [Loss Gradient Gaussian Width based Generalization and Optimization Guarantees](https://proceedings.mlr.press/v258/banerjee25b.html) |  |
| 62 | 2025 | Oral |  | [Multi-marginal Schrödinger Bridges with Iterative Reference Refinement](https://proceedings.mlr.press/v258/shen25b.html) | ✓ |
| 63 | 2025 | Oral |  | [Near-Optimal Algorithm for Non-Stationary Kernelized Bandits](https://proceedings.mlr.press/v258/iwazaki25a.html) |  |
| 64 | 2025 | Oral |  | [On Distributional Discrepancy for Experimental Design with General Assignment Probabilities](https://proceedings.mlr.press/v258/rao25a.html) |  |
| 65 | 2025 | Oral |  | [posteriordb: Testing, Benchmarking and Developing Bayesian Inference Algorithms](https://proceedings.mlr.press/v258/magnusson25a.html) |  |
| 66 | 2025 | Oral |  | [Pure Exploration with Feedback Graphs](https://proceedings.mlr.press/v258/russo25a.html) |  |
| 67 | 2025 | Oral |  | [Restructuring Tractable Probabilistic Circuits](https://proceedings.mlr.press/v258/zhang25f.html) | ✓ |
| 68 | 2025 | Oral |  | [Robust Kernel Hypothesis Testing under Data Corruption](https://proceedings.mlr.press/v258/schrab25a.html) |  |
| 69 | 2025 | Oral |  | [ScoreFusion: Fusing Score-based Generative Models via Kullback–Leibler Barycenters](https://proceedings.mlr.press/v258/liu25j.html) |  |
| 70 | 2025 | Oral |  | [Some Targets Are Harder to Identify than Others: Quantifying the Target-dependent Membership Leakage](https://proceedings.mlr.press/v258/azize25a.html) |  |
| 71 | 2025 | Oral |  | [Statistical Learning of Distributionally Robust Stochastic Control in Continuous State Spaces](https://proceedings.mlr.press/v258/wang25h.html) |  |
| 72 | 2025 | Oral |  | [Symmetry-Based Structured Matrices for Efficient Approximately Equivariant Networks](https://proceedings.mlr.press/v258/samudre25a.html) | ✓ |
| 73 | 2025 | Oral |  | [The Pivoting Framework: Frank-Wolfe Algorithms with Active Set Size Control](https://proceedings.mlr.press/v258/besancon25a.html) | ✓ |
| 74 | 2025 | Oral |  | [The Sample Complexity of Stackelberg Games](https://proceedings.mlr.press/v258/bacchiocchi25a.html) |  |
| 75 | 2025 | Oral |  | [Unbiased and Sign Compression in Distributed Learning: Comparing Noise Resilience via SDEs](https://proceedings.mlr.press/v258/compagnoni25a.html) |  |
| 76 | 2025 | Oral |  | [Variation Due to Regularization Tractably Recovers Bayesian Deep Learning Uncertainty](https://proceedings.mlr.press/v258/mcinerney25a.html) |  |
| 77 | 2025 | Oral |  | [What Ails Generative Structure-based Drug Design: Expressivity is Too Little or Too Much?](https://proceedings.mlr.press/v258/karczewski25a.html) |  |
| 78 | 2026 | 受賞 | Best Paper | [EventFlow: Forecasting Temporal Point Processes with Flow Matching](https://proceedings.mlr.press/v300/kerrigan26a.html) | ✓ |
| 79 | 2026 | 受賞 | Best Student Paper | [We Still Don’t Understand High-Dimensional Bayesian Optimization](https://proceedings.mlr.press/v300/doumont26a.html) | ✓ |
| 80 | 2026 | Oral |  | [A Proof of Learning Rate Transfer under $\mu$P](https://proceedings.mlr.press/v300/hayou26a.html) |  |
| 81 | 2026 | Oral |  | [Beyond Real Data: Synthetic Data through the Lens of Regularization](https://proceedings.mlr.press/v300/shidani26a.html) | ✓ |
| 82 | 2026 | Oral |  | [Complexity-Aware Deep Symbolic Regression with Robust Risk-Seeking Policy Gradients](https://proceedings.mlr.press/v300/bastiani26a.html) | ✓ |
| 83 | 2026 | Oral |  | [Creator Incentives in Recommender Systems: A Cooperative Game-Theoretic Approach for Stable and Fair Collaboration in Multi-Agent Bandits](https://proceedings.mlr.press/v300/k26a.html) |  |
| 84 | 2026 | Oral |  | [Gaussian Equivalence for Self-Attention: Asymptotic Spectral Analysis of Attention Matrix](https://proceedings.mlr.press/v300/hayase26a.html) | ✓ |
| 85 | 2026 | Oral |  | [Orthogonal Representation Learning for Estimating Causal Quantities](https://proceedings.mlr.press/v300/melnychuk26a.html) | ✓ |
| 86 | 2026 | Oral |  | [Panprediction: Optimal Predictions for Any Downstream Task and Loss](https://proceedings.mlr.press/v300/balakrishnan26a.html) | ✓ |
| 87 | 2026 | Oral |  | [Rethinking Probabilistic Circuit Parameter Learning](https://proceedings.mlr.press/v300/liu26c.html) | ✓ |
