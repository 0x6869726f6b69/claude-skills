# EMNLP コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字がどこから来たかと、読むときの注意をまとめる。作成日は 2026-12-01。

## 出典

- **受賞と要旨**：ACL Anthology の XML（GitHub の acl-org/acl-anthology にある `data/xml/2025.emnlp.xml` と `2026.emnlp.xml`）。
  - `<award>` が付いた論文を最高評価とした。ACL Anthology は Oral を記録しないので、ACL のプロファイルと同じ決め方をした。
  - main の巻（long と short が同じ巻に入っている）の受賞は、2025 年が 47 本、2026 年が 49 本。

  | 年 | 賞の内訳 |
  | --- | --- |
  | 2025 | Best Paper 1、Outstanding Paper 7、SAC Highlight 35、Best Resource 1、Best Special Theme 1、Social Impact 1、People's Choice 1 |
  | 2026 | Best Paper 2、Outstanding Paper 22、SAC Highlight 22、Best Resource 1、Best Theme 1、Best Social Impact 1 |

  - 2026 年の demos の巻にある受賞 2 本（Best Demo）は外した。
  - main の巻の採択は、2025 年が 1,809 本、2026 年が 2,704 本。
- **本文**：aclanthology.org の PDF。
- **形式の規定**（2026-12-01 確認）：
  - EMNLP 2025・2026 の Call for Main Conference Papers、EMNLP 2026 のトップページ
  - ACL Rolling Review の CFP、Responsible NLP checklist のページ、査読フォーム（ARR のページは 2026 年後半の版なので、EMNLP 2025 の時点では無かった規則が混ざりうる）
  - 賞の選考基準のページ（ACL awards policy）は取得していない。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 60（各年 30） | Best・Outstanding・特別賞（Resource / Theme / Social Impact / People's Choice）はすべて入れた。SAC Highlight は 2025 年から 18 本、2026 年から 3 本を無作為に選んだ（seed 0）。ユーザーが 96 本すべてではなく 60 本（約 0.1 GB）を選んだ。`scripts/corpus.py stats` / `families` |
| Limitations・倫理の節、参考文献の開始ページ、AI 利用の記述 | 60 | PDF を消す前に、全ページで見出しを探した |
| 精読 | 40（2025 年 20、2026 年 20） | SAC Highlight 以外の賞から 30 本、SAC Highlight から 10 本。精読エージェント 5 体が 8 本ずつ読んだ。依頼文は `references/analyst_brief.md` を元に EMNLP 用の観点を足したもの（言語の明示、LLM の扱いと判定の検証、注釈と人の参加、Limitations と倫理、著者・年の引用、賞の種類による違い） |
| 要旨とタイトルの比較 | 4,513 | 受賞 96 本とそれ以外（main の巻）4,417 本 |
| ACL との比較 | ACL 2025・2026 の受賞 68 本 | ACL のプロファイルを作ったときのコーパス（本文のテキスト）で、同じ指標を数えた |

- 本文の抽出は ACL と同じ方法で行った（`../acl/corpus.md`）。2 段組で、節番号と題が別の行に分かれる見出しもつないでいる。
- 付録は References の後ろにあるので入らない。Limitations と Ethical Considerations は References の前にあるので入る。
- 60 本のうち short paper は 1 本だけ（参考文献が 6 ページ目から始まる）。残りは long paper。
- PDF はテキスト化と見出しの確認が済んだ後に消した。

## 限界

- **相関であって因果ではない**。分野の偏りを含む（LLM の評価・解釈・多言語・社会的影響が受賞に多い）。
- **SAC Highlight の比重が年で違う**：2025 年は 35/47、2026 年は 22/49。60 本の選び方でも、2025 年は SAC Highlight が多く、2026 年は Outstanding が多い。
- 受賞は 96 本と少ないので、要旨の比較の z の値は小さく出る。傾向として読む。
- 本文の比較は受賞論文の中だけで、通常の採択論文の本文とは比べていない（比べたのは要旨とタイトルだけ）。
- long と short を分けていない（受賞は long がほとんど）。
- 抽出の乱れが少しある（数式・表の断片、要旨と序論の境目）。

## 対象論文（本文を集計した 60 本。✓ は精読した 40 本）

| # | 年 | 賞 | タイトル | 精読 |
| --- | --- | --- | --- | --- |
| 1 | 2025 | Best Paper | [Infini-gram mini: Exact n-gram Search at the Internet Scale with FM-Index](https://aclanthology.org/2025.emnlp-main.1268/) | ✓ |
| 2 | 2025 | Outstanding Paper | [Causal Interventions Reveal Shared Structure Across English Filler–Gap Constructions](https://aclanthology.org/2025.emnlp-main.1271/) | ✓ |
| 3 | 2025 | Outstanding Paper | [DiscoSG: Towards Discourse-Level Text Scene Graph Parsing through Iterative Graph Refinement](https://aclanthology.org/2025.emnlp-main.398/) | ✓ |
| 4 | 2025 | Outstanding Paper | [Generative or Discriminative? Revisiting Text Classification in the Era of Transformers](https://aclanthology.org/2025.emnlp-main.486/) | ✓ |
| 5 | 2025 | Outstanding Paper | [LingGym: How Far Are LLMs from Thinking Like Field Linguists?](https://aclanthology.org/2025.emnlp-main.69/) | ✓ |
| 6 | 2025 | Outstanding Paper | [Measuring Chain of Thought Faithfulness by Unlearning Reasoning Steps](https://aclanthology.org/2025.emnlp-main.504/) | ✓ |
| 7 | 2025 | Outstanding Paper | [MiCRo: Mixture Modeling and Context-aware Routing for Personalized Preference Learning](https://aclanthology.org/2025.emnlp-main.882/) | ✓ |
| 8 | 2025 | Outstanding Paper | [Mind the Value-Action Gap: Do LLMs Act in Alignment with Their Values?](https://aclanthology.org/2025.emnlp-main.154/) | ✓ |
| 9 | 2025 | Social Impact Award | [AccessEval: Benchmarking Disability Bias in Large Language Models](https://aclanthology.org/2025.emnlp-main.1653/) | ✓ |
| 10 | 2025 | Best Resource Paper | [Autoformalization in the Wild: Assessing LLMs on Real-World Mathematical Definitions](https://aclanthology.org/2025.emnlp-main.90/) | ✓ |
| 11 | 2025 | Best Special Theme Paper | [InterIDEAS: Philosophical Intertextuality via LLMs](https://aclanthology.org/2025.emnlp-main.1180/) | ✓ |
| 12 | 2025 | People's Choice Award | [Randomly Removing 50% of Dimensions in Text Embeddings has Minimal Impact on Retrieval and Classification Tasks](https://aclanthology.org/2025.emnlp-main.1410/) | ✓ |
| 13 | 2025 | SAC Highlight Award | [AbsVis – Benchmarking How Humans and Vision-Language Models “See” Abstract Concepts in Images](https://aclanthology.org/2025.emnlp-main.417/) |  |
| 14 | 2025 | SAC Highlight Award | [Aligning Text/Speech Representations from Multimodal Models with MEG Brain Activity During Listening](https://aclanthology.org/2025.emnlp-main.1748/) | ✓ |
| 15 | 2025 | SAC Highlight Award | [Analyzing Uncertainty of LLM-as-a-Judge: Interval Evaluations with Conformal Prediction](https://aclanthology.org/2025.emnlp-main.569/) | ✓ |
| 16 | 2025 | SAC Highlight Award | [Cardiverse: Harnessing LLMs for Novel Card Game Prototyping](https://aclanthology.org/2025.emnlp-main.1511/) |  |
| 17 | 2025 | SAC Highlight Award | [Collab-Overcooked: Benchmarking and Evaluating Large Language Models as Collaborative Agents](https://aclanthology.org/2025.emnlp-main.249/) |  |
| 18 | 2025 | SAC Highlight Award | [Discriminating Form and Meaning in Multilingual Models with Minimal-Pair ABX Tasks](https://aclanthology.org/2025.emnlp-main.1210/) | ✓ |
| 19 | 2025 | SAC Highlight Award | [Estimating LLM Consistency: A User Baseline vs Surrogate Metrics](https://aclanthology.org/2025.emnlp-main.1554/) |  |
| 20 | 2025 | SAC Highlight Award | [FoREST: Frame of Reference Evaluation in Spatial Reasoning Tasks](https://aclanthology.org/2025.emnlp-main.1772/) |  |
| 21 | 2025 | SAC Highlight Award | [GATEAU: Selecting Influential Samples for Long Context Alignment](https://aclanthology.org/2025.emnlp-main.375/) | ✓ |
| 22 | 2025 | SAC Highlight Award | [HMoE: Heterogeneous Mixture of Experts for Language Modeling](https://aclanthology.org/2025.emnlp-main.1115/) |  |
| 23 | 2025 | SAC Highlight Award | [LiTEx: A Linguistic Taxonomy of Explanations for Understanding Within-Label Variation in Natural Language Inference](https://aclanthology.org/2025.emnlp-main.1728/) |  |
| 24 | 2025 | SAC Highlight Award | [MAviS: A Multimodal Conversational Assistant For Avian Species](https://aclanthology.org/2025.emnlp-main.1455/) | ✓ |
| 25 | 2025 | SAC Highlight Award | [NormGenesis: Multicultural Dialogue Generation via Exemplar-Guided Social Norm Modeling and Violation Recovery](https://aclanthology.org/2025.emnlp-main.1715/) | ✓ |
| 26 | 2025 | SAC Highlight Award | [PAFT: Prompt-Agnostic Fine-Tuning](https://aclanthology.org/2025.emnlp-main.37/) |  |
| 27 | 2025 | SAC Highlight Award | [Prototypical Human-AI Collaboration Behaviors from LLM-Assisted Writing in the Wild](https://aclanthology.org/2025.emnlp-main.852/) | ✓ |
| 28 | 2025 | SAC Highlight Award | [ReSo: A Reward-driven Self-organizing LLM-based Multi-Agent System for Reasoning Tasks](https://aclanthology.org/2025.emnlp-main.808/) |  |
| 29 | 2025 | SAC Highlight Award | [Think in Safety: Unveiling and Mitigating Safety Alignment Collapse in Multimodal Large Reasoning Model](https://aclanthology.org/2025.emnlp-main.261/) |  |
| 30 | 2025 | SAC Highlight Award | [Tokenization and Representation Biases in Multilingual Models on Dialectal NLP Tasks](https://aclanthology.org/2025.emnlp-main.1224/) | ✓ |
| 31 | 2026 | Best Paper Award | [DiscoTrace: Representing and Comparing Answering Strategies of Humans and LLMs in Information-Seeking Question Answering](https://aclanthology.org/2026.emnlp-main.140/) | ✓ |
| 32 | 2026 | Best Paper Award | [Don’t Read Everything: A Curvature-Conditioned Query for Linear Attention](https://aclanthology.org/2026.emnlp-main.1153/) | ✓ |
| 33 | 2026 | Outstanding Paper Award | [Accelerating Constrained Decoding with Token Space Compression](https://aclanthology.org/2026.emnlp-main.749/) | ✓ |
| 34 | 2026 | Outstanding Paper Award | [Accountable AI with Grounded, Faithful, Consistent, Actionable Rationales: A Case Study in Clinical Trial Matching with VERDICT](https://aclanthology.org/2026.emnlp-main.2598/) | ✓ |
| 35 | 2026 | Outstanding Paper Award | [Aligned but Not Partner-Specific: How Multimodal LLM Agents Succeed in Reference Games Without Forming Conceptual Pacts](https://aclanthology.org/2026.emnlp-main.1978/) |  |
| 36 | 2026 | Outstanding Paper Award | [Can MLLMs Perceive and Describe Medical Image Quality Beyond Scores?](https://aclanthology.org/2026.emnlp-main.1129/) | ✓ |
| 37 | 2026 | Outstanding Paper Award | [Conformal Certification of Reasoning Trace Prefixes](https://aclanthology.org/2026.emnlp-main.1776/) |  |
| 38 | 2026 | Outstanding Paper Award | [Counterfactual Constraint-Conditioned On-Policy Distillation for Multi-Constraint Instruction Following](https://aclanthology.org/2026.emnlp-main.1037/) | ✓ |
| 39 | 2026 | Outstanding Paper Award | [D3-Gym: Constructing Real-World Verifiable Environments for Data-Driven Discovery](https://aclanthology.org/2026.emnlp-main.1501/) | ✓ |
| 40 | 2026 | Outstanding Paper Award | [Diffusion Large Language Models for Visual Speech Recognition](https://aclanthology.org/2026.emnlp-main.1826/) | ✓ |
| 41 | 2026 | Outstanding Paper Award | [Do Benchmarks Measure the Same Thing? Evaluation-Free Benchmark Redundancy Analysis with SAE](https://aclanthology.org/2026.emnlp-main.1284/) |  |
| 42 | 2026 | Outstanding Paper Award | [Double Trouble: Bilingual Pretraining Leaves Language-Conditioned Effects in Shared-Language Representations](https://aclanthology.org/2026.emnlp-main.2062/) | ✓ |
| 43 | 2026 | Outstanding Paper Award | [Format as Nuisance: Intervention-Inspired Cross-Format Distillation for Knowledge Conflicts](https://aclanthology.org/2026.emnlp-main.2028/) |  |
| 44 | 2026 | Outstanding Paper Award | [From Token Probabilities to Semantic Constraints: Towards Declarative Probabilistic Evaluation of Language Models](https://aclanthology.org/2026.emnlp-main.1752/) |  |
| 45 | 2026 | Outstanding Paper Award | [In-Place Feedback: Reliable Refinement for Multi-Turn Expert-LLM Collaboration](https://aclanthology.org/2026.emnlp-main.1338/) | ✓ |
| 46 | 2026 | Outstanding Paper Award | [Language Identification for Non-Standard Varieties: Language Varieties as Geolects on a Geodesic Grid](https://aclanthology.org/2026.emnlp-main.2175/) | ✓ |
| 47 | 2026 | Outstanding Paper Award | [Omnilingual MT: Machine Translation for 1,600 Languages](https://aclanthology.org/2026.emnlp-main.1280/) | ✓ |
| 48 | 2026 | Outstanding Paper Award | [OptiMer: Optimal Distribution Vector Merging Is Better than Data Mixing for Continual Pre-Training](https://aclanthology.org/2026.emnlp-main.1090/) | ✓ |
| 49 | 2026 | Outstanding Paper Award | [Race in the Record: Measuring Racial Signal and Model Inference in Police Arrest Narratives](https://aclanthology.org/2026.emnlp-main.1850/) |  |
| 50 | 2026 | Outstanding Paper Award | [Rethinking the Evaluation of Efficiency Methods for Multi-Agent Systems](https://aclanthology.org/2026.emnlp-main.798/) | ✓ |
| 51 | 2026 | Outstanding Paper Award | [SkillHarm: Lifecycle-Aware Skill-Based Attacks via Automated Construction](https://aclanthology.org/2026.emnlp-main.948/) |  |
| 52 | 2026 | Outstanding Paper Award | [The Cost of Sounding Different: Accent Bias in Audio Language Models](https://aclanthology.org/2026.emnlp-main.1612/) |  |
| 53 | 2026 | Outstanding Paper Award | [UReason: Benchmarking Reasoning-to-Generation Alignment in Unified Multimodal Models](https://aclanthology.org/2026.emnlp-main.2519/) | ✓ |
| 54 | 2026 | Outstanding Paper Award | [When Must Faithful Chain-of-Thought Fail? An Information-Theoretic Bound and Its Empirical Limits](https://aclanthology.org/2026.emnlp-main.1823/) | ✓ |
| 55 | 2026 | Best Theme Paper | [Beyond “To whom it may concern”: Tailoring Machine Translation to Audience and Intent](https://aclanthology.org/2026.emnlp-main.2523/) | ✓ |
| 56 | 2026 | Best Social Impact Paper | [Clinically Grounded Privacy Evaluation of Medical LMs](https://aclanthology.org/2026.emnlp-main.2388/) | ✓ |
| 57 | 2026 | Best Resource Paper | [XYBench: Can LLMs Respond Pragmatically to Queries with Misconceptions?](https://aclanthology.org/2026.emnlp-main.2646/) |  |
| 58 | 2026 | SAC Highlight Award | [From Profiles to Steering Vectors: Global Sparse Priors and Local Semantic Calibration for Personalized Text Generation](https://aclanthology.org/2026.emnlp-main.438/) | ✓ |
| 59 | 2026 | SAC Highlight Award | [Gold vs. Translation: Are We Measuring Language, Knowledge, or Locality in Translated Benchmarks?](https://aclanthology.org/2026.emnlp-main.32/) |  |
| 60 | 2026 | SAC Highlight Award | [Whether LLMs Can Navigate Beliefs and Facts Depends on How You Phrase It](https://aclanthology.org/2026.emnlp-main.1171/) | ✓ |
