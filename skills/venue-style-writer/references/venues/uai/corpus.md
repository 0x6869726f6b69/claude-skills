# UAI コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字がどこから来たかと、読むときの注意をまとめる。作成日は 2026-12-02。

## 出典

- **最高評価の区分**：UAI の採択論文はすべて Spotlight と Poster で発表し、選ばれた論文だけが Oral（長い発表）になる。miniconf のデータが無いので、Oral は公式の Schedule のページの Oral Session の枠から取った（`scripts/corpus.py` の `marks`）。
  - 2024 年：Oral 27 本（6 セッション）。Schedule の Spotlight の枠も同じ形のリンクを持つので、Oral Session の表だけから拾う（`marks` の `block`。UAI で足した）。
  - 2025 年：Oral 19 本（6 セッション。OpenReview へのリンクと番号の形）。
  - 2026 年：Oral 24 本（6 セッション。オンラインの動画で発表した Oral を含む）。
- **論文賞**：公式の発表から `marks` の `titles` に書き写した。
  - 2024 年：Outstanding Paper Award と Outstanding Student Paper Award（Outstanding Papers のページ）。Outstanding Paper の 1 本は Oral の一覧に無い。
  - 2025 年：Best Paper Award、Best Student Paper Award、Best Student Paper Runner-up Award（Best Papers のページ。3 本とも Oral）。
  - 2026 年：Best Paper Award、Best Paper Award - Runner-up、Best Paper Award - Honorable Mention（Schedule の印。2026-12-02 の時点で受賞のページは無い。3 本とも Oral）。
- **名簿と本文**：PMLR の巻（UAI 2024 は v244、2025 は v286、2026 は v337。オープンアクセス）。`load_pmlr_volume` が巻のページを名簿にした（2024 年 201 本、2025 年 229 本、2026 年 330 本）。受賞と Oral はすべて照合できた。
- **要旨**：PMLR の巻のページに要旨が無いので、公式の Accepted Papers のページの (タイトル, 要旨) で補った（`abstracts_page`。UAI で足した）。最高評価 71 本とそれ以外の採択 687 本を比べた（`abstracts`）。
- **形式の規定**（2026-12-02 確認）：UAI 2026 の Call for Papers、Submission Instructions、Camera-ready Instructions。UAI 2027 のサイトと Call for Papers は 2026-12-02 の時点で未公開。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 71（受賞 8 + Oral 63） | 受賞と Oral を全部。ユーザーが 71 本（約 0.23 GB）を選んだ。`scripts/corpus.py stats` / `families` |
| 精読 | 40（受賞 8 + Oral 32） | 精読エージェント 5 体が 8 本ずつ読んだ。受賞は全部、Oral は seed 0 で 2024 年 13 本、2025 年 8 本、2026 年 11 本を選んだ。各エージェントには担当の論文をファイル名で渡し、受賞を 1–2 本ずつ混ぜた。依頼文は `references/analyst_brief.md` を元に UAI 用の観点（不確実性の扱い方の書き方、確率モデル・因果・推論の論文の型、本文に証明か概略を置く規定）を足したもの |
| 要旨の比較 | 最高評価 71 / それ以外 687 | `scripts/corpus.py abstracts` |
| ほかの学会との比較 | 16 学会のプロファイル | それぞれの `stats.json` の値 |

- **抽出**：UAI の書式の PDF。References で止めるので、付録（証明の大半、追加実験）は入らない。PDF はテキスト化と確認が済んだ後に消した。AISTATS で足した見出しの規則のおかげで、見出しの誤認は見つからなかった（長い見出しの 1 本だけが点検で引っかかったが、本物の見出しだった）。
- **数式は崩れている**：PDF の抽出では記号・添字が欠ける。文長や語の数には数式の断片が混じるので、手法の節の数字は割り引いて読む。
- **引用の形**：UAI のテンプレートは natbib の著者・年を角括弧で出す（`\citep{}` → [Smith et al., 2020]、`\citet{}` → Smith et al. [2020]）。丸括弧の (Smith et al., 2020) は 8% の論文だけ。

## 限界

- **相関であって因果ではない**。
- 受賞は 8 本。受賞と Oral の差は傾向として読む。
- 本文は 71 本。割合には ±6–11 ポイント程度の誤差を見込む。
- UAI 2027 の規定は未公開。2026 年の規定を目安にしている。

## 対象論文（本文を集計した 71 本。✓ は精読した 40 本）

| # | 年 | 区分 | 賞 | タイトル | 精読 |
| --- | --- | --- | --- | --- | --- |
| 1 | 2024 | 受賞 | Outstanding Paper Award | [Approximate Bayesian Computation with Path Signatures](https://proceedings.mlr.press/v244/dyer24a.html) | ✓ |
| 2 | 2024 | 受賞 | Outstanding Student Paper Award | [Learning Accurate and Interpretable Decision Trees](https://proceedings.mlr.press/v244/balcan24a.html) | ✓ |
| 3 | 2024 | Oral |  | [A General Identification Algorithm For Data Fusion Problems Under Systematic Selection](https://proceedings.mlr.press/v244/lee24b.html) | ✓ |
| 4 | 2024 | Oral |  | [A Graph Theoretic Approach for Preference Learning with Feature Information](https://proceedings.mlr.press/v244/saha24a.html) |  |
| 5 | 2024 | Oral |  | [Bayesian Active Learning in the Presence of Nuisance Parameters](https://proceedings.mlr.press/v244/sloman24a.html) | ✓ |
| 6 | 2024 | Oral |  | [Causally Abstracted Multi-armed Bandits](https://proceedings.mlr.press/v244/zennaro24a.html) | ✓ |
| 7 | 2024 | Oral |  | [Characterising Interventions in Causal Games](https://proceedings.mlr.press/v244/mishra24a.html) | ✓ |
| 8 | 2024 | Oral |  | [Cost-Sensitive Uncertainty-Based Failure Recognition for Object Detection](https://proceedings.mlr.press/v244/kassem-sbeyti24a.html) |  |
| 9 | 2024 | Oral |  | [Efficient Monte Carlo Tree Search via On-the-Fly State-Conditioned Action Abstraction](https://proceedings.mlr.press/v244/kwak24a.html) | ✓ |
| 10 | 2024 | Oral |  | [Functional Wasserstein Bridge Inference for Bayesian Deep Learning](https://proceedings.mlr.press/v244/wu24a.html) |  |
| 11 | 2024 | Oral |  | [Generalized Expected Utility as a Universal Decision Rule – A Step Forward](https://proceedings.mlr.press/v244/fargier24a.html) | ✓ |
| 12 | 2024 | Oral |  | [Group Fairness in Predict-Then-Optimize Settings for Restless Bandits](https://proceedings.mlr.press/v244/verma24a.html) |  |
| 13 | 2024 | Oral |  | [Identification and Estimation of Conditional Average Partial Causal Effects via Instrumental Variable](https://proceedings.mlr.press/v244/kawakami24b.html) | ✓ |
| 14 | 2024 | Oral |  | [Inference for Optimal Linear Treatment Regimes in Personalized Decision-making](https://proceedings.mlr.press/v244/cheng24b.html) |  |
| 15 | 2024 | Oral |  | [Inference in Probabilistic Answer Set Programs with Imprecise Probabilities via Optimization](https://proceedings.mlr.press/v244/azzolini24a.html) | ✓ |
| 16 | 2024 | Oral |  | [Normalizing Flows for Conformal Regression](https://proceedings.mlr.press/v244/colombo24a.html) |  |
| 17 | 2024 | Oral |  | [On the Capacitated Facility Location Problem with Scarce Resources](https://proceedings.mlr.press/v244/auricchio24a.html) |  |
| 18 | 2024 | Oral |  | [Optimistic Regret Bounds for Online Learning in Adversarial Markov Decision Processes](https://proceedings.mlr.press/v244/moon24a.html) | ✓ |
| 19 | 2024 | Oral |  | [Pix2Code: Learning to Compose Neural Visual Concepts as Programs](https://proceedings.mlr.press/v244/wust24a.html) |  |
| 20 | 2024 | Oral |  | [Polynomial Semantics of Tractable Probabilistic Circuits](https://proceedings.mlr.press/v244/broadrick24a.html) | ✓ |
| 21 | 2024 | Oral |  | [Recursively-Constrained Partially Observable Markov Decision Processes](https://proceedings.mlr.press/v244/ho24a.html) | ✓ |
| 22 | 2024 | Oral |  | [Reflected Schrödinger Bridge for Constrained Generative Modeling](https://proceedings.mlr.press/v244/deng24b.html) |  |
| 23 | 2024 | Oral |  | [Statistical and Causal Robustness for Causal Null Hypothesis Tests](https://proceedings.mlr.press/v244/yang24b.html) | ✓ |
| 24 | 2024 | Oral |  | [Support Recovery in Sparse PCA with General Missing Data](https://proceedings.mlr.press/v244/lee24a.html) |  |
| 25 | 2024 | Oral |  | [Targeted Reduction of Causal Models](https://proceedings.mlr.press/v244/kekic24a.html) | ✓ |
| 26 | 2024 | Oral |  | [Towards Bounding Causal Effects under Markov Equivalence](https://proceedings.mlr.press/v244/bellot24a.html) |  |
| 27 | 2024 | Oral |  | [Towards Minimax Optimality of Model-based Robust Reinforcement Learning](https://proceedings.mlr.press/v244/clavier24a.html) |  |
| 28 | 2024 | Oral |  | [Understanding Pathologies of Deep Heteroskedastic Regression](https://proceedings.mlr.press/v244/wong-toi24a.html) |  |
| 29 | 2025 | 受賞 | Best Student Paper Runner-up Award | [A Probabilistic Neuro-symbolic Layer for Algebraic Constraint Satisfaction](https://proceedings.mlr.press/v286/kurscheidt25a.html) | ✓ |
| 30 | 2025 | 受賞 | Best Paper Award | [Probabilistic Explanations for Regression Models](https://proceedings.mlr.press/v286/koriche25a.html) | ✓ |
| 31 | 2025 | 受賞 | Best Student Paper Award | [Proximal Interacting Particle Langevin Algorithms](https://proceedings.mlr.press/v286/encinar25a.html) | ✓ |
| 32 | 2025 | Oral |  | [$σ$-Maximal Ancestral Graphs](https://proceedings.mlr.press/v286/yao25a.html) | ✓ |
| 33 | 2025 | Oral |  | [A Trajectory-Based Bayesian Approach to Multi-Objective Hyperparameter Optimization with Epoch-Aware Trade-Offs](https://proceedings.mlr.press/v286/wang25a.html) |  |
| 34 | 2025 | Oral |  | [Aggregating Data for Optimal Learning](https://proceedings.mlr.press/v286/agarwal25a.html) |  |
| 35 | 2025 | Oral |  | [Correlated Quantization for Faster Nonconvex Distributed Optimization](https://proceedings.mlr.press/v286/panferov25a.html) | ✓ |
| 36 | 2025 | Oral |  | [Distributionally and Adversarially Robust Logistic Regression via Intersecting Wasserstein Balls](https://proceedings.mlr.press/v286/selvi25a.html) |  |
| 37 | 2025 | Oral |  | [Enumerating Optimal Cost-Constrained Adjustment Sets](https://proceedings.mlr.press/v286/kenig25a.html) |  |
| 38 | 2025 | Oral |  | [Epistemic Uncertainty in Conformal Scores: A Unified Approach](https://proceedings.mlr.press/v286/cruz-cabezas25a.html) |  |
| 39 | 2025 | Oral |  | [Evasion Attacks Against Bayesian Predictive Models](https://proceedings.mlr.press/v286/arce25a.html) | ✓ |
| 40 | 2025 | Oral |  | [Expert-In-The-Loop Causal Discovery: Iterative Model Refinement Using Expert Knowledge](https://proceedings.mlr.press/v286/ankan25a.html) | ✓ |
| 41 | 2025 | Oral |  | [Hybrid Bernstein Normalizing Flows for Flexible Multivariate Density Regression with Interpretable Marginals](https://proceedings.mlr.press/v286/arpogaus25a.html) |  |
| 42 | 2025 | Oral |  | [Just Trial Once: Ongoing Causal Validation of Machine Learning Models](https://proceedings.mlr.press/v286/chen25b.html) |  |
| 43 | 2025 | Oral |  | [Learning with Confidence](https://proceedings.mlr.press/v286/richardson25a.html) |  |
| 44 | 2025 | Oral |  | [Multiple Wasserstein Gradient Descent Algorithm for Multi-Objective Distributional Optimization](https://proceedings.mlr.press/v286/nguyen25a.html) | ✓ |
| 45 | 2025 | Oral |  | [Stein Variational Evolution Strategies](https://proceedings.mlr.press/v286/braun25a.html) | ✓ |
| 46 | 2025 | Oral |  | [Targeted Learning for Variable Importance](https://proceedings.mlr.press/v286/wang25b.html) | ✓ |
| 47 | 2025 | Oral |  | [Truthful Elicitation of Imprecise Forecasts](https://proceedings.mlr.press/v286/singh25a.html) | ✓ |
| 48 | 2026 | 受賞 | Best Paper Award | [Fundamental Limits and Optimal Methods for Sharp Analytical Causal Bounds in Instrumental Variable Models](https://proceedings.mlr.press/v337/boushehrian26a.html) | ✓ |
| 49 | 2026 | 受賞 | Best Paper Award - Honorable Mention | [Gaussian Process Limit Reveals Structural Benefits of Graph Transformers](https://proceedings.mlr.press/v337/ayday26a.html) | ✓ |
| 50 | 2026 | 受賞 | Best Paper Award - Runner-up | [Nonlinear Axiomatic Attribution for Cooperative Games](https://proceedings.mlr.press/v337/li26c.html) | ✓ |
| 51 | 2026 | Oral |  | [Bayesian Adaptation Gym: A Benchmark for the Bayesian Low-Rank Adaptation of Multi-Modal Language Models](https://proceedings.mlr.press/v337/samplawski26a.html) |  |
| 52 | 2026 | Oral |  | [Bound to Disagree: Generalization Bounds via Certifiable Surrogates](https://proceedings.mlr.press/v337/bazinet26a.html) | ✓ |
| 53 | 2026 | Oral |  | [Coarsening Bias from Variable Discretization in Causal Functionals](https://proceedings.mlr.press/v337/ou26a.html) |  |
| 54 | 2026 | Oral |  | [Computing Exact Nash Equilibria in Graphical Games: A Geometric Approach to Paths, Stars, and Caterpillars](https://proceedings.mlr.press/v337/lucca26a.html) | ✓ |
| 55 | 2026 | Oral |  | [Differentially Private Approval-Based Committee Voting](https://proceedings.mlr.press/v337/li26b.html) | ✓ |
| 56 | 2026 | Oral |  | [Don’t Test What You Can Deduce: Causal Discovery with Logical Inference](https://proceedings.mlr.press/v337/kim26a.html) | ✓ |
| 57 | 2026 | Oral |  | [Hyperbolic Belief Propagation](https://proceedings.mlr.press/v337/cheng26a.html) | ✓ |
| 58 | 2026 | Oral |  | [Joint MDPs and Reinforcement Learning in Coupled-Dynamics Environments](https://proceedings.mlr.press/v337/kaya26b.html) | ✓ |
| 59 | 2026 | Oral |  | [Label-Wise uncertainty decomposition for Multi-label Classification by Maximizing Type II Likelihood](https://proceedings.mlr.press/v337/li26i.html) | ✓ |
| 60 | 2026 | Oral |  | [Learning Latent Energy-Based Models via Interacting Particle Langevin Dynamics](https://proceedings.mlr.press/v337/marks26a.html) |  |
| 61 | 2026 | Oral |  | [Learning Representations from Perturbation: A Novel Matrix-View Weighting Framework for Naive Bayes](https://proceedings.mlr.press/v337/wu26b.html) | ✓ |
| 62 | 2026 | Oral |  | [Learning Stable Digraphs from Sparse-Input Linear Structural Causal Models](https://proceedings.mlr.press/v337/misiakos26a.html) |  |
| 63 | 2026 | Oral |  | [Model-Agnostic Online Certificate-Driven Calibration for Time Series Forecasting Under Distribution Shift](https://proceedings.mlr.press/v337/huang26b.html) | ✓ |
| 64 | 2026 | Oral |  | [Partial Causal Structure Learning for Valid Selective Conformal Inference under Interventions](https://proceedings.mlr.press/v337/asiaee26b.html) |  |
| 65 | 2026 | Oral |  | [Sample-Efficient Learning of Probabilistic Causes for Reachability in Markov Decision Processes with Probabilistic Guarantees](https://proceedings.mlr.press/v337/oura26a.html) |  |
| 66 | 2026 | Oral |  | [Scaling Up Bayesian DAG Sampling](https://proceedings.mlr.press/v337/nikzad26a.html) |  |
| 67 | 2026 | Oral |  | [SeSE: Black-Box Uncertainty Quantification for Large Language Models Based on Structural Information Theory](https://proceedings.mlr.press/v337/zhao26b.html) |  |
| 68 | 2026 | Oral |  | [Sparse Action-Dependent Policy Iteration under Coordination Structures: Convergence and Optimality](https://proceedings.mlr.press/v337/ding26a.html) | ✓ |
| 69 | 2026 | Oral |  | [The Art of Calling the Winner by Asking Just Enough Questions](https://proceedings.mlr.press/v337/shah26a.html) |  |
| 70 | 2026 | Oral |  | [The Price of Valid Inference After Causal Discovery](https://proceedings.mlr.press/v337/guo26a.html) | ✓ |
| 71 | 2026 | Oral |  | [Transformer Based Bayesian Network Structure Learning from an Information Theory Perspective](https://proceedings.mlr.press/v337/qi26a.html) |  |
