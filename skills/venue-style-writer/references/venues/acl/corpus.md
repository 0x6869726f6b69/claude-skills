# ACL コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字の出どころと、読むときの注意。作成日 2026-11-30。

## 出典

- 最高評価の印：ACL Anthology の公式データ（GitHub の `acl-org/acl-anthology` の `data/xml/2025.acl.xml` と `2026.acl.xml`）の `<award>`。本会議の long paper に付いたもの。
  - ACL 2025（ウィーン）：Best Paper 4、Outstanding Paper 26、Best Resource Paper 3、Best Theme Paper 3（テーマ：Generalization of NLP Models）、Best Social Impact Paper 2。計 38 本（long paper 1,602 本中）
  - ACL 2026（サンディエゴ）：Best Paper 3、Outstanding Paper 18、Best Resource Paper 4、Best Theme Paper 2（テーマ：Explainability of NLP Models）、Best Social Impact Paper 3。計 30 本（long paper 2,222 本中）
  - Demo・SRW の受賞は書式が違うので除いた。
- 本文：ACL Anthology（aclanthology.org）の PDF。
- 形式の規定：ACL Rolling Review（ARR）の Call for Papers と査読フォーム、ACL 2026 / 2025 の Call for Main Conference Papers、公式テンプレート（`acl-org/acl-style-files` の `acl_latex.tex`）。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 68（受賞論文すべて） | `scripts/corpus.py stats` / `families` |
| 精読 | 40 | Best / Resource / Theme / Social Impact の 24 本すべてと、Outstanding 44 本から 16 本（各年 8 本、無作為）。精読エージェント 5 体が 8 本ずつ（`references/analyst_brief.md` に ACL 用の観点を追加：Limitations、倫理、言語とデータの扱い、アノテーション、LLM の主張の書き方、資源論文、統計） |
| 要旨の比較 | 3,823 | 受賞 68 本 vs それ以外の long paper 3,755 本（Anthology の要旨） |

本文の抽出は ICCV と同じ方法（`../iccv/corpus.md` の「本文の抽出」）。ACL の PDF は節番号と見出しが別の行に分かれることがあるので、それを見出しとして拾うようにした。1 ページ目の脚注（会議名・ページ・著作権表示）は集計の前に取り除いた。

## 限界

- **相関であって因果ではない**。受賞は中身（問いの面白さ・資源の価値・社会的な意義）で決まる。分野の偏り（多言語・言語学・社会的影響の論文が賞に多い）を含む。
- **受賞論文は 68 本と少ない**。要旨の比較は受賞 68 本 vs 3,755 本なので、z が 2 前後の差は偶然でも出る。|z| ≥ 2.5 を主な根拠にした。
- Oral 発表の論文は Anthology に印が無いので含めていない（最高評価 = 受賞）。
- 本文の比較は受賞論文だけで、通常の採択論文の本文とは比べていない（比較は要旨だけ）。

## 対象論文（本文を集計した 68 本。✓ は精読した 40 本）

| # | 年 | 賞 | タイトル | 精読 |
| --- | --- | --- | --- | --- |
| 1 | 2025 | Best Paper | [A Theory of Response Sampling in LLMs: Part Descriptive and Part Prescriptive](https://aclanthology.org/2025.acl-long.1454/) | ✓ |
| 2 | 2025 | Best Paper | [Fairness through Difference Awareness: Measuring \textit{Desired} Group Discrimination in LLMs](https://aclanthology.org/2025.acl-long.341/) | ✓ |
| 3 | 2025 | Best Paper | [Language Models Resist Alignment: Evidence From Data Compression](https://aclanthology.org/2025.acl-long.1141/) | ✓ |
| 4 | 2025 | Best Paper | [Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention](https://aclanthology.org/2025.acl-long.1126/) | ✓ |
| 5 | 2025 | Best Resource Paper | [Are Rules Meant to be Broken? Understanding Multilingual Moral Reasoning as a Computational Pipeline with UniMoral](https://aclanthology.org/2025.acl-long.294/) | ✓ |
| 6 | 2025 | Best Resource Paper | [BRIGHTER: BRIdging the Gap in Human-Annotated Textual Emotion Recognition Datasets for 28 Languages](https://aclanthology.org/2025.acl-long.436/) | ✓ |
| 7 | 2025 | Best Resource Paper | [Palm: A Culturally Inclusive and Linguistically Diverse Dataset for Arabic LLMs](https://aclanthology.org/2025.acl-long.1579/) | ✓ |
| 8 | 2025 | Best Theme Paper | [MaCP: Minimal yet Mighty Adaptation via Hierarchical Cosine Projection](https://aclanthology.org/2025.acl-long.1006/) | ✓ |
| 9 | 2025 | Best Theme Paper | [Meta-rater: A Multi-dimensional Data Selection Method for Pre-training Language Models](https://aclanthology.org/2025.acl-long.533/) | ✓ |
| 10 | 2025 | Best Theme Paper | [SubLIME: Subset Selection via Rank Correlation Prediction for Data-Efficient LLM Evaluation](https://aclanthology.org/2025.acl-long.1477/) | ✓ |
| 11 | 2025 | Best Social Impact Paper | [AfriMed-QA: A Pan-African, Multi-Specialty, Medical Question-Answering Benchmark Dataset](https://aclanthology.org/2025.acl-long.96/) | ✓ |
| 12 | 2025 | Best Social Impact Paper | [The AI Gap: How Socioeconomic Status Affects Language Technology Interactions](https://aclanthology.org/2025.acl-long.914/) | ✓ |
| 13 | 2025 | Outstanding Paper | [A New Formulation of Zipf’s Meaning-Frequency Law through Contextual Diversity](https://aclanthology.org/2025.acl-long.744/) | ✓ |
| 14 | 2025 | Outstanding Paper | [All That Glitters is Not Novel: Plagiarism in AI Generated Research](https://aclanthology.org/2025.acl-long.1249/) |  |
| 15 | 2025 | Outstanding Paper | [Between Circuits and Chomsky: Pre-pretraining on Formal Languages Imparts Linguistic Biases](https://aclanthology.org/2025.acl-long.478/) | ✓ |
| 16 | 2025 | Outstanding Paper | [Beyond N-Grams: Rethinking Evaluation Metrics and Strategies for Multilingual Abstractive Summarization](https://aclanthology.org/2025.acl-long.932/) | ✓ |
| 17 | 2025 | Outstanding Paper | [Bridging the Language Gaps in Large Language Models with Inference-Time Cross-Lingual Intervention](https://aclanthology.org/2025.acl-long.270/) | ✓ |
| 18 | 2025 | Outstanding Paper | [Byte Latent Transformer: Patches Scale Better Than Tokens](https://aclanthology.org/2025.acl-long.453/) | ✓ |
| 19 | 2025 | Outstanding Paper | [Capability Salience Vector: Fine-grained Alignment of Loss and Capabilities for Downstream Task Scaling Law](https://aclanthology.org/2025.acl-long.1157/) |  |
| 20 | 2025 | Outstanding Paper | [From Real to Synthetic: Synthesizing Millions of Diversified and Complicated User Instructions with Attributed Grounding](https://aclanthology.org/2025.acl-long.517/) |  |
| 21 | 2025 | Outstanding Paper | [HALoGEN: Fantastic LLM Hallucinations and Where to Find Them](https://aclanthology.org/2025.acl-long.71/) |  |
| 22 | 2025 | Outstanding Paper | [HateDay: Insights from a Global Hate Speech Dataset Representative of a Day on Twitter](https://aclanthology.org/2025.acl-long.115/) |  |
| 23 | 2025 | Outstanding Paper | [I0T: Embedding Standardization Method Towards Zero Modality Gap](https://aclanthology.org/2025.acl-long.1319/) |  |
| 24 | 2025 | Outstanding Paper | [IndicSynth: A Large-Scale Multilingual Synthetic Speech Dataset for Low-Resource Indian Languages](https://aclanthology.org/2025.acl-long.1070/) |  |
| 25 | 2025 | Outstanding Paper | [LLMs know their vulnerabilities: Uncover Safety Gaps through Natural Distribution Shifts](https://aclanthology.org/2025.acl-long.1207/) | ✓ |
| 26 | 2025 | Outstanding Paper | [LaTIM: Measuring Latent Token-to-Token Interactions in Mamba Models](https://aclanthology.org/2025.acl-long.1194/) | ✓ |
| 27 | 2025 | Outstanding Paper | [Llama See, Llama Do: A Mechanistic Perspective on Contextual Entrainment and Distraction in LLMs](https://aclanthology.org/2025.acl-long.791/) |  |
| 28 | 2025 | Outstanding Paper | [Mapping 1,000+ Language Models via the Log-Likelihood Vector](https://aclanthology.org/2025.acl-long.1584/) |  |
| 29 | 2025 | Outstanding Paper | [MiniLongBench: The Low-cost Long Context Understanding Benchmark for Large Language Models](https://aclanthology.org/2025.acl-long.560/) |  |
| 30 | 2025 | Outstanding Paper | [PARME: Parallel Corpora for Low-Resourced Middle Eastern Languages](https://aclanthology.org/2025.acl-long.1451/) |  |
| 31 | 2025 | Outstanding Paper | [Past Meets Present: Creating Historical Analogy with Large Language Models](https://aclanthology.org/2025.acl-long.200/) |  |
| 32 | 2025 | Outstanding Paper | [Pre^3: Enabling Deterministic Pushdown Automata for Faster Structured LLM Generation](https://aclanthology.org/2025.acl-long.551/) |  |
| 33 | 2025 | Outstanding Paper | [Rethinking the Role of Prompting Strategies in LLM Test-Time Scaling: A Perspective of Probability Theory](https://aclanthology.org/2025.acl-long.1356/) |  |
| 34 | 2025 | Outstanding Paper | [Revisiting Compositional Generalization Capability of Large Language Models Considering Instruction Following Ability](https://aclanthology.org/2025.acl-long.1508/) |  |
| 35 | 2025 | Outstanding Paper | [Toward Automatic Discovery of a Canine Phonetic Alphabet](https://aclanthology.org/2025.acl-long.451/) | ✓ |
| 36 | 2025 | Outstanding Paper | [Towards the Law of Capacity Gap in Distilling Language Models](https://aclanthology.org/2025.acl-long.1097/) |  |
| 37 | 2025 | Outstanding Paper | [Turning Trash into Treasure: Accelerating Inference of Large Language Models with Token Recycling](https://aclanthology.org/2025.acl-long.338/) |  |
| 38 | 2025 | Outstanding Paper | [Typology-Guided Adaptation in Multilingual Models](https://aclanthology.org/2025.acl-long.1059/) |  |
| 39 | 2026 | Best Paper | [Characterizing the Expressivity of Local Attention in Transformers](https://aclanthology.org/2026.acl-long.1739/) | ✓ |
| 40 | 2026 | Best Paper | [Memory efficiency and resource-rational encoding in sentence processing](https://aclanthology.org/2026.acl-long.1550/) | ✓ |
| 41 | 2026 | Best Paper | [The Imperfective Paradox in Large Language Models](https://aclanthology.org/2026.acl-long.689/) | ✓ |
| 42 | 2026 | Best Resource Paper | [Audio MultiChallenge: A Multi-Turn Evaluation of Spoken Dialogue Systems on Natural Human Interaction](https://aclanthology.org/2026.acl-long.1654/) | ✓ |
| 43 | 2026 | Best Resource Paper | [HSCodeComp: A Realistic and Expert-level Agent Benchmark for Hierarchical Rule Application](https://aclanthology.org/2026.acl-long.937/) | ✓ |
| 44 | 2026 | Best Resource Paper | [ImplicitMemBench: Measuring Unconscious Behavioral Adaptation in Large Language Models](https://aclanthology.org/2026.acl-long.1301/) | ✓ |
| 45 | 2026 | Best Resource Paper | [VeriTaS: The First Dynamic Benchmark for Multimodal Automated Fact-Checking](https://aclanthology.org/2026.acl-long.1948/) | ✓ |
| 46 | 2026 | Best Theme Paper | [CoSToM: Causal-oriented Steering for Intrinsic Theory-of-Mind Alignment in Large Language Models](https://aclanthology.org/2026.acl-long.421/) | ✓ |
| 47 | 2026 | Best Theme Paper | [Mapping the Circumplex of Affect: Geometric Analysis of Emotion Representations via Hyperspherical Contrastive Learning](https://aclanthology.org/2026.acl-long.772/) | ✓ |
| 48 | 2026 | Best Social Impact Paper | [Afri-MCQA: Multimodal Cultural Question Answering for African Languages](https://aclanthology.org/2026.acl-long.1869/) | ✓ |
| 49 | 2026 | Best Social Impact Paper | [DIA-HARM: Dialectal Disparities in Harmful Content Detection Across 50 English Dialects](https://aclanthology.org/2026.acl-long.144/) | ✓ |
| 50 | 2026 | Best Social Impact Paper | [Your Students Don’t Use LLMs Like You Wish They Did](https://aclanthology.org/2026.acl-long.875/) | ✓ |
| 51 | 2026 | Outstanding Paper | [Beyond the Final Actor: Modeling the Dual Roles of Creator and Editor for Fine-Grained LLM-Generated Text Detection](https://aclanthology.org/2026.acl-long.235/) |  |
| 52 | 2026 | Outstanding Paper | [CAR-bench: Evaluating the Consistency and Limit-Awareness of LLM Agents under Real-World Uncertainty](https://aclanthology.org/2026.acl-long.1886/) | ✓ |
| 53 | 2026 | Outstanding Paper | [CIG: Measuring Conversational Information Gain in Deliberative Dialogues with Semantic Memory Dynamics](https://aclanthology.org/2026.acl-long.2203/) |  |
| 54 | 2026 | Outstanding Paper | [CURE: Critique-Driven Unified Reinforcement Learning for Test-Time Self-Improvement](https://aclanthology.org/2026.acl-long.1321/) | ✓ |
| 55 | 2026 | Outstanding Paper | [CxMP: A Linguistic Minimal-Pair Benchmark for Evaluating Constructional Understanding in Language Models](https://aclanthology.org/2026.acl-long.2132/) |  |
| 56 | 2026 | Outstanding Paper | [Evolutionary Guided Decoding: Iterative Value Refinement for LLMs](https://aclanthology.org/2026.acl-long.148/) | ✓ |
| 57 | 2026 | Outstanding Paper | [From Local to Global: Revisiting Structured Pruning Paradigms for Large Language Models](https://aclanthology.org/2026.acl-long.1653/) | ✓ |
| 58 | 2026 | Outstanding Paper | [GeoRA: Geometry-Aware Low-Rank Adaptation for RLVR](https://aclanthology.org/2026.acl-long.1110/) |  |
| 59 | 2026 | Outstanding Paper | [Hierarchical Acoustic-Semantic Modeling: Modality Separation and Semantic Coherence for Full-Duplex SLMs](https://aclanthology.org/2026.acl-long.419/) | ✓ |
| 60 | 2026 | Outstanding Paper | [Lying with Truths: Open-Channel Multi-Agent Collusion for Belief Manipulation via Generative Montage](https://aclanthology.org/2026.acl-long.270/) |  |
| 61 | 2026 | Outstanding Paper | [Massively Multilingual Joint Segmentation and Glossing](https://aclanthology.org/2026.acl-long.1657/) |  |
| 62 | 2026 | Outstanding Paper | [MauBERT: Universal Phonetic Inductive Biases for Few-Shot Acoustic Units Discovery](https://aclanthology.org/2026.acl-long.24/) |  |
| 63 | 2026 | Outstanding Paper | [Maximizing Local Entropy Where It Matters: Prefix-Aware Localized LLM Unlearning](https://aclanthology.org/2026.acl-long.893/) |  |
| 64 | 2026 | Outstanding Paper | [MediEval: A Unified Medical Benchmark for Patient-Contextual and Knowledge-Grounded Reasoning in LLMs](https://aclanthology.org/2026.acl-long.734/) | ✓ |
| 65 | 2026 | Outstanding Paper | [Mind the (DH) Gap! A Contrast in Risky Choices Between Reasoning and Conversational LLMs](https://aclanthology.org/2026.acl-long.479/) | ✓ |
| 66 | 2026 | Outstanding Paper | [Rethinking Entropy Interventions in RLVR: An Entropy Change Perspective](https://aclanthology.org/2026.acl-long.1436/) |  |
| 67 | 2026 | Outstanding Paper | [Systematicity between Forms and Meanings across Languages Supports Efficient Communication](https://aclanthology.org/2026.acl-long.1340/) | ✓ |
| 68 | 2026 | Outstanding Paper | [ViLL-E: Video LLM Embeddings for Retrieval](https://aclanthology.org/2026.acl-long.2003/) |  |
