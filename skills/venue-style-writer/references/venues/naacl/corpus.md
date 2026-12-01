# NAACL コーパス：対象論文と集計の方法

プロファイル（`profile.md` `structure.md` `style.md` `phrasebook.md`）の数字がどこから来たかと、読むときの注意をまとめる。作成日は 2026-12-01。

## 出典

- **開催**：NAACL は毎年ではない。直近は 2024 年（メキシコシティ）と 2025 年（アルバカーキ）で、**2026 年の回は無い**。次は 2027 年（サンフランシスコ、6 月 1–5 日）。2025 年から、正式名が "Nations of the Americas Chapter of the ACL" に変わった。
- **受賞**：ACL Anthology の XML（`data/xml/2024.naacl.xml` と `2025.naacl.xml`）には、ACL・EMNLP と違って `<award>` が無い。そこで公式の発表から本会議の賞を書き写し、`scripts/corpus.py` の `marks` の `titles` で付けた。
  - 2024 年：公式サイトのニュース（2024-06-19）から張られた発表スライド（Google Slides）。
  - 2025 年：公式ブログの "Announcing the NAACL 2025 Award Winners!"。
  - Demo・Industry・SRW（学生ワークショップ）の賞は外した。

  | 年 | 賞の内訳 | 計 |
  | --- | --- | --- |
  | 2024 | Best Paper 2、Outstanding Paper 6、Theme Track 1、Social Impact 1、Resource 1 | 11 |
  | 2025 | Best Paper 1 + Runner-Up 1、Best Theme Paper 1 + Runner-Up 1、Best Social Impact 1、Outstanding Paper 10、SAC Award 9（分野ごと） | 24 |

  - 35 本すべてを Anthology の論文と照合できた（long 34 本、short 1 本）。
  - long と short の採択は、2024 年が 562 本、2025 年が 718 本。
- **要旨**：Anthology の XML。
- **本文**：aclanthology.org の PDF。
- **形式の規定**（2026-12-01 確認）：
  - NAACL 2027 の Call for Main Conference Papers（投稿するならこの回）
  - NAACL 2024・2025 の Call for Papers
  - ACL Rolling Review の CFP（Limitations、Responsible NLP checklist、AI の利用、匿名性）
  - 賞の選考基準のページは取得していない。

## 何をどう数えたか

| 対象 | 本数 | 方法 |
| --- | --- | --- |
| 本文の統計 | 35（2024 年 11、2025 年 24） | 受賞論文すべて。ユーザーが 35 本（約 0.1 GB）を選んだ。`scripts/corpus.py stats` / `families` |
| 精読 | 35（全部） | 精読エージェント 5 体が 7 本ずつ読んだ。各エージェントには担当の論文をファイル名で渡し、賞の種類と年が混ざるように割り当てた。依頼文は `references/analyst_brief.md` を元に NAACL 用の観点を足したもの（言語の明示、LLM の扱いと判定の検証、注釈と人の参加、Limitations と倫理、著者・年の引用、賞の種類による違い） |
| 要旨の比較 | 1,257 | 受賞 34 本（要旨が XML に無い 1 本を除く）とそれ以外 1,223 本（long と short） |
| タイトルの比較 | 1,280 | 受賞 35 本とそれ以外 1,245 本 |
| ACL・EMNLP との比較 | ACL 2025・2026 の受賞 68 本、EMNLP 2025・2026 の受賞 60 本 | それぞれのプロファイルを作ったときのコーパスで、同じ指標を数えた |

- 本文の抽出は ACL と同じ方法で行った（`../acl/corpus.md`）。
- 付録は References の後ろにあるので入らない。Limitations と Ethical Considerations は References の前にあるので入る。
- 節の見出しの番号が 1 つ抜けている論文が 5 本ある（見出しが段落に入った）。節の分量の数字への影響は小さい。
- PDF はテキスト化と見出しの確認が済んだ後に消した。

## 限界

- **相関であって因果ではない**。分野の偏りを含む（評価・ベンチマーク、文化・多言語、人と LLM の関わりが受賞に多い）。
- **本数が少ない**：35 本は、ほかの学会のプロファイル（60–128 本）の約半分。本文の割合は ±8–15 ポイント程度の誤差を見込む。要旨の比較は受賞が 34 本しかないので、z の値は小さく出る。傾向として読む。
- **年で賞の構成が違う**：2025 年は SAC Award（9 本）があり、2024 年には無い。35 本のうち 24 本が 2025 年。
- 本文の比較は受賞論文の中だけで、通常の採択論文の本文とは比べていない（比べたのは要旨とタイトルだけ）。
- long と short を分けていない（short は 1 本だけ）。

## 対象論文（35 本。全部を精読した）

| # | 年 | 賞 | タイトル | 精読 |
| --- | --- | --- | --- | --- |
| 1 | 2024 | Best Paper | [Evaluating the Deductive Competence of Large Language Models](https://aclanthology.org/2024.naacl-long.476/) | ✓ |
| 2 | 2024 | Best Paper | [Visual Grounding Helps Learn Word Meanings in Low-Data Regimes](https://aclanthology.org/2024.naacl-long.71/) | ✓ |
| 3 | 2024 | Outstanding Paper | [A Pretrainer’s Guide to Training Data: Measuring the Effects of Data Age, Domain Coverage, Quality, & Toxicity](https://aclanthology.org/2024.naacl-long.179/) | ✓ |
| 4 | 2024 | Outstanding Paper | [Defining and Detecting Vulnerability in Human Evaluation Guidelines: A Preliminary Study Towards Reliable NLG Evaluation](https://aclanthology.org/2024.naacl-long.441/) | ✓ |
| 5 | 2024 | Outstanding Paper | [LM-Infinite: Zero-Shot Extreme Length Generalization for Large Language Models](https://aclanthology.org/2024.naacl-long.222/) | ✓ |
| 6 | 2024 | Outstanding Paper | [R-Tuning: Instructing Large Language Models to Say ‘I Don’t Know’](https://aclanthology.org/2024.naacl-long.394/) | ✓ |
| 7 | 2024 | Outstanding Paper | [Teaching Language Models to Self-Improve through Interactive Demonstrations](https://aclanthology.org/2024.naacl-long.287/) | ✓ |
| 8 | 2024 | Outstanding Paper | [Unlocking Emergent Modularity in Large Language Models](https://aclanthology.org/2024.naacl-long.144/) | ✓ |
| 9 | 2024 | Resource | [Exploring Cross-Cultural Differences in English Hate Speech Annotations: From Dataset Construction to Analysis](https://aclanthology.org/2024.naacl-long.236/) | ✓ |
| 10 | 2024 | Theme Track | [Grammar-based Data Augmentation for Low-Resource Languages: The Case of Guarani-Spanish Neural Machine Translation](https://aclanthology.org/2024.naacl-long.354/) | ✓ |
| 11 | 2024 | Social Impact | [Understanding the Capabilities and Limitations of Large Language Models for Cultural Commonsense](https://aclanthology.org/2024.naacl-long.316/) | ✓ |
| 12 | 2025 | Best Paper Runner-Up | [REL-A.I.: An Interaction-Centered Approach To Measuring Human-LM Reliance](https://aclanthology.org/2025.naacl-long.556/) | ✓ |
| 13 | 2025 | Best Paper | [The BiGGen Bench: A Principled Benchmark for Fine-grained Evaluation of Language Models with Language Models](https://aclanthology.org/2025.naacl-long.303/) | ✓ |
| 14 | 2025 | Outstanding Paper | [A Logical Fallacy-Informed Framework for Argument Generation](https://aclanthology.org/2025.naacl-long.374/) | ✓ |
| 15 | 2025 | Outstanding Paper | [ACCORD: Closing the Commonsense Measurability Gap](https://aclanthology.org/2025.naacl-long.193/) | ✓ |
| 16 | 2025 | Outstanding Paper | [DrawEduMath: Evaluating Vision Language Models with Expert-Annotated Students’ Hand-Drawn Math Images](https://aclanthology.org/2025.naacl-long.352/) | ✓ |
| 17 | 2025 | Outstanding Paper | [How Good Are LLMs for Literary Translation, Really? Literary Translation Evaluation with Humans and LLMs](https://aclanthology.org/2025.naacl-long.548/) | ✓ |
| 18 | 2025 | Outstanding Paper | [IrokoBench: A New Benchmark for African Languages in the Age of Large Language Models](https://aclanthology.org/2025.naacl-long.139/) | ✓ |
| 19 | 2025 | Outstanding Paper | [Is your benchmark truly adversarial? AdvScore: Evaluating Human-Grounded Adversarialness](https://aclanthology.org/2025.naacl-long.27/) | ✓ |
| 20 | 2025 | Outstanding Paper | [Learning vs Retrieval: The Role of In-Context Examples in Regression with Large Language Models](https://aclanthology.org/2025.naacl-long.417/) | ✓ |
| 21 | 2025 | Outstanding Paper | [Multi^3Hate: Multimodal, Multilingual, and Multicultural Hate Speech Detection with Vision–Language Models](https://aclanthology.org/2025.naacl-long.490/) | ✓ |
| 22 | 2025 | Outstanding Paper | [NLI under the Microscope: What Atomic Hypothesis Decomposition Reveals](https://aclanthology.org/2025.naacl-long.130/) | ✓ |
| 23 | 2025 | Outstanding Paper | [PeerQA: A Scientific Question Answering Dataset from Peer Reviews](https://aclanthology.org/2025.naacl-long.22/) | ✓ |
| 24 | 2025 | Best Theme Paper Runner-Up | [Developing multilingual speech synthesis system for Ojibwe, Mi’kmaq, and Maliseet](https://aclanthology.org/2025.naacl-short.69/) | ✓ |
| 25 | 2025 | Best Social Impact | [FLEURS-ASL: Including American Sign Language in Massively Multilingual Multitask Evaluation](https://aclanthology.org/2025.naacl-long.314/) | ✓ |
| 26 | 2025 | Best Theme Paper | [WorldCuisines: A Massive-Scale Benchmark for Multilingual and Multicultural Visual Question Answering on Global Cuisines](https://aclanthology.org/2025.naacl-long.167/) | ✓ |
| 27 | 2025 | SAC Award (Low-resource) | [Advancing MoE Efficiency: A Collaboration-Constrained Routing (\texttt{C2R}) Strategy for Better Expert Parallelism Design](https://aclanthology.org/2025.naacl-long.347/) | ✓ |
| 28 | 2025 | SAC Award (Speech) | [Behavior-SD: Behaviorally Aware Spoken Dialogue Generation with Large Language Models](https://aclanthology.org/2025.naacl-long.484/) | ✓ |
| 29 | 2025 | SAC Award (Summarization) | [Coverage-based Fairness in Multi-document Summarization](https://aclanthology.org/2025.naacl-long.494/) | ✓ |
| 30 | 2025 | SAC Award (Generation) | [Decoding Speculative Decoding](https://aclanthology.org/2025.naacl-long.328/) | ✓ |
| 31 | 2025 | SAC Award (Language Modeling) | [In-Context Learning with Long-Context Models: An In-Depth Exploration](https://aclanthology.org/2025.naacl-long.605/) | ✓ |
| 32 | 2025 | SAC Award (Linguistic Theories) | [Language Models Largely Exhibit Human-like Constituent Ordering Preferences](https://aclanthology.org/2025.naacl-long.126/) | ✓ |
| 33 | 2025 | SAC Award (Special Theme) | [Meta-Cultural Competence: Climbing the Right Hill of Cultural Awareness](https://aclanthology.org/2025.naacl-long.408/) | ✓ |
| 34 | 2025 | SAC Award (Interpretability) | [On Behalf of the Stakeholders: Trends in NLP Model Interpretability in the Era of LLMs](https://aclanthology.org/2025.naacl-long.29/) | ✓ |
| 35 | 2025 | SAC Award (Resources and Evaluation) | [Unifying AI Tutor Evaluation: An Evaluation Taxonomy for Pedagogical Ability Assessment of LLM-Powered AI Tutors](https://aclanthology.org/2025.naacl-long.57/) | ✓ |
