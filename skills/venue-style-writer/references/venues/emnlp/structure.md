# EMNLP の構成の型：物語の設計と節ごとの型

数字の根拠は 3 種類ある（詳細は `corpus.md`）。英語の型の文は `phrasebook.md` にある。ACL と共通する部分は `../acl/structure.md` にも詳しい。

- EMNLP 2025・2026 の受賞論文 60 本の本文の集計。「60 本中」か「%」で示す。
- 精読した 40 本の段落単位の分析。「x/40」で示し、バッチ（8 本）ごとなら「x/8」と書く。
- main の巻の要旨・タイトルの比較（受賞 96 本 vs それ以外 4,417 本）。

## 目次

0. 物語の設計（書く前に埋める）
1. タイトル
2. 要旨
3. 序論
4. 関連研究
5. 手法・データ
6. 実験・分析
7. 結論・Limitations・倫理
8. 図とキャプション
9. 論文の種類と賞による変形
10. 紙面の配分

---

## 0. 物語の設計（書く前に埋める）

EMNLP の受賞論文は、精読した 40 本の多くが **「問いの転換」か「通念の検証」** として組まれていた。どちらも、代わりの説明を統制で消し、主張の範囲を Limitations で正確に切る。文を書く前に、次の表を埋める。

| # | 項目 | 書き方 | 受賞論文での頻度 |
| --- | --- | --- | --- |
| 1 | 一文要約 | "We show that [finding about language / models], which [revises / explains] [prior view], and we [release / recommend] [artifact / practice]." | — |
| 2 | 中心の問い | 古い問いを新しい問いに入れ替える（"[old question]?" → "[new question]?"）か、通念を検証する（"Is [effect] due to [factor]?"）。問いは 1 文の疑問文にする | 序論に疑問文 37%。RQ の明示 20% |
| 3 | 借りる他分野の枠組み | 言語学・翻訳学・心理学・認識論・法・神経科学など。設計の原理か、解釈の物差しとして使う。概念は具体例 1 つで定義する | 精読でバッチごとに 5–6/8 |
| 4 | gap の証拠 | 先行研究の前提の指摘、評価の欠陥（何を測っていないか）、資源の不足、自前の観察 | 前提の指摘が最多、評価の欠陥・資源の不足が続く |
| 5 | 名前を付ける現象 | "We refer to this failure mode as [term]." 序論で名付け、見出しと Limitations で同じ語を使う | あるバッチで 7/8 |
| 6 | 代わりの説明と統制 | 「もし [代わりの説明] が原因なら、[操作] で差が消えるはず」→ 結果 → 棄却。同じ内容の入力どうしの比較、長さ・頻度をそろえた部分集合、ランダムな対照 | 受賞論文の多数 |
| 7 | 言語と人 | 対象の言語（英語だけでも明示）、注釈者・参加者（人数・属性・報酬・一致度・倫理審査）、LLM の判定の検証 | — |
| 8 | 主張の範囲 | 何を示し、何を示さないか。「[結果] は [X] として読むべきで、[Y] ではない」 | 2026 年の受賞論文に多い |

## 1. タイトル

| 型 | 受賞論文 | 例の構造 |
| --- | --- | --- |
| 名前: 説明 | 46%（それ以外 56%、z = −2.0） | [Name]: [What it does / measures] |
| 主張の文 | 精読で数本（People's Choice、分析の論文） | "[Operation] Has [Minimal / Large] Impact on [Task]"、"[A] Depends on [B]" |
| 問い | 5.2%（それ以外 2.7%、傾向） | "[Generative or Discriminative]? Revisiting [X]"、"Can [Models] [Y]?" |
| 引用句・修辞 | 少数 | "Beyond '[quoted phrase]': [Description]" |

- コロン（64% vs 72%）、*via / through*（7% vs 14%）、タイトルに LLM（33% vs 40%）は、受賞論文でやや少ない。長さの中央値は 10 語。
- 2–3 案を出す：(a)「名前: 説明」、(b) 主張・問いの型、(c) 発見をそのまま書いた型。

## 2. 要旨

**数字**：語数の中央値は 162（p10–p90 は 123–207）、精読では 5–9 文。疑問文を入れる要旨はほとんど無い。

| 文 | 働き | 注意 |
| --- | --- | --- |
| S1 | 文脈 | 文脈から入るのが多数。**We から入る要旨**は受賞で 11.5%（それ以外 4.8%） |
| S2 | 限界・前提・問い | 既存研究の限界か前提を 1 文で。文頭の *However,* は受賞で少ない（22% vs 31%） |
| S3 | 提案・研究の設計 | *we introduce* が中心（精読のあるバッチで 6/8）。**受賞論文は *we propose* が少ない（28% vs 43%、z = −2.9）** |
| S4–S5 | 発見 | 数値を入れる要旨は 30%（差なし）。発見を言葉で言い、条件を添える。*surprisingly* は受賞で多い（3.1% vs 0.9%） |
| S6 | 意義 | 意義の文で終える（あるバッチで 6/8）。コードのリンクは受賞で少ない（10% vs 19%）。投稿版は匿名のリンクにする |

- 受賞の要旨に少ない語：*we propose*、*extensive experiments*（3% vs 11%）、*mechanism*（4% vs 12%）、*utilize*、*state-of-the-art*（8% vs 15%）、*novel*（10% vs 17%）、*module*。log-odds で見ると *demonstrate, baselines, datasets, knowledge, structural, reducing, leading, failure, rely, designed, furthermore, strong, real-world, outperforms*。
- 受賞の要旨に多い語：*expressions, variation, randomly, conformal, methodological, hypotheses, reliably, dialect, tone, theories, fairness, disparities, explanation, pragmatic, speech, analyses, suggesting*。→ **仮説・理論、言語の変異と話者、公平性、測定の信頼性** の語彙で書く。

## 3. 序論

**数字**：語数の中央値は 544（p25–p75 は 416–669）で、本文の 12%。このスキルの 7 学会で最も短い（ACL 612、ICLR 688）。精読では 3–6 段落。平均文長は 25.2 語。

| 段落 | 働き | 型 |
| --- | --- | --- |
| P1 | 文脈・タスク | タスクの定義、具体例 1 つ（思考実験で始める論文もある）、分野の通念 |
| P2 | 前提・限界 | 先行研究が置く前提、評価が測っていないこと、2 つの系統のどちらも [X] を使わない（"Two lines … but neither exploits …"） |
| P3 | 問い・仮説 | 疑問文の問い（独立の行・斜体も）、"We hypothesize that …"、"[Concrete example] leads to our central question: …?" |
| P4 | 研究の設計 | "In this work, we …"。比較が満たすべき要件を列挙し、設計がそれを満たすと言う（"To support [claim], a comparison needs to [r1], [r2], [r3]. Our design meets these by …"） |
| 列挙 | 貢献・発見・性質 | 精読で約 2/3 が番号か箇条書きで列挙する。列挙するものは論文の種類で分かれる：手法は貢献、分析は発見、資源は成果物と性質。項目は 3。Q→A の形（"[Dimension]: [question]? We find …"）もある |

**序論で控えること**：
- 論文構成の段落（精読で 0）
- 4 項目以上の貢献
- *novel* と "the first" の多用（2025 年の受賞論文に多かったが、2026 年は減っている）

## 4. 関連研究

**数字**：独立した節がある論文（56 本）で、語数の中央値は 397（p25–p75 は 303–539）。本文の 9%。平均文長は 23.6 語。

- **位置**（60 本中）：序論の直後 72%、実験の後（結論の前）22%、独立した節なし 7%。
  - 分析・理論・評価方法の論文は序論の直後に置く。
  - 手法・システムの論文、とくに 2026 年の Outstanding は、終盤に置く例があった。
  - **関連研究を付録だけに置くと査読なしで不採択になりうる**（ARR）。
- 太字の run-in で 2–4 の話題に分ける（2026 年の受賞論文に多い）。
- **各段落を本研究との差分で締める**（精読でほぼ全部）：
  - "In contrast, we …"
  - "Our work is complementary to …"
  - "These methods change [aspect], but [our component] stays the same."
- **関連研究の節そのものを gap の証明にする**：先行研究の分類の各段落を、同じ型の文（「ただし [X] は変わらない」）で締める。
- 最も近い研究は著者名を主語にして、違いを列挙する（"Closest to our setting, \citet{x} … Our work differs in (i) …, (ii) …"）。同時期の研究は "Concurrently, …" で受け、補完の関係を言う。

## 5. 手法・データ

**数字**：語数の中央値は 1,425（p25–p75 は 817–1,870）で、本文の 31%。平均文長は 21.8 語。

- **データの作り方**：
  - 出典、選択の基準、件数を書く。
  - 注釈・書き換えの手順を書く：誰が（母語話者・専門家・クラウド）、何人で、報酬はいくらで、倫理審査はどうしたか。
  - 一致度を書く（Cohen / Fleiss の κ、Krippendorff の α）。
  - 受賞論文でも、報酬と倫理審査を本文に書くのは少数だった。倫理の節か本文に必ず書く。
- **用語を定義する**：中立な用語を引用つきで定義し、別の用語との違いを言う（"We adopt [term] as a deliberately neutral label covering [range]"）。
- **鍵となる洞察を 1 文で**（手法の論文）："The key idea is that …"、"We argue that …"。
- **素朴な代案を先に退ける**："Why [chosen design] rather than [simpler alternative]? … Section [n] tests this alternative directly."
- **理論**（10%）は、直観 → 形式化 → 平易な読みの順で書き、厳密な部分と外挿の部分を書き分ける（"The correspondence holds exactly at […]; using it at […] is a heuristic extension."）。
- **LLM の設定**：モデル名と版（日付）、温度、プロンプト（付録）、採点・生成の回数を書く。プロンプトの詳細を書く論文は 82%。

## 6. 実験・分析

**数字**：語数の中央値は 1,461（p25–p75 は 1,151–1,818）で、本文の 31%。独立した分析の節（33% の論文）は 656 語。平均文長は 21.2 語。

- **疑問文の見出し → 条件つきの予測 → 結果 → Takeaway**：
  - "**Is [effect] due to [factor]?** If [factor] were responsible, then [manipulation] should [bring the gap to reference level]. [Result]. [Factor] alone therefore cannot account for [effect]."
  - 表に「答える問い」の列を置くこともある。
- **既存の説明を 1 つずつ退ける**：(i)(ii)(iii) と予告し、予測 → 結果 → 棄却を繰り返す。新しい説明が「消去法で残ったもの」として説得力を持つ。
- **相関から介入へ進む**："The link observed so far is correlational; we next manipulate [A] directly."
- **発見を見出しの文にする**（あるバッチで 6/8）。発見ごとに "Takeaway [N]." や "Implications:" を添える型もある。
- **主な数値は本文に書く**（精読で多数。表だけに任せない）。
- **検定**：受賞論文の 37% が書く（並べ替え検定、ブートストラップ、信頼区間）。"significant" は検定した差だけに使う。
- **人手評価**（42%）：人数・属性・一致度を書く。
- **LLM を判定に使う場合**：人との一致（κ / α / r / ICC）を本文で示す。精読で、判定に LLM を使った論文の約半数が示していた。
- **不利な結果を書く**："[Intervention] restores [metric] only in part and only for [subset], which leaves [direction] to future work."
- **費用を正直に出す**：1 ステップあたりの負担を書き、総量で取り返せるかを示す。

## 7. 結論・Limitations・倫理

**結論**
- 語数の中央値は 121（p25–p75 は 96–167）。見出しは Conclusion が最多（48 本）。今後の課題は Limitations の節に回す論文が多い（結論で今後に触れるのは 22%）。
- 1 文目で「[A] での一致・成功は [B] を意味しない」と結論を言い切り、最後に問題の捉え直しで締める型が効く。

**Limitations**（必須。結論の後・参考文献の前。番号なし。ページ数に数えない）
- 93% が持つ。語数の中央値は 219（140–300）で、ACL（175 語）より長い。
- **新しい結果を入れない**（規定。入れると査読なしで不採択）。
- **型は「限界 → 示されないこと → 影響の向き → 今後」**。2026 年の受賞論文は、主張の範囲を "should be read as [X], not [Y]" で切る。
  - 範囲："We restrict our study to [setting] in order to [enable control]; consequently, our results do not show that [generalization]."
  - 言語："All [data] are in [English / varieties]; the findings may not transfer to other languages or varieties."
  - 前提："[Method] relies on [assumption]; when [condition], as can happen for [case], it may [failure]."
  - 交絡："Differences between [A] and [B] may partly reflect [confound]. We reduce this risk by [mitigation]; a cleaner test would use [stricter control]."
  - 版："Our results concern [model versions] as of [date]; newer versions may behave differently."
- **影響の向き（過大か過小か）を書く**論文は少数だが、最も良い手本になる。
- **真似しない**：長所から入る、あいまいな 1 項目だけ、限界を挙げた直後に打ち消す防御型（受賞論文にもあった）。

**倫理の節**（`\section*{Ethical Considerations}`。任意だが 52% が置き、2026 年に増えている）
- 人のデータ、社会的な属性（方言・人種・障害・性別）、医療、二重利用の恐れがあれば置く。
- 型：
  - 害を具体的な人に対応づける。
  - してはいけない推論を名指しする（"Differences we observe for [group variable] should not be read as attributes of [group] itself."）。
  - 二重利用の道を書く。
  - 緩和策を書く。
- 定型の「害は見込まない」で終えない。

## 8. 図とキャプション

- キャプションの数は中央値 8（5–11）、語数の中央値は 31。
- Fig. 1 は 1 ページ目が 52%。役割は、現象（上段）と説明（下段）、具体例 1 つ、比較の設計。
- 表に「答える問い」の列や、成果物の一覧を置く論文がある。

## 9. 論文の種類と賞による変形

| 種類 | 骨格 | 精読で見た例（`corpus.md`） |
| --- | --- | --- |
| **分析・解釈** | 問いの転換か通念の検証 → 他分野の枠組み → 仮説 → 統制で代わりの説明を消す（疑問文の見出しと Takeaway）→ 発見を見出しの文に → 範囲を切る Limitations | Causal Interventions Reveal Shared Structure Across English Filler–Gap Constructions、Double Trouble、When Must Faithful Chain-of-Thought Fail?、Mind the Value-Action Gap、Whether LLMs Can Navigate Beliefs and Facts Depends on How You Phrase It |
| **評価方法・ベンチマーク** | 既存の評価が測っていないこと → 比較が満たすべき要件 → 設計 → 何がまだ解けないか → 人との一致で妥当性を示す | Rethinking the Evaluation of Efficiency Methods for Multi-Agent Systems、UReason、LingGym、AccessEval、Analyzing Uncertainty of LLM-as-a-Judge |
| **資源** | 規模よりも難しさと使い道を前に出す → 作り方（段階ごとの件数）→ 品質の数値 → 再利用の道（小さなモデルを作れる、など） | Infini-gram mini、Omnilingual MT、D3-Gym、Autoformalization in the Wild |
| **手法** | 2 つの系統のどちらも [X] を使わない → 失敗に名前 → 鍵となる洞察を 1 文で → 素朴な代案を先に退ける → 費用と得失を正直に → 理論の裏づけ（下界・恒等式） | Don't Read Everything、Accelerating Constrained Decoding with Token Space Compression、OptiMer、MiCRo |
| **社会的影響** | 害を具体的な人に対応づける → 監査（数えた事実）→ 統制した比較 → 倫理の節を厚く | AccessEval、Clinically Grounded Privacy Evaluation of Medical LMs |
| **テーマ** | 学際的な枠組み → RQ → 実務上の含意 → 倫理 | InterIDEAS、Beyond "To whom it may concern" |

**賞による違い**（精読の範囲。各賞の本数が少ないので傾向として）：

| 賞 | 書き方の特徴 |
| --- | --- |
| Best | 概念を具体例 1 つで定義する。規模の数値と公開物を前に出す |
| Outstanding | 概念の区別、統制、範囲の精密さ。貢献を明示する |
| Resource | 規模より難しさを前に出す |
| Theme | RQ、実務上の含意、倫理が厚い |
| Social Impact | 害を具体的な人に対応づける |
| People's Choice | 主張をそのまま書いたタイトル |
| SAC Highlight | 型どおりで、主張の限定が薄く、Limitations が防御的なものもある（真似しない） |

## 10. 紙面の配分

long は本文 8 ページ（採択版 9）。Limitations、倫理、参考文献、付録は数えない。下の語数は **散文だけ** の中央値で、合計は約 4,650 語（p10–p90 は 3,960–5,240）。

| 節 | 語数の中央値（p25–p75） | 本文に占める割合 |
| --- | --- | --- |
| 要旨 | 162（公式の要旨） | 4% |
| 序論 | 544（416–669） | 12% |
| 関連研究 | 397（303–539） | 9% |
| 手法・データ | 1,425（817–1,870） | 31% |
| 実験 | 1,461（1,151–1,818） | 31% |
| 分析（独立の節がある場合） | 656（569–1,011） | 15% |
| 結論 | 121（96–167） | 3% |
| Limitations | 219（140–300） | 5%（ページ数に数えない） |
| 倫理（ある場合） | 95（61–169） | 2% |

- 最も多い並びは「序論 → 関連研究 → 手法 → 実験 → 結論」（12 本）、次が「序論 → 手法 → 実験 → 関連研究 → 結論」（6 本）。
- 95% の論文が本文から付録を参照する。付録に送るのは、プロンプト全文、注釈の手引き、追加のモデル・言語の結果、統計の詳細。
- 査読者は付録を読まなくてよいので、主張を支える数値と統制は本文に残す。
