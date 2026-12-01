# NAACL の文体：語の選び方・論証の運び・リズム

数字の出典は `corpus.md` にある。

- 本文の数字：NAACL 2024・2025 の受賞論文 35 本（「35 本中」「%」）。
- 精読の数字：35 本を 7 本ずつ 5 つのバッチで読んだ（「x/7」はバッチの中の本数）。
- 要旨の比較：受賞 34 本 vs それ以外 1,223 本。受賞が少ないので z の絶対値は小さく出る。z が負なら、受賞で少ない。
- **すべて相関**。分野の偏り（評価・ベンチマーク、文化・多言語、人と LLM の関わりが受賞に多い）も含む。

ACL・EMNLP の `style.md` と重なる所が多い。違いが大きいのは 2.1（測る道具の検証）、3（ヘッジの位置）、7（人の参加の書き分け）。

## 目次

1. 語の選び方
2. 論証の運び
3. 主張の強さ（範囲・ヘッジ・強調）
4. リズム（文と段落の長さ）
5. 人称・態・時制
6. 引用と相互参照
7. 言語・人・LLM の書き方
8. 再現性

---

## 1. 語の選び方

### 1.1 受賞の要旨で少ない語・形

| 語・形 | 要旨での使用（受賞 / それ以外） | z | 代わりに |
| --- | --- | --- | --- |
| novel | **0% / 28%**（公式の要旨が無い 1 本は PDF の要旨で使っていた。35 本中 1 本） | −3.6 | 何が新しいかを名詞で言う（"the first benchmark of [X] in [language]"、"a measure that [does Y]"）。新規性は対象を限って 1 回だけ |
| we propose | 18% / 38% | −2.4 | *we introduce / we present / we show / we find*、または問い・発見を主語にする |
| enhance | 9% / 24% | −2.1 | 何がどう変わるか |
| strategy | 3% / 15% | −2.0（傾向） | 何をするかを動詞で |
| extensive experiments | 0% / 10% | −1.9（傾向） | 評価の範囲を具体的に（"across [N] languages and [M] models"） |
| framework | 9% / 22% | −1.8（傾向） | 何をするものかを名詞で |
| utilize / employ | 6% / 18% | −1.8（傾向） | *use* |
| Specifically, | 0% / 9% | −1.8（傾向） | 文頭で使わず、具体を直接書く |
| significantly | 6% / 17% | −1.7（傾向） | 検定したときだけ（3 節） |

log-odds で受賞の要旨に少なかった語：*novel, task, methods, extensive, method, specifically, propose, framework, significantly, fine-tuning, accuracy, prompt, scenarios, strategy, proposed, strong, demonstrate, leveraging, achieves, improving, outperforms, enhance*。
- → 「新しい手法を提案し、広範な実験で性能の向上を示す」という言い回しが、受賞の要旨では少ない。

### 1.2 受賞の要旨に多い語・形

- log-odds で多かった語：*tested, collect, cultural, cultures, measure, whether, dialogues, annotated, annotations, examine, indicate, factors, align, scientific, release, internal, help*。
  - → 受賞の NAACL 論文は、**何を集め、何を測り、何を確かめたか**（collect / measure / examine / whether）を、文化・注釈・人の語彙で言う。
- 数値を含む要旨：29% vs 21%。ただし精読では、性能の数値を入れるのは手法・効率の論文だけで、分析・資源・position の論文は規模の数（件数、言語数）だけか、数値なし。
- We から始まる要旨：12% vs 9%。
- **タイトル**：
  - 動名詞で始まるタイトルが多い（31% vs 17%、z = +2.3）："Evaluating …"、"Teaching …"、"Understanding …"、"Unifying …"、"Developing …"。何をする研究かを動詞で言う型。
  - コロンのあるタイトル 69% vs 56%。ただし「名前: 説明」は差が無い（43% vs 43%）。「標語・主張: 説明」「時代の枠（in the Era of LLMs）」「ジャンルを名乗る（An In-Depth Exploration、Trends in …）」もある。
  - 問いのタイトルは 2025 年に増えた（"Is your benchmark truly adversarial?"、"How Good Are LLMs for …, Really?"）。

### 1.3 本文で控えめにする語

受賞論文の 1,000 語あたりの p90 を超えたら、多いと考える。

| 語 | p90 | 使う論文 | 補足 |
| --- | --- | --- | --- |
| *utilize / employ* | 2.6 | 74% | *use* で足りる |
| *approach* | 2.0 | 91% | |
| *achieves* | 1.7 | 83% | |
| *strategy* | 1.7 | 46% | |
| *significantly* | 1.3 | 71% | 検定が無いなら使わない |
| *framework* | 1.0 | 60% | ACL（69%）・EMNLP（73%）より少ない |
| *enhance* | 1.0 | 57% | |
| *very / quite / really* | 0.9 | 71% | 数値で言う |
| *Specifically,* | 0.9 | 66% | |
| *we propose* | 0.8 | 46% | ACL 60%・EMNLP 57% より少ない |
| *novel* | 0.5 | 40% | 要旨では 0 本 |
| *state-of-the-art* | 0.5 | 37% | |

- 誇張語（*groundbreaking, revolutionize, unprecedented, pivotal*）は精読でほぼ 0。*remarkable*（29%）、*delve*（11%）、*meticulous / exceptional / transformative / paving the way* は受賞論文にもあったが、精読で「数値で言えることを形容詞で言っている」弱点とされた。
- 強調の副詞の連発（*uniquely, rigorously, crucially, remarkably, interestingly*）、口語（*Obviously*）、慎重な調子の中の不用意な断定（"there is no doubt"、"clearly better"）も真似しない。
- *surprisingly* は 40% の論文が使う。予想外の結果に 1 回だけ旗を立てる（精読のバッチで 5/7）。

### 1.4 主張の動詞

- *we observe* が 80% の論文、*we present* が 66%、*we introduce* が 51%、*we show (that)* が 51%、*we propose* が 46%。*we find* で始まる文も多い。
- 観察は *we observe / find*、解釈は *suggest / indicate*、原因の推定は *we conjecture / speculate / hypothesize / attribute*、意義は *highlight / underscore*。
- データ・資源には *collect / build / curate / release / contribute*、評価方法には *measure / quantify / define*。

## 2. 論証の運び

### 2.1 測る道具を先に検証してから、結果を語る

評価方法・資源・分析の論文が多い NAACL の受賞論文で、最も目立った型（精読の 4 つのバッチで、評価や判定に人・LLM を使う論文のほぼ全部）。

- **LLM の判定を人で較正する**：判定役（LLM、自動指標）を人の判断と比べ、一致の数値（κ / α / ρ / 正解率）を示してから使う。
  - "To validate [judge], [N] [annotators] labeled a random sample of [N] items, stratified by [condition]. [Judge] agreed with humans at [statistic] = [value], whereas [baseline judges] did not. We therefore rely only on [judge] in what follows."
  - 合わなかった結果も、そのまま報告する（「LLM の判定は信頼できない」という否定的な結果）。そのときは人の判断だけに基づくと書く。
  - 3 重の検証（人の多数決との一致、注釈者どうしの一致、不一致の中身の分析）まですると、査読の疑問に先回りできる。
- **自動の指標が人と合わないことを、指標を選んだ理由にする**（ROUGE や BERTScore が合わない、など）。
- **ベンチマーク自体の妥当性を測る**：人との相関、偏りの検査、問いの難しさの分布。
- **判定役を選んだ理由を書く**："We use [judge] because (i) it was trained for evaluation, (ii) it correlates with humans in prior work, and (iii) it is not from any model family under evaluation."

### 2.2 他分野の枠組みを、比べる物差しとして借りる

- 精読のバッチごとに 6–7/7 が、他分野の枠組みを論証の骨格に使っていた：認知科学（推論課題）、HCI・心理言語学、心理測定（項目反応理論）、学習科学、会話分析、翻訳研究、事象意味論、社会言語学、社会科学の文化の概念、計算機アーキテクチャ。
- 借り方は、**「理論の概念 → この課題で観察できる基準」と、操作化の 1 文を必ず添える**："[Principle] ([cite]): [the agent] should [behavior]. In [our task], this is realized when [observable criterion]."
- 人の能力・行動を物差しにする（人の正答率、人の選好、母語話者の判断）と、モデルの「ずれ」が読者に伝わる。Best の論文に多い。
- 対立する 2 つの説明を「どちらか」ではなく連続体の上に置き、要因でずらせると主張する型もある。
- 有名な思考実験を拡張し、選択肢を 1 つずつ消して立場に至る（position の論文）。

### 2.3 gap は自前の証拠で立てる

- **分野の監査**：母数から追える数値で「軽視されてきた」を示す（"we surveyed [N] [items] … only [p%] …; among those, [q%] …"）。
- **予備調査**：問題の実在を割合で示す（"In a preliminary study of [N] items, we find that [P%] show [failure]"）。
- **玩具の例・架空の数値例**：既存の指標が区別できないものを 3 つ並べ、提案の物差しなら区別できると見せる。数式より先に直観で納得させる。
- **先行研究を試した結果**："Following [prior work], we ran a pilot study … and, surprisingly, found that [simple baseline] outperforms [prior method]."
- 精読のあるバッチでは、Outstanding の 4 本すべてが自前の証拠で gap を立てていた。gap を自前の証拠で立て終えた論文ほど、関連研究を終盤に回す（`structure.md` 4）。

### 2.4 代わりの説明を消し、予測を先に書く

- 精読のあるバッチでは 7/7 が、代わりの説明を消す設計を持っていた：最小対、1 軸ずつのアブレーション、base と Instruct の対、合成データと自然データ、層化抽出、別の判定役への替え。
- **ランダムな対照群で帰無分布を作る**：「集団の差は個人差の偶然では」という反論に、ランダムに組んだ注釈者群との差を σ で示して答える（文化の論文）。
- **交絡を 1 文の問いで立ててから、部分集合で除く**："Could [difference] be explained by [confound]? To check, we re-evaluate on [subset where the confound is absent]."
- **代理変数は序論で先に譲歩する**："Following prior work, we use [observable proxy] as a stand-in for [construct]. We recognize that this proxy cannot capture [complexity]; it nonetheless provides a tractable starting point."
- **推測を書いたら、すぐ検証を置く**："One possible explanation is that [mechanism]. To test this, we [follow-up experiment], and find that [result]."
- **予測を先に書く**："If [variant A] outperforms [baseline], we can infer that [effect arises at stage X]; if [variant B] performs on par, [the effect arises at stage Y]."
- **混同された 2 つの要因を分ける**："To separate [A] from [B], we hold [A] fixed while varying [B], and vice versa."
- **仮説が外れたら正面から書く**："contrary to our hypotheses …"。外れた結果を、論文の意外な発見として結論まで運ぶ。
- 代わりの説明を消す実験は、節として独立させる（Outstanding に多い）。

### 2.5 発見を見出しの文にし、問いを背骨にする

- 結果の段落の見出しを主張の文か問いにする（精読のバッチごとに 4–5/7）。見出しだけを読めば、発見の要約になる。
- 序論の RQ を、関連研究の小見出し → "Results: …?" → Discussion の小見出しとして繰り返すと、読者が迷わない。
- 序論の発見の予告と、結果の見出しの言い回しをそろえる。
- 資源の論文は、節ごとの "Summary:" や "Takeaways" で発見をまとめる。分析の論文は、発見ごとに実務者への推奨（命令形）を添える型もある。

### 2.6 規範の物差しを先に書く（社会的影響・文化の論文）

- "Ideally, a [property]-aware model should [behavior] for every [group]; a gap across [groups] would instead indicate [bias]."
- 理想の振る舞いを結果の前に定義すると、偏りの主張が「理想からのずれ」として明確になる。発見ごとに「証拠 → 原因（ヘッジ）→ 緩和策」を付ける。

## 3. 主張の強さ（範囲・ヘッジ・強調）

- ヘッジ語は 1,000 語あたり **3.75**（p10–p90 は 1.7–6.1）で、このスキルの 9 学会で最も多い（ACL・EMNLP 3.0、ICCV 0.9）。強調語は 3.6（2.1–5.2）。
- **ただし、精読の 5 つのバッチすべてで、測った数値・傾向は言い切っていた。** ヘッジは決まった場所に集中する：
  1. 観察の原因の推定："we conjecture / speculate / hypothesize that"、"One possible explanation is"、"likely due to"
  2. 構成概念の限定："quality" や "understanding" を、分類器の判定や操作化の意味だけで使うと断る
  3. 先行性の主張："To our knowledge"、"one of the first"（先行性を主張した論文はすべてヘッジしていた）
  4. 一般化の範囲："in [language]"、"within [domain]"、"care should be taken in generalizing"
  5. 意義・規範の主張："We believe"（多用は弱点）
- ヘッジが多いのは、分析・position・評価方法の論文（モデルの中身を見られないまま原因を推定するから、人についての理論を AI に移すから）。手法・効率の論文は少ない。
- **検定の無い *significantly***：71% の論文が使うが、検定は 20%。検定した差だけに使い、検定名と一緒に書く（"paired bootstrap, p < 0.001"）。それ以外は数値か *substantially* で書く。
- 全称（"all models fail"）を避け、何本中何本、どの言語で、と書く。

## 4. リズム（文と段落の長さ）

| 節 | 平均文長の中央値（語） | 12 語未満の文 | 35 語を超える文 |
| --- | --- | --- | --- |
| 要旨 | 21.9 | 10% | 11% |
| 序論 | **28.1** | 11% | **20%** |
| 関連研究 | 24.7 | 11% | 19% |
| 手法 | 23.0 | 16% | 13% |
| 実験 | 21.4 | 16% | 9% |
| 結論 | 20.8 | 8% | 7% |
| Limitations | 21.6 | 14% | 10% |

- **序論の文が長い**（ACL・EMNLP は 25 語）。動機の節（"Given that … / As …"）や範囲の限定を文の中に抱えるから。真似するなら、35 語を超える文は 1 段落に 1 つまでにし、転回点と締めに 8–12 語の短い文を置く。
- 実験と結論は短く、数値の文と解釈の文を交互に置く。
- 段落は 300 語を超えたら分ける。400 語を超える序論の段落は受賞論文にもあったが、2 段組では読みにくい。
- 文中の列挙（(1)(2)、(i)(ii)、First / Second）を多く使い、表示する箇条書きは貢献と手順に限る。
- コロンは定義・列挙・素朴な疑問の導入に、括弧は付録・図への参照に使う。
- 用語の範囲は脚注で定義する（"we use [term] to mean only [operationalization]"）。

## 5. 人称・態・時制

- *we* は 1,000 語あたり 15.2 回（p10–p90 は 10.9–19.8）で、ACL（13.8）・EMNLP（11.8）より多い。*our* は 4.5 回、受動態の目安は 8.2 回。
- **時制**：主張・結果の読みは現在形、実験の手順（注釈の募集、モデルへの問い合わせ）は過去形でもよい。結論の要約は現在完了か過去形も多い。1 本の中でそろえる。
- *In this paper*（49%）、*In this work*（51%）は 1 回だけにする。要旨を "In this paper, we" で始めない。

## 6. 引用と相互参照

### 6.1 引用の形式

- **35 本すべてが著者・年の引用**（natbib）。主語にする引用（Author (Year)）を使う論文が 89% と、ACL（65%）・EMNLP（73%）より多い。
- `\citet` は 3 つの場面に絞る：最も近い研究との対比（"Closest to our work, \citet{x} …"）、系譜を時系列で追う段落、仮説・知見の出典を主語に立てる文。それ以外は `\citep` の束。
- **誤用が多いので注意する**（精読で 7 本中 3–5 本に何らかの乱れがあった）：
  - `\citep` を主語にする（"(Smith et al., 2024) show"）→ `\citet`。
  - 括弧の中に `\citet` を入れる → `\citealp`。
  - 括弧の引用を名詞にする（"presented in (Smith, 2022)"）。
  - *&* やリポジトリ名の崩れ（*(Team, 2024)*）。組織名は `{}` で囲んで .bib に書く。
- 括弧の束は 2–5 本がふつう。10 本前後を詰めると読みにくい。

### 6.2 相互参照

| 形 | 使う論文（35 本中） |
| --- | --- |
| Figure / Fig. | 83% / 14% |
| Table / Tab. | 94% / 9% |
| Section / Sec. | 57% / 9% |

- **略さない形（Figure / Table / Section）**。CVF の会議と違う。`Figure~\ref{}` で書く。
- 付録は "Appendix [A]" と節まで指す。主張の根拠を付録だけに置かない。

## 7. 言語・人・LLM の書き方

### 7.1 言語の明示

- 受賞論文で英語だけを扱う論文の多くが、本文で "English" と書いていなかった（精読のバッチごとに 2–5/7）。**真似しない**。要旨か Limitations で最低 1 回は "English" と書く。
- 英語以外を扱う論文は、言語を世界の中に位置づける：言語・方言・変種の名前、話者と地域、語族・文字、社会的な位置（公用語か、活力）、コードスイッチング。ろう文化の表記（*Deaf*）のような共同体の慣習にも従う。
- 多言語の論文は、言語の範囲を Limitations の第一の項目にする。

### 7.2 人の参加

- **書き分け**（精読で、人を使う論文の多くが同じ分担）：
  - 本文（データ・評価の節）：人数、属性（母語・専門性・地域）、募集の経路、選考の基準（required / preferred）、注釈の手順、一致度（Cohen / Fleiss / Krippendorff の κ・α、Kendall の τ）。
  - 倫理の節（か付録）：報酬（時給などの金額と、最低賃金・市場相場との比較）、倫理審査の承認、同意、データの利用の規範、ライセンス。
- 「公正に支払った」だけでは弱い。金額か基準を書く。
- 翻訳者・通訳者がデータを作る資源論文は、一致度の代わりに品質管理の手順（別の母語話者による確認）を書く。
- データ作りの判断と失敗を脚注で開示すると、資源論文の信頼が上がる。

### 7.3 LLM の扱い

- モデルは版（日付）まで書く（2025 年の論文で増えた）。プロンプトは本文に短い例か、付録に全文。
- 判定・注釈に LLM を使うなら、人との一致を数値で示す（2.1）。
- 汚染（contamination）に触れる論文は 9% と少なかった。新しいデータなら「新しく作ったので含まれている可能性は低いが、確かめる方法は無い」と、言える範囲だけ言う。

## 8. 再現性

| 項目 | 本文にある論文（35 本中） |
| --- | --- |
| 有意性の検定 | 20% |
| seed・ばらつき | 23%（精読では seed を明記する論文はほぼ 0。代わりに検定やブートストラップで頑健さを示す） |
| 人手評価 | 51% |
| 注釈者・クラウドワーカー | 57% |
| 報酬 | 37% |
| ライセンス | 29% |
| プロンプトの詳細 | 74% |
| モデル名（GPT-4 など） | 83% |

- コード・データの公開を書く論文が多い（精読でほぼ全部。採択版）。投稿版は "will be released" とし、ライセンス（CC BY / CC BY-NC など）と、共同体の合意を書く。
- 計算資源（GPU の種類と台数、時間）は本文か付録に 1 文。
