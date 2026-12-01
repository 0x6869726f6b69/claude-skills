# ICLR コーパス：対象論文と集計の方法

このファイルには、プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字の出どころと、読むときの注意をまとめる。作成日は 2026-12-01。

## 出典

- **採択区分と要旨**：ICLR 公式バーチャルサイトの `iclr-2025-orals-posters.json` と `iclr-2026-orals-posters.json`。
  - 採択区分は `decision` 欄で分かる。どの発表かは、`sourceurl` が指す OpenReview の group で分かる。
  - 2026 年の要旨は `iclr-2026-abstracts.json` から取った。
  - JSON には TMLR（journal-to-conference）と Blog Posts の発表も入っているので、main conference（group が `Conference`）だけを使った。
  - 本数は次のとおり。
    - ICLR 2025：Oral 216 本、Spotlight 380 本、Poster 3,112 本
    - ICLR 2026：Oral 224 本、Poster 5,129 本。2026 年には Spotlight の区分が無い
- **本文**：proceedings.iclr.cc の PDF。
  - proceedings.neurips.cc と同じ形の公式の論文集で、ICLR 2024 から公開されている。
  - タイトルで照合し、2025 年の Oral 213/216 本、Spotlight 380/380 本、2026 年の Oral 224/224 本が見つかった。
  - 見つからなかった 3 本は、いずれも 2025 年の Oral。
  - OpenReview は使っていない。スクリプトからの取得は 403 で拒まれるので、回避もしていない。
- **形式の規定**（2026-12-01 確認）：
  - iclr.cc の Author Guide・Call for Papers・Reviewer Guide（2025 年と 2026 年）
  - LaTeX テンプレート（github.com/ICLR/Master-Template の `iclr2025/`・`iclr2026/`）
  - LLM の方針と倫理規定の個別ページは、URL が 404 だった。LLM の方針は Author Guide と Call for Papers の記述によった。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 60：2025 年の Oral 20・Spotlight 15、2026 年の Oral 25 | 年と区分ごとに無作為に抽出した（seed 0。`scripts/corpus.py stats` / `families`）。ユーザーが 60 本（約 0.6 GB）を選んだ |
| 本文以外の節（Reproducibility / Ethics Statement、LLM 利用の開示、Limitations） | 60 | PDF を消す前に、付録を含む全ページで見出しを探した。参考文献より前か後かも記録した |
| 精読 | 40：2025 年の Oral 13・Spotlight 10、2026 年の Oral 17 | 精読エージェント 5 体が 8 本ずつ読んだ。依頼文は `references/analyst_brief.md` を元に、ICLR 用の観点を足したもの（著者・年の引用、定理の示し方、分析・理解型の論文の型、限界の有無、Reproducibility / Ethics Statement と LLM 利用の開示、査読の問いへの答え方） |
| 要旨とタイトルの比較 | 9,061 | 最高評価（Oral 440 + Spotlight 380 = 820 本）とそれ以外（Poster 8,241 本）を比べた。2025 年と 2026 年を合わせている |

本文の抽出は ICCV・NeurIPS と同じ方法で行った（`../iccv/corpus.md` の「本文の抽出」）。
- ICLR の PDF は 1 段組なので、ページごとに 1 段組か 2 段組かを判定して読む（NeurIPS のときに足した処理）。
- 各ページの上の "Published as a conference paper at ICLR 2025" は集計の前に取り除いた。
- 見出しはテンプレートが大文字にする（"1 INTRODUCTION"）。節の種類は小文字にしてから判定した。
- 付録は References の後ろにあるので、本文の統計には入らない。
- PDF はテキスト化と見出しの確認が済んだ後に消した。

## 限界

- **相関であって因果ではない**。分野の偏りを含む。LLM・スケーリング・表現学習・理論が Oral に多い。
- **2026 年の「最高評価」は Oral だけ**。採択の約 4% にあたり、2025 年の Oral + Spotlight（約 16%）より狭い。2 年を合わせた比較は、Oral の比重が大きい。
- 本文は 60 本で、ICCV（127 本）・ICML（80 本）より少ない。節の分量や頻度の割合は、±6–12 ポイント程度の誤差を見込む。年ごとに分けた数字（25 本・35 本）はさらに粗い。
- **Reproducibility Statement・LLM 利用の開示・限界は、付録に置かれることが多い**。付録を含む見出しの検索はしたが、見出しの無い記述（結論の中の 1 文など）は数え落とす。
- 本文の比較は最高評価の論文の中だけで、Poster の本文とは比べていない。比べたのは要旨とタイトルだけ。
- 抽出の乱れが少しある：字間の空いた見出し（"P H Y W O R L D B E N C H" のようなもの）、数式の断片。

## 対象論文（本文を集計した 60 本。✓ は精読した 40 本）

| # | 年 | 区分 | タイトル | 精読 |
| --- | --- | --- | --- | --- |
| 1 | 2025 | Oral | [Backtracking Improves Generation Safety](https://proceedings.iclr.cc/paper_files/paper/2025/hash/65beb73449888fabcf601b3a3ef4b3a7-Abstract-Conference.html) | ✓ |
| 2 | 2025 | Oral | [Brain Bandit: A Biologically Grounded Neural Network for Efficient Control of Exploration](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a120382cf4e2e06d94d7ae7ac96fbe25-Abstract-Conference.html) | ✓ |
| 3 | 2025 | Oral | [MMQA: Evaluating LLMs with Multi-Table Multi-Hop Complex Questions](https://proceedings.iclr.cc/paper_files/paper/2025/hash/794a425a2e47e05d29d30f79b79a692d-Abstract-Conference.html) | ✓ |
| 4 | 2025 | Oral | [MoDeGPT: Modular Decomposition for Large Language Model Compression](https://proceedings.iclr.cc/paper_files/paper/2025/hash/fb7214d2fdfd84165b08539d59c92e07-Abstract-Conference.html) |  |
| 5 | 2025 | Oral | [No Pose, No Problem: Surprisingly Simple 3D Gaussian Splats from Sparse Unposed Images](https://proceedings.iclr.cc/paper_files/paper/2025/hash/857b34d81f0a8bfe3e18879dee3b5086-Abstract-Conference.html) |  |
| 6 | 2025 | Oral | [OLMoE: Open Mixture-of-Experts Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9b224ace8963c9385ad5e2b5c9039b97-Abstract-Conference.html) | ✓ |
| 7 | 2025 | Oral | [Open-Vocabulary Customization from CLIP via Data-Free Knowledge Distillation](https://proceedings.iclr.cc/paper_files/paper/2025/hash/8c96b559340daa7bb29f56ccfbbc9c2f-Abstract-Conference.html) |  |
| 8 | 2025 | Oral | [PhysBench: Benchmarking and Enhancing Vision-Language Models for Physical World Understanding](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f38cb4cf9a5eaa92b3cfa481832719c6-Abstract-Conference.html) |  |
| 9 | 2025 | Oral | [Proxy Denoising for Source-Free Domain Adaptation](https://proceedings.iclr.cc/paper_files/paper/2025/hash/cd5404354496e39d37b7947d8a0d7b72-Abstract-Conference.html) | ✓ |
| 10 | 2025 | Oral | [ReGenesis: LLMs can Grow into Reasoning Generalists via Self-Improvement](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9c77f2ce42151b2c2e26d2cf47f99564-Abstract-Conference.html) | ✓ |
| 11 | 2025 | Oral | [Representation Alignment for Generation: Training Diffusion Transformers Is Easier Than You Think](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d9e42b4d7163931f3689d6d6fbaa11d0-Abstract-Conference.html) | ✓ |
| 12 | 2025 | Oral | [Residual Deep Gaussian Processes on Manifolds](https://proceedings.iclr.cc/paper_files/paper/2025/hash/02d965b818b0567a3dab507dddbfb9ec-Abstract-Conference.html) | ✓ |
| 13 | 2025 | Oral | [ShEPhERD: Diffusing shape, electrostatics, and pharmacophores for bioisosteric drug design](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5000f096bed9360a060d835c2a1703bb-Abstract-Conference.html) | ✓ |
| 14 | 2025 | Oral | [STAR: Synthesis of Tailored Architectures](https://proceedings.iclr.cc/paper_files/paper/2025/hash/dc300c4d75b94b211b149ae4bcbbf2d2-Abstract-Conference.html) |  |
| 15 | 2025 | Oral | [Syntactic and Semantic Control of Large Language Models via Sequential Monte Carlo](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a2d537e69a6c6638a3630eef835f07de-Abstract-Conference.html) |  |
| 16 | 2025 | Oral | [TANGO: Co-Speech Gesture Video Reenactment with Hierarchical Audio Motion Embedding and Diffusion Interpolation](https://proceedings.iclr.cc/paper_files/paper/2025/hash/81a0a519bf7ef7757ff46df2065e7051-Abstract-Conference.html) | ✓ |
| 17 | 2025 | Oral | [The Geometry of Categorical and Hierarchical Concepts in Large Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/be7430d22a4dae8516894e32f2fcc6db-Abstract-Conference.html) | ✓ |
| 18 | 2025 | Oral | [Topological Blindspots: Understanding and Extending Topological Deep Learning Through the Lens of Expressivity](https://proceedings.iclr.cc/paper_files/paper/2025/hash/ca3b1f24fc0238edf5ed1ad226b9d655-Abstract-Conference.html) | ✓ |
| 19 | 2025 | Oral | [Transfusion: Predict the Next Token and Diffuse Images with One Multi-Modal Model](https://proceedings.iclr.cc/paper_files/paper/2025/hash/12678c3948153f4bc391f51e2082bd6e-Abstract-Conference.html) | ✓ |
| 20 | 2025 | Oral | [Wide Neural Networks Trained with Weight Decay Provably Exhibit Neural Collapse](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d33d31a87eb276ffe47fa7324648098b-Abstract-Conference.html) |  |
| 21 | 2025 | Spotlight | [Bayesian Optimization of Antibodies Informed by a Generative Model of Evolving Sequences](https://proceedings.iclr.cc/paper_files/paper/2025/hash/6cdd4ce9330025967dd1ed0bed3010f5-Abstract-Conference.html) |  |
| 22 | 2025 | Spotlight | [Better autoregressive regression with LLMs via regression-aware fine-tuning](https://proceedings.iclr.cc/paper_files/paper/2025/hash/ae3bb0adcdce28afb5f7e86a79b6cffa-Abstract-Conference.html) | ✓ |
| 23 | 2025 | Spotlight | [CBGBench: Fill in the Blank of Protein-Molecule Complex Binding Graph](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3275db433725892cc96ee2096e9c2d94-Abstract-Conference.html) |  |
| 24 | 2025 | Spotlight | [Computational Explorations of Total Variation Distance](https://proceedings.iclr.cc/paper_files/paper/2025/hash/af9c083d5d6bf8b860dbe57051c65984-Abstract-Conference.html) | ✓ |
| 25 | 2025 | Spotlight | [Decentralized Sporadic Federated Learning: A Unified Algorithmic Framework with Convergence Guarantees](https://proceedings.iclr.cc/paper_files/paper/2025/hash/9521b6e7f33e039e7d92e23f5e37bbf4-Abstract-Conference.html) |  |
| 26 | 2025 | Spotlight | [Eagle: Exploring The Design Space for Multimodal LLMs with Mixture of Encoders](https://proceedings.iclr.cc/paper_files/paper/2025/hash/e78457d4a04b8565f1fe5077df13cddb-Abstract-Conference.html) | ✓ |
| 27 | 2025 | Spotlight | [Easing Training Process of Rectified Flow Models Via Lengthening Inter-Path Distance](https://proceedings.iclr.cc/paper_files/paper/2025/hash/45f2b8e02b6cdccd4077c8a7472d006f-Abstract-Conference.html) |  |
| 28 | 2025 | Spotlight | [GrabS: Generative Embodied Agent for 3D Object Segmentation without Scene Supervision](https://proceedings.iclr.cc/paper_files/paper/2025/hash/ec3acc7700fc5be9a8e257b38f870855-Abstract-Conference.html) | ✓ |
| 29 | 2025 | Spotlight | [Improving Unsupervised Constituency Parsing via Maximizing Semantic Information](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46535d91c702f03225fc3490a351abcb-Abstract-Conference.html) | ✓ |
| 30 | 2025 | Spotlight | [NV-Embed: Improved Techniques for Training LLMs as Generalist Embedding Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c4bf73386022473a652a18941e9ea6f8-Abstract-Conference.html) | ✓ |
| 31 | 2025 | Spotlight | [OmniCorpus: A Unified Multimodal Corpus of 10 Billion-Level Images Interleaved with Text](https://proceedings.iclr.cc/paper_files/paper/2025/hash/24015a142377bb08f374714648daafb6-Abstract-Conference.html) | ✓ |
| 32 | 2025 | Spotlight | [Recovering Manifold Structure Using Ollivier Ricci Curvature](https://proceedings.iclr.cc/paper_files/paper/2025/hash/38181d6ee614ee613d26df31281a6847-Abstract-Conference.html) | ✓ |
| 33 | 2025 | Spotlight | [Severing Spurious Correlations with Data Pruning](https://proceedings.iclr.cc/paper_files/paper/2025/hash/427048354ac2db22d43149c51346bafd-Abstract-Conference.html) | ✓ |
| 34 | 2025 | Spotlight | [Student-Informed Teacher Training](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a8223b0ad64007423ffb308b0dd92298-Abstract-Conference.html) |  |
| 35 | 2025 | Spotlight | [Theory on Mixture-of-Experts in Continual Learning](https://proceedings.iclr.cc/paper_files/paper/2025/hash/17a234c91f746d9625a75cf8a8731ee2-Abstract-Conference.html) | ✓ |
| 36 | 2026 | Oral | [$PhyWorldBench$: A Comprehensive Evaluation of Physical Realism in Text-to-Video Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/79d86433c2acd12b6fa98553435d226e-Abstract-Conference.html) |  |
| 37 | 2026 | Oral | [DTO-KD: Dynamic Trade-off Optimization for Effective Knowledge Distillation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e546ce4230c15bc422a500bb47b341ea-Abstract-Conference.html) | ✓ |
| 38 | 2026 | Oral | [EigenBench: A Comparative Behavioral Measure of Value Alignment](https://proceedings.iclr.cc/paper_files/paper/2026/hash/762306432afa0ecbbf1d615be551e96b-Abstract-Conference.html) | ✓ |
| 39 | 2026 | Oral | [Generating metamers of human scene understanding](https://proceedings.iclr.cc/paper_files/paper/2026/hash/fa86a9c7b9f341716ccb679d1aeb9afa-Abstract-Conference.html) |  |
| 40 | 2026 | Oral | [Generative Universal Verifier as Multimodal Meta-Reasoner](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b174dca3b7b903bc578ef3e515d2d790-Abstract-Conference.html) | ✓ |
| 41 | 2026 | Oral | [Hyperparameter Trajectory Inference with Conditional Lagrangian Optimal Transport](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f778e9efdb4392e56332d25647b87c09-Abstract-Conference.html) | ✓ |
| 42 | 2026 | Oral | [InfoNCE Induces Gaussian Distribution](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4891a8027548eaeb10408f2b16907a83-Abstract-Conference.html) | ✓ |
| 43 | 2026 | Oral | [Information Shapes Koopman Representation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f57ffe47d0b528fbb97901d16bd4eba2-Abstract-Conference.html) | ✓ |
| 44 | 2026 | Oral | [MetaEmbed: Scaling Multimodal Retrieval at Test-Time with Flexible Late Interaction](https://proceedings.iclr.cc/paper_files/paper/2026/hash/288720e07ddd4c9e2bfdab2d3cdbfd02-Abstract-Conference.html) | ✓ |
| 45 | 2026 | Oral | [Omni-Reward: Towards Generalist Omni-Modal Reward Modeling with Free-Form Preferences](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b0832cc57899cfd2d3fedeb3f330ba80-Abstract-Conference.html) |  |
| 46 | 2026 | Oral | [OpenThoughts: Data Recipes for Reasoning Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b010241b9f1cdfc7d4c392db899cef86-Abstract-Conference.html) |  |
| 47 | 2026 | Oral | [Overparametrization bends the landscape: BBP transitions at initialization in simple Neural Networks](https://proceedings.iclr.cc/paper_files/paper/2026/hash/be97faf6ce031b13bf02495d93c467e0-Abstract-Conference.html) | ✓ |
| 48 | 2026 | Oral | [Pre-training under infinite compute](https://proceedings.iclr.cc/paper_files/paper/2026/hash/79682ef54677a2cb3dfb8383b372037f-Abstract-Conference.html) |  |
| 49 | 2026 | Oral | [Quantitative Bounds for Length Generalization in Transformers](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4a765a1bbf8332154e58bf452fbf806c-Abstract-Conference.html) |  |
| 50 | 2026 | Oral | [Quotient-Space Diffusion Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ddbc4b54d1167f3c64ec639e388bf555-Abstract-Conference.html) | ✓ |
| 51 | 2026 | Oral | [Reducing Belief Deviation in Reinforcement Learning for Active Reasoning of LLM Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/2468f84a13ff8bb6767a67518fb596eb-Abstract-Conference.html) | ✓ |
| 52 | 2026 | Oral | [RefineStat: Efficient Exploration for Probabilistic Program Synthesis](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4459c3c143db74ee52afebdf56836375-Abstract-Conference.html) | ✓ |
| 53 | 2026 | Oral | [Rodrigues Network for Learning Robot Actions](https://proceedings.iclr.cc/paper_files/paper/2026/hash/eb9b18ccb76a1156af5779ffdca1d91f-Abstract-Conference.html) | ✓ |
| 54 | 2026 | Oral | [Sequences of Logits Reveal the Low Rank Structure of Language Models](https://proceedings.iclr.cc/paper_files/paper/2026/hash/2af179e30c16f3a6d44311adbb5ec63f-Abstract-Conference.html) | ✓ |
| 55 | 2026 | Oral | [TileLang: Bridge Programmability and Performance in Modern Neural Kernels](https://proceedings.iclr.cc/paper_files/paper/2026/hash/76fb92288bf90360c527efb0d1c2aba6-Abstract-Conference.html) |  |
| 56 | 2026 | Oral | [TRACE: Your Diffusion Model is Secretly an Instance Edge Detector](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9d8839df0c63264499e689f74204ca3f-Abstract-Conference.html) |  |
| 57 | 2026 | Oral | [Transformers are Inherently Succinct](https://proceedings.iclr.cc/paper_files/paper/2026/hash/5f7804e8855efe5554025217abc49315-Abstract-Conference.html) | ✓ |
| 58 | 2026 | Oral | [Vid-LLM: A Compact Video-based 3D Multimodal LLM with Reconstruction–Reasoning Synergy](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8735e0793cfd43327eceaacf39466a01-Abstract-Conference.html) | ✓ |
| 59 | 2026 | Oral | [Why DPO is a Misspecified Estimator and How to Fix It](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8f6c674a7edf57912f1a5830f4a66e3f-Abstract-Conference.html) | ✓ |
| 60 | 2026 | Oral | [World-In-World: World Models in a Closed-Loop World](https://proceedings.iclr.cc/paper_files/paper/2026/hash/5b4263be85820683d78675cc18d2efc7-Abstract-Conference.html) | ✓ |
