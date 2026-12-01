# EACL コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字がどこから来たかと、読むときの注意をまとめる。作成日は 2026-12-01。

## 出典

- **開催**：EACL は毎年ではない。直近は 2023（ドゥブロヴニク）、2024（マルタ、St. Julian's）、2026（ラバト）で、2025 年の回は無い。次は 2027 年（アテネ、3 月 9–14 日）。
- **最高評価 = 本会議の受賞論文**：ACL Anthology は Oral を記録しないので、ACL・EMNLP・NAACL と同じく受賞論文を最高評価とした。
  - 受賞の印は Anthology の会議ごとの XML（`data/xml/<年>.eacl.xml`）の `<award>` にある。
  - 2023・2024 年の XML には賞の名前が無いので、公式の Best Paper Awards のページ（2023.eacl.org、2024.eacl.org）から名前を書き写し、`scripts/corpus.py` の `marks` の `titles` で付けた。
  - 2026 年の公式のページは受賞論文を載せていないが、XML の `<award>` の `name` 属性に賞の名前がある。
  - 本会議の long（2023 年は main）の巻の受賞だけを使った。Demo・SRW の賞は入れていない。
- **内訳**（29 本）：
  - 2023 年 12 本：Best Long Paper 2、Outstanding Paper 10。
  - 2024 年 10 本：Best Paper、Best Non-Publicized Paper、Outstanding Paper 4、Evaluation and Model Insight、Resource Paper、Low-Resource Paper、Social Impact。
  - 2026 年 7 本：Best Paper、Outstanding Paper 3、Evaluation and Model Insight、Resource Paper、Social Impact。
- **要旨とタイトル**：Anthology の XML から、受賞 29 本とそれ以外 918 本（2023 年は main、2024・2026 年は long と short の巻）を比べた（`scripts/corpus.py abstracts`）。
- **形式の規定**（2026-12-01 確認）：EACL 2027 の Call for Papers（ARR を使う。long 8 ページ・short 4 ページ、Limitations、倫理の方針、AI の扱い、テーマ）。テンプレートは ACL・EMNLP・NAACL と同じ ARR の `acl_latex.tex`。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 29（受賞すべて） | PDF は aclanthology.org から取り、テキスト化した後に消した。ユーザーが受賞 29 本（約 0.06 GB）を選んだ。`scripts/corpus.py stats` / `families` |
| 精読 | 29（全部） | 精読エージェント 5 体が 5–6 本ずつ読んだ。各エージェントには担当の論文をファイル名で渡し、年と賞の種類を混ぜた。依頼文は `references/analyst_brief.md` を元に EACL 用の観点（ACL・EMNLP・NAACL の受賞論文との違い、言語と人、賞の種類と年による違い）を足したもの |
| 要旨・タイトル | 受賞 29 / それ以外 918 | Anthology の XML の公式の要旨。`scripts/corpus.py abstracts` |
| ほかの学会との比較 | ACL 68 本、EMNLP 60 本、NAACL 35 本 | それぞれのプロファイルを作ったときの受賞論文のコーパスで、同じ指標を数えた |

- **見出し**：ACL のテンプレートは節に番号を付けるので、番号つきの見出しで節を切った。Limitations と Ethics の節は References の前にあれば入る。
- **Anthology の XML の賞**：EACL の `<award>` には `name` が無い年があるので、`load_anthology` は名前が無ければ "Award" とし、`marks` で名前を付ける。

## 限界

- **相関であって因果ではない**。受賞の選考の基準は年と賞の種類で違う（Resource、Low-Resource、Social Impact、Evaluation and Model Insight、Non-Publicized など）。
- **本数が少ない**（29 本、うち 2026 年は 7 本）。割合には ±9–18 ポイント程度の誤差を見込む。
- 2023・2024 年の論文が 22 本を占め、LLM が主流になる前後の書き方が混ざる（LLM の名前を出す論文は 28%で、ACL・NAACL の受賞論文の約 8 割より少ない）。
- 要旨の比較のうち、2023 年は long と short が同じ main の巻に入っている。

## 対象論文（本文を集計し、全部を精読した 29 本）

| # | 年 | 賞 | タイトル | 精読 |
| --- | --- | --- | --- | --- |
| 1 | 2023 | Best Long Paper | [COMPS: Conceptual Minimal Pair Sentences for testing Robust Property Knowledge and its Inheritance in Pre-trained Language Models](https://aclanthology.org/2023.eacl-main.213/) | ✓ |
| 2 | 2023 | Best Long Paper | [WinoDict: Probing language models for in-context word acquisition](https://aclanthology.org/2023.eacl-main.7/) | ✓ |
| 3 | 2023 | Outstanding Paper | [A Human Subject Study of Named Entity Recognition in Conversational Music Recommendation Queries](https://aclanthology.org/2023.eacl-main.92/) | ✓ |
| 4 | 2023 | Outstanding Paper | [Don’t Blame the Annotator: Bias Already Starts in the Annotation Instructions](https://aclanthology.org/2023.eacl-main.130/) | ✓ |
| 5 | 2023 | Outstanding Paper | [Identifying the limits of transformers when performing model-checking with natural language](https://aclanthology.org/2023.eacl-main.257/) | ✓ |
| 6 | 2023 | Outstanding Paper | [Iterative Document-level Information Extraction via Imitation Learning](https://aclanthology.org/2023.eacl-main.136/) | ✓ |
| 7 | 2023 | Outstanding Paper | [LoRaLay: A Multilingual and Multimodal Dataset for Long Range and Layout-Aware Summarization](https://aclanthology.org/2023.eacl-main.46/) | ✓ |
| 8 | 2023 | Outstanding Paper | [LongEval: Guidelines for Human Evaluation of Faithfulness in Long-form Summarization](https://aclanthology.org/2023.eacl-main.121/) | ✓ |
| 9 | 2023 | Outstanding Paper | [NusaX: Multilingual Parallel Sentiment Dataset for 10 Indonesian Local Languages](https://aclanthology.org/2023.eacl-main.57/) | ✓ |
| 10 | 2023 | Outstanding Paper | [PCC: Paraphrasing with Bottom-k Sampling and Cyclic Learning for Curriculum Data Augmentation](https://aclanthology.org/2023.eacl-main.5/) | ✓ |
| 11 | 2023 | Outstanding Paper | [UScore: An Effective Approach to Fully Unsupervised Evaluation Metrics for Machine Translation](https://aclanthology.org/2023.eacl-main.27/) | ✓ |
| 12 | 2023 | Outstanding Paper | [ZELDA: A Comprehensive Benchmark for Supervised Entity Disambiguation](https://aclanthology.org/2023.eacl-main.151/) | ✓ |
| 13 | 2024 | Best Non-Publicized Paper | [Leak, Cheat, Repeat: Data Contamination and Evaluation Malpractices in Closed-Source LLMs](https://aclanthology.org/2024.eacl-long.5/) | ✓ |
| 14 | 2024 | Best Paper | [LOCOST: State-Space Models for Long Document Abstractive Summarization](https://aclanthology.org/2024.eacl-long.69/) | ✓ |
| 15 | 2024 | Evaluation and Model Insight | [Diffusion-NAT: Self-Prompting Discrete Diffusion for Non-Autoregressive Text Generation](https://aclanthology.org/2024.eacl-long.86/) | ✓ |
| 16 | 2024 | Low-Resource Paper | [Quality Does Matter: A Detailed Look at the Quality and Utility of Web-Mined Parallel Corpora](https://aclanthology.org/2024.eacl-long.52/) | ✓ |
| 17 | 2024 | Outstanding Paper | [Centering the Speech Community](https://aclanthology.org/2024.eacl-long.50/) | ✓ |
| 18 | 2024 | Outstanding Paper | [Kardeş-NLU: Transfer to Low-Resource Languages with the Help of a High-Resource Cousin – A Benchmark and Evaluation for Turkic Languages](https://aclanthology.org/2024.eacl-long.100/) | ✓ |
| 19 | 2024 | Outstanding Paper | [MLCopilot: Unleashing the Power of Large Language Models in Solving Machine Learning Tasks](https://aclanthology.org/2024.eacl-long.179/) | ✓ |
| 20 | 2024 | Outstanding Paper | [Semantic Sensitivities and Inconsistent Predictions: Measuring the Fragility of NLI Models](https://aclanthology.org/2024.eacl-long.27/) | ✓ |
| 21 | 2024 | Resource Paper | [M4: Multi-generator, Multi-domain, and Multi-lingual Black-Box Machine-Generated Text Detection](https://aclanthology.org/2024.eacl-long.83/) | ✓ |
| 22 | 2024 | Social Impact | [Sensitivity, Performance, Robustness: Deconstructing the Effect of Sociodemographic Prompting](https://aclanthology.org/2024.eacl-long.159/) | ✓ |
| 23 | 2026 | Best Paper Award | [Humans and transformer LMs: Abstraction drives language learning](https://aclanthology.org/2026.eacl-long.32/) | ✓ |
| 24 | 2026 | Evaluation and Model Insight Award | [Are All Prompt Components Value-Neutral? Understanding the Heterogeneous Adversarial Robustness of Dissected Prompt in LLMs](https://aclanthology.org/2026.eacl-long.374/) | ✓ |
| 25 | 2026 | Outstanding Paper Award | [DivMerge: A divergence-based model merging method for multi-tasking](https://aclanthology.org/2026.eacl-long.337/) | ✓ |
| 26 | 2026 | Outstanding Paper Award | [Emotionally Charged, Logically Blurred: AI-driven Emotional Framing Impairs Human Fallacy Detection](https://aclanthology.org/2026.eacl-long.316/) | ✓ |
| 27 | 2026 | Outstanding Paper Award | [Mind the Gap: Benchmarking LLM Uncertainty and Calibration with Specialty-Aware Clinical QA and Reasoning-Based Behavioural Features](https://aclanthology.org/2026.eacl-long.106/) | ✓ |
| 28 | 2026 | Resource Paper Award | [HarfoSokhan: A Comprehensive Parallel Dataset for Transitions between Persian Colloquial and Formal Variations](https://aclanthology.org/2026.eacl-long.346/) | ✓ |
| 29 | 2026 | Social Impact Award | [DIVINE : Coordinating Multimodal Disentangled Representations for Oro-Facial Neurological Disorder Assessment](https://aclanthology.org/2026.eacl-long.248/) | ✓ |
