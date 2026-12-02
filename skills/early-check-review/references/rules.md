# 論文執筆ルール（汎用版）v1.0：判定基準

このファイルは、ユーザーが定めた「論文執筆ルール（汎用版）」の各項目を、チェックで使える判定基準に展開したもの。各ルールの最初の行（**ルール**）がユーザーの原文で、これが最優先。判定・例外・例は、原文の意図を変えない範囲で補ったもの。例文はこのファイルのために作ったもので、特定の論文からの引用ではない。

目次：重大度 / 対象にする文・しない文 / A 文章全体の原則（A1–A20）/ B セクションごとのルール（B1–B7）/ 主張の台帳の作り方（A15–A20）

**基本方針**：1回読んだだけで、主語・動詞・論理関係・重要情報が分かる文にする。難しい単語を使うことより、論理構造をはっきり示すことを優先する。
迷ったときは、この基本方針に照らして「読者が1回で分かるか」で判断する。

---

## 重大度（severity）

| severity | 表示 | 意味 | 例 |
|---|---|---|---|
| `must` | 必須 | ルールに明確に反している。直さないとルール違反のまま残る | 本文のセミコロン、測っていない性質を prove と書く、Contributions に限界が混ざる、表の手法名に引用が無い |
| `should` | 推奨 | ルールの趣旨から見て改善すべき。直さなくても誤りではない | utilize → use、接続語の追加、文末に重要情報を移す、35語の文を分ける |
| `query` | 確認 | 原稿だけでは判断できない。著者の知識や判断が要る | 主張の証拠が本文に見当たらない、どの実験に属する図か不明、要旨の主結果に必要な数値が原稿に無い |

迷ったら：ルールの文言に直接反するなら `must`、趣旨に照らして改善できるなら `should`、事実や意図の確認が要るなら `query`。
主張の強さ（A15–A20）では、**証拠より強い言い方は `must`**、証拠より弱い言い方（測った結果を may で書くなど）は `should`。

## 対象にする文・しない文

- **対象**：本文の文（Abstract・各節の段落・脚注・図表のキャプションの文・リストの各項目）。
- **対象外**：数式（`$...$`、equation、align など）、コード・アルゴリズム、URL、文献リスト、表のセルの数値、LaTeX のコマンドそのもの。
- **見出し・論文タイトル**：A10・A11（セミコロン・コロン）と A14（長さ）は適用しない（タイトルの `X: Y` は対象外）。A5・A12（語の選び方）は適用する。
- **引用の括弧の中**：`(Smith et al., 2020; Lee et al., 2021)` のように引用を並べるセミコロンは対象外（引用スタイルが出力するもの）。
- **キャプションの番号**：`Figure 1:` `Table 2:` のように LaTeX が付けるラベルのコロンは対象外。キャプションの本文中のコロンは対象。
- 原稿が日本語の場合：英語の語・記号に関するルール（A5、A6、A10–A12 の一部）は適用せず、論理構造のルール（A1–A4、A7–A9、A13–A20、B 全体）だけを適用する。適用しなかったルールはレポートに書く。

---

## A. 文章全体の原則

### 文の構造

#### A1 トピックセンテンスと TEEL、1文1メッセージ

**ルール**：トピックセンテンスと TEEL 構造を意識する。1文で伝える中心メッセージは原則1つにする。

- **TEEL**：段落を Topic sentence（主張）→ Explanation（説明）→ Evidence / Example（証拠・具体例）→ Link（主張への戻り・次の段落へのつなぎ）の順に組み立てる。
- 判定：
  - 段落の最初の文が、その段落の主張になっているか。背景の細部・定義・引用だけで始まり、主張が段落の途中や最後に出てくる段落は違反候補。
  - 各節の段落の最初の文だけを順に読んで、その節の論旨が追えるか（`scan.md` の「トピックセンテンスの一覧」を使う）。
  - 証拠（数値・図表・引用）を持たない主張だけの段落、主張の無い数値の羅列の段落は違反候補。
  - 1文に独立した主張が2つ以上ある（`, and` / `, which` / `while` で別の主張をつなぐ）文は、分ける。
- 例：
  - 違反：*Transformers have quadratic cost in sequence length, and our method, which uses a learned sparse mask, reduces this cost while keeping accuracy.*
  - 修正：*Transformers have quadratic cost in sequence length. We reduce this cost with a learned sparse mask. The mask keeps accuracy within 0.2 points of dense attention.*（数値は原稿にあるものだけを使う）
- 重大度：主張の無い段落・主張が埋もれた段落は `should`（構成の提案として、どの文を先頭に出すかを具体的に示す）。2つの主張を1文に詰めた文は `should`。
- 例外：Related Work の文献の列挙段落でも、最初の文で「この一群の研究の共通点・限界」を言うべきなので対象にする。数式の導出の段落は対象外にしてよい。

#### A2 主語と述語を近づける、修飾語を離さない

**ルール**：主語と述語をできるだけ近づける。修飾語も、修飾される語から離しすぎない。

- 判定：
  - 主語の後に関係節・挿入句・前置詞句が長く続き、述語の動詞がおおむね12語以上後ろに来る文。
  - 修飾語が別の語を修飾しているように読める（*only*、*also* の位置、文頭の分詞構文の主語のずれ、遠く離れた前置詞句）。
- 例：
  - 違反：*The proposed encoder, which is trained on 1.2M unlabeled images collected from public sources with a contrastive objective, outperforms ...*
  - 修正：*We train the proposed encoder on 1.2M unlabeled public images with a contrastive objective. The encoder outperforms ...*
  - 違反（分詞のずれ）：*Using the sparse mask, the memory cost decreases.*（mask を使うのは memory cost ではない）→ *Using the sparse mask, we reduce the memory cost.* または *The sparse mask reduces the memory cost.*
- 重大度：述語が遠く1回で読めない文は `should`。分詞構文の主語のずれ・修飾先の誤読は `must`。

#### A3 重要な動作は動詞で書く

**ルール**：重要な動作は名詞ではなく動詞で書く。

- 判定：*perform / conduct / carry out / make / achieve / provide / give / obtain* ＋ 動作名詞（*-tion, -ment, -sis, -ance, -ence*）＋ *of* の形。*the reduction of X is achieved by Y* のように、動作が名詞になって主語に置かれた文。
- 例：
  - *We perform an evaluation of X on Y.* → *We evaluate X on Y.*
  - *A reduction of the error by 12% is achieved by our method.* → *Our method reduces the error by 12%.*
  - *achieve an improvement in accuracy* → *improve accuracy*
- 重大度：`should`。
- 例外：手法の構成要素の名前として定着した名詞（*data augmentation*, *feature extraction module*, *knowledge distillation* を名詞として指す場合）。

#### A4 最も伝えたい情報を文末の近くに

**ルール**：最も伝えたい情報は文末の近くに置く。

- 判定：
  - 文の要点（数値・新しい発見・提案の名前）が文頭にあり、文末が条件や付け足し（*on the benchmark*, *in our experiments*, *as shown in Table 2*）で終わる文。
  - 既知の情報（前の文で出た語）が文末、新しい情報が文頭にある文（旧情報 → 新情報の順にする）。
- 例：
  - *A 12% improvement over the baseline is achieved by our method on ImageNet.* → *On ImageNet, our method improves accuracy over the baseline by 12%.*
  - *Our method outperforms all baselines, as shown in Table 2.* → *Table 2 shows that our method outperforms all baselines.*（要点の「上回る」を文末側へ）
- 重大度：`should`。

#### A5 単純な語を選ぶ

**ルール**：意味が変わらないなら単純な語を選ぶ（例：utilize → use、demonstrate the effectiveness of → show that X improves Y）。

- 置き換え表（意味が同じ場合だけ）：

| 避ける | 使う |
|---|---|
| utilize / utilization / make use of | use |
| leverage（単に使う意味のとき） | use |
| in order to | to |
| due to the fact that / owing to the fact that | because |
| in spite of the fact that / despite the fact that | although |
| a large number of / a great number of | many |
| a majority of | most |
| has the ability to / is able to / is capable of | can |
| it is possible to ... | we can ... |
| prior to | before |
| subsequent to / subsequently | after / then |
| commence / initiate | start / begin |
| facilitate | help / enable |
| methodology（手法そのものを指すとき） | method |
| in the case of | for / in |
| for the purpose of | to / for |
| with the exception of | except |
| demonstrate the effectiveness of X | show that X improves Y（Y は具体的な指標） |
| validate the superiority of X | show that X outperforms Y on Z |

- 「有効性を示す」系（*demonstrate / verify / validate the effectiveness / superiority / efficacy of*）は、何がどの指標でどう良いのかが書かれていないので、具体的な主張（*show that X reduces latency by 30%*）に置き換える。数値が原稿に無ければ `[TODO]` で残す。
- 重大度：`should`。
- 例外：分野の術語（*leverage ratio*、*utilization rate* など）、置き換えると意味が変わる場合。

#### A6 提案は "we" で書く

**ルール**：提案を書くときは "we" を積極的に使う。無理に受動態にしない。

- 判定：著者の提案・設計・判断・主張を受動態や無生物主語で書いた文。*A novel method is proposed.* *It is shown that ...* *In this paper, a framework is presented.* *The loss is designed to ...*
- 例：*In this paper, a novel attention mechanism is proposed.* → *We propose a novel attention mechanism.* / *It is shown that ...* → *We show that ...*
- 重大度：提案・貢献・主張の受動態は `should`。
- 例外：行為者が重要でない手順（*Images are resized to 224 × 224.* *All models are trained for 100 epochs.*）は受動態のままでよい。ルールは「無理に受動態にしない」であって、「受動態を禁止する」ではない。we の連続で単調になる場合も、無理に we にしない。

#### A7 前の文との関係を接続語で示す

**ルール**：前の文との関係を接続語で示す（例：While / Although / However / Therefore / Specifically / First, Second / Furthermore）。

- 判定：
  - 前の文と対比・因果・具体化・列挙・追加の関係があるのに、それを示す語が無く、読者が関係を推測しないといけない文。特に、対比（*However*）・帰結（*Therefore*）・具体化（*Specifically*）の欠落。
  - 関係と合わない接続語（対比が無いのに *However*、因果が無いのに *Therefore*）は `must`。
  - 同じ接続語（*Furthermore / Moreover / In addition*）の連発、全文に接続語を付けて関係がかえってぼやける書き方は `should`。
- 例：*Dense attention scales quadratically. Long documents exceed the memory of a single GPU.* → *Dense attention scales quadratically. Therefore, long documents exceed the memory of a single GPU.*
- 重大度：欠落は `should`、誤用は `must`。

#### A8 「利点 → しかし問題」で問題を絞り込む

**ルール**：「利点 → しかし問題」という対比を使って、問題を絞り込む。

- 判定（主に Introduction・Related Work・手法の動機の段落）：
  - 既存手法の問題だけを並べ、既存手法が何を達成したか（利点）を言わない段落。読者に「なぜその手法の問題に取り組むのか」が伝わらない。
  - 問題が広すぎる（*Existing methods have many limitations.*）まま、対比で一つの問題に絞り込まれていない。
  - 型：*X achieves A [利点]. However, X requires B [問題], which prevents C.*
- 例：*Existing methods suffer from high memory cost.* → *Sparse attention methods reduce the cost of long-context inference. However, they require a fixed sparsity pattern, which fails when the relevant tokens move across the sequence.*（内容は原稿の事実に合わせる）
- 重大度：`should`。

#### A9 Method は「目的 → 解決策 → 詳細」

**ルール**：Method は「目的 → 解決策 → 詳細」の順に書く。

- 判定：手法の節・小節・段落が、目的（何を解決するためか）を言う前に、数式・記号の定義・ハイパーパラメータ・実装から始まる。
  - 目的：*To handle occlusion, ...* / *Our goal is to ...*
  - 解決策：*we introduce a visibility mask that ...*（アイデアを1–2文で）
  - 詳細：数式・アルゴリズム・設定
- 例：小節が *Let $x \in \mathbb{R}^d$ denote ...* から始まる → 冒頭に *This module estimates which tokens are visible. To do so, we predict a visibility mask from ...* を置き、その後に記号の定義を続ける。
- 重大度：小節の冒頭に目的が無いものは `should`。Method 全体の冒頭（概要の段落）に目的が無いものは `must`。
- 例外：Preliminaries / Notation の小節（記号の定義が目的そのもの）。

### 英文の整形

#### A10 セミコロンを使わない

**ルール**：セミコロン（;）は使わず、文を分ける。

- 判定：本文の文中のセミコロンはすべて違反（`scan.md` の A10 の候補を全件確認する）。
- 修正：2文に分け、必要なら接続語（A7）で関係を示す。*X is fast; however, it is inaccurate.* → *X is fast. However, it is inaccurate.*
- セミコロンで項目を区切ったリスト（*A, B; C, D; and E, F*）は、文を分けるか、箇条書きにするか、項目を短くしてコンマで区切る。
- 重大度：`must`。
- 例外：「対象にする文・しない文」を参照（数式・引用の括弧・コード）。

#### A11 コロンを使わない

**ルール**：コロン（:）は使わず、具体例は独立した文にする。

- 判定：本文の文中のコロンはすべて違反候補。
  - *We consider three settings: A, B, and C.* → *We consider three settings. They are A, B, and C.* または *We consider three settings, namely A, B, and C.*（文が自然な方。具体例が長いなら独立した文にする）
  - *Our contributions are as follows:*（直後に箇条書き）→ *Our contributions are as follows.* または *We make three contributions.*
  - 段落の頭の見出し（`\paragraph{Setup:}`、`\textbf{Q1:}`、*Implementation details:*）は `should`（コロンを外す、ピリオドにする）。
- 重大度：文中のコロンは `must`、見出し風のラベルのコロンは `should`。
- 例外：数式（$f: X \to Y$）、比（1:1）、時刻、URL、`Figure 1:` などのキャプションの番号、論文タイトルと見出し。

#### A12 口語的な表現を避ける

**ルール**：口語的な表現を避け、学術的な表現にする。

- 判定：
  - 短縮形：*don't, can't, it's, won't, isn't, doesn't, we're, let's*
  - 口語の語：*a lot of, lots of, tons of, big, huge, pretty (= fairly), really, kind of, sort of, stuff, things（具体物を指さない）, get / got（= obtain / become）, figure out, come up with, nowadays, basically, actually, a bit, OK*
  - 文頭の *So, / And / But*、感嘆符、話し言葉の疑問文（*Why does this happen?* の多用）
  - *like* を例示に使う（*methods like X*）→ *such as*
- 重大度：短縮形・感嘆符は `must`、それ以外は `should`。
- 例外：引用文、データセット名・手法名の一部。研究課題の疑問文（Q1 など）は A12 の対象外。

#### A13 並列構造と主述関係

**ルール**：並列構造を整理し、主語と述語の関係をはっきりさせる。

- 判定：
  - 並べた項目の文法形がそろっていない（名詞句・動名詞・不定詞・節の混在）：*for collecting data, to analyze results, and the reporting of findings*
  - *not only A but also B*、*both A and B*、*either A or B* の A と B の形がそろっていない、*but also* が無い。
  - 比較の対象がそろっていない：*The accuracy of our method is higher than the baseline.* → *... higher than that of the baseline.* / *Our method achieves higher accuracy than the baseline.*
  - 主語と動詞の数の不一致、主語が何か分からない文（*This* が何を指すか不明な文頭など）。
- 重大度：文法的な誤り（数の不一致、比較の対象の不一致）は `must`、形のそろわない並列は `must`、指示語の曖昧さは `should`。

#### A14 長い文を短くする

**ルール**：長い文は短くし、情報を整理する。

- 目安：30語を超える文は候補、40語を超える文は原則分ける。語数だけでなく、節（主語＋動詞）が3つ以上ある文、括弧の挿入が2つ以上ある文も候補。
- 修正：1文1メッセージ（A1）にそろえ、主語と動詞を近づけ（A2）、要点を文末へ（A4）。情報を削る必要があるときは、削る候補を示して著者に選ばせる（意味を落とさない）。
- 重大度：40語超は `should`（内容が混み入って1回で読めないなら `must`）、30–40語は文の構造を見て `should` か指摘なし。

### 主張の強さを証拠の強さに合わせる（A15–A20）

まず「主張の台帳」（このファイルの最後）を作り、主張ごとに証拠の種類を決めてから判定する。語だけ見て判定しない。

| 証拠の種類 | 使う語 | ルール |
|---|---|---|
| 実験で直接確かめた事実（measured） | show, achieve, outperform, improve, reduce | A15 |
| 複数の条件で再現した結果（replicated） | 評価した範囲 ＋ consistently, demonstrate | A16 |
| 実験結果からの解釈（interpretation） | suggest, indicate | A17 |
| 理論的に証明した性質（theory） | 成立条件 ＋ prove, guarantee | A18 |
| 未検証の仮説・一般化（untested） | may, might, potentially | A19 |

#### A15 直接確かめた事実は明確に

**ルール**：実験で直接確かめた事実は、show、achieve、outperform などで明確に書く。

- 判定：表・図に数値がある結果を *may improve*、*seems to*、*could achieve*、*it appears that* でぼかした文（弱すぎる）。主語（どの手法が）と指標（何が）が明確でない文（*Performance is improved.*）。
- 例：*Our method may improve accuracy by 2.1 points (Table 2).* → *Our method improves accuracy by 2.1 points (Table 2).*
- 重大度：弱すぎる表現は `should`。主語・指標が無い結果の文は `should`。

#### A16 再現した結果は評価した範囲を書いてから

**ルール**：複数の条件で再現した結果は、評価した範囲を書いたうえで、consistently、demonstrate などを使う。

- 判定：
  - *consistently*、*demonstrate*、*robustly*、*across ...* を使っているのに、何個の条件（データセット・モデル・シード・設定）で確かめたかが同じ文か直前の文に無い。
  - 1つの条件（1データセット・1シード）の結果に *consistently* や *demonstrate* を使っている（強すぎる）。
  - 全条件で勝っていないのに *consistently outperforms* と書いている（表と照合する）。
- 例：*Our method consistently outperforms the baselines.* → *Across all five datasets and three backbones, our method consistently outperforms the baselines.*（数は原稿の表に合わせる）
- 重大度：範囲の欠落は `must`、1条件の結果に consistently / demonstrate は `must`、全条件で勝っていないのに consistently は `must`。

#### A17 解釈は suggest / indicate

**ルール**：実験結果からの解釈には、suggest、indicate を使う。

- 判定：結果から推測した理由・メカニズム（*the model learns ...*、*this is because ...*、*X captures Y*）を *show*、*prove*、*demonstrate*、*confirm*、*verify*、*clearly* で断定している。
- 例：*This shows that the encoder learns object-level semantics.* → *This result suggests that the encoder learns object-level semantics.*
- 重大度：`must`。
- 例外：解釈を直接確かめる実験（介入実験・プロービング）がある場合は A15 として扱ってよい。その実験の場所を台帳に書く。

#### A18 証明した性質は成立条件を書いてから

**ルール**：理論的に証明した性質は、成立条件を書いたうえで、prove、guarantee を使う。

- 判定：
  - *prove*、*guarantee*、*ensure*、*provably* を、定理・命題の証明が無い性質に使っている（実験だけの結果に prove）→ `must`。
  - 証明はあるが、成立条件（仮定：凸性・リプシッツ性・データ数・分布の仮定など）が同じ文か直前の文に無い → `must`。
- 例：*Our algorithm guarantees convergence.* → *Under Assumptions 1 and 2, our algorithm is guaranteed to converge to a stationary point (Theorem 1).*
- 重大度：`must`。

#### A19 未検証の仮説や一般化は may / might / potentially

**ルール**：まだ検証していない仮説や一般化には、may、might、potentially を使う。

- 判定：評価していない設定・データ・応用への一般化（*can be applied to any modality*、*will benefit all downstream tasks*、*generalizes to real-world settings*）を断定している。Conclusion と Introduction の最後、Discussion に多い。
- 例：*Our approach can be applied to video and audio.* → *Our approach may also apply to video and audio, which we leave for future work.*（評価していない場合）
- 重大度：`must`。

#### A20 断定しすぎ・過度な一般化を避ける

**ルール**：断定しすぎや過度な一般化を避ける。測った結果は強く書き、そこから推測したメカニズムは慎重に書く。

- 判定：
  - 全称・最上級の語：*always, never, all, any, every, completely, perfectly, fully solves, universally, the first*（新規性の主張は `query`：著者に文献の確認を求める）
  - 統計的な検定をしていない差に *significantly*（統計の意味に読まれる）→ 検定をしたなら検定名と p 値を、していないなら *substantially* や具体的な差に。
  - 評価の範囲を超える *state-of-the-art*（どのベンチマークでかを書く）。
  - *dramatically, remarkably, unprecedented, revolutionary* などの誇張。
  - 逆向きの誤り：測った結果まで弱く書く（A15）。
- 重大度：全称・誇張・検定なしの significantly は `must`、新規性の主張は `query`。

---

## B. セクションごとのルール

#### B1 Abstract：提案手法は1文で紹介する

**ルール**：提案手法は1文で紹介する。型は「本論文では、〜を達成する [手法名] を提案する」。

- 英語の型：*We propose [Name], a [種類] that [達成すること].* または *In this paper, we propose [Name], which [達成すること].*
- 判定：
  - 提案を紹介する文が1文になっているか（*We propose X. X consists of A. X also uses B.* と提案の紹介が複数文に分散していないか。手法の仕組みの説明を続けるのはよいが、「何を達成する何を提案するか」は1文に入っていること）。
  - 手法名があるか（名前が無い手法なら、*we propose a method that ...* でよいが、名前があるなら入れる）。
  - 「何を達成するか」（目的・効果）が同じ文にあるか。仕組み（*that uses A and B*）だけで、達成することが無い文は違反。
- 重大度：`must`。

#### B2 Abstract：主要な結果は1文で、条件の数＋指標＋数値＋差

**ルール**：主要な結果は「評価条件の数＋指標＋数値＋比較対象との差」の形で、主語と指標がはっきり分かる1文にする。

- 型：*On [条件の数] [ベンチマーク等], [Name] achieves [指標] of [数値], [差] higher than [比較対象].*
  例：*On five long-document benchmarks, SparseMix achieves an average F1 of 71.3, 2.4 points higher than the strongest baseline.*（例のための架空の数値）
- 判定：要素ごとに確認し、欠けている要素を示す。
  1. 評価条件の数（データセット・タスク・設定の数）
  2. 指標（accuracy, F1, mIoU など。*performance* だけは不可）
  3. 数値
  4. 比較対象との差（何に対して何ポイント・何％）
  5. 主語（どの手法が）と指標が文中で明確か
  6. 1文に収まっているか
- 欠けた要素の値が本文・表にあれば、そこから取って修正案を作る（出典の場所を書く）。差が表の2つの値から計算できるなら計算してよい（`note` に `41.2 - 40.1 = 1.1` の形で計算を書く）。本文にも無ければ `[TODO: ...]` で残し、`query` にする。数値を作らない。
- Abstract から外す数値が本文・表のどこにも無い場合は、外すだけでは論文から消える。本文に足すよう `query` で著者に頼む。
- 重大度：主結果の文が無い、または要素が欠けている → `must`。

#### B3 Abstract：中心の主張に絞る

**ルール**：細かい勝ち負けや弱点の列挙、二次的な数値は入れず、中心の主張に絞る。

- 判定：
  - データセットごとの勝ち負け、アブレーションの数値、計算時間などの二次的な数値が主結果とは別に並んでいる（数値が多い：`scan.md` の Abstract の数値の数を見る）。
  - 弱点・負けの列挙（*although it slightly underperforms on X*、*but fails on Y*）。
  - 削る候補を示す（どの文・どの数値を本文に回すか）。削った情報は本文に残っているかを確認する。
- 重大度：`must`（ただし、二次的な数値が中心の主張の一部（例：速度が主張の中心の論文の計算時間）なら指摘しない）。

#### B4 Introduction：研究課題と、答える図表・節の対応

**ルール**：研究課題（Q1、Q2 など）を立てたら、どの図表・節がどの問いに答えるのかを本文で明示する。

- 判定：
  - Q1、Q2、RQ1 などの研究課題（または *We ask the following questions.* のような問いの列挙）があるか。無ければ B4 は「該当なし」。
  - 各問いについて、答える図表・節が本文に書かれているか（Introduction で *We answer Q1 in Section 5.1 (Table 2).*、または Experiments で *Q1. ... Table 2 shows that ...*）。
  - 書かれた参照先が実在するか（図表番号・節番号・ラベルの照合）、参照先が本当にその問いに答えているか。
  - Experiments に、どの問いにも対応しない実験の節が無いか（あれば問いを足すか、対応を書く提案）。
- 重大度：対応の欠落・参照先の誤りは `must`、対応が Experiments 側にしか無く読者が探す必要がある場合は `should`。

#### B5 Contributions：できるようになったことだけを書く

**ルール**：貢献には、できるようになったことだけを書く。限界や課題は Limitations や Discussion に書く。

- 判定：
  - 貢献のリスト（または貢献を述べる段落）に、限界・課題・今後の課題・弱点（*although ...*、*currently only ...*、*cannot ...*、*limitation*、*future work*）が混ざっている → `must`。移す先（Limitations / Discussion の節）を示す。その節が無ければ作ることを提案する。
  - 作業の列挙だけで、できるようになったことが書かれていない（*We conduct extensive experiments.*）→ `should`。その実験で何が分かったか・何ができるようになったかの形に直す（*We show that X reduces Y by Z on N benchmarks.*）。
  - 貢献の主張の強さは A15–A20 でも確認する。
- 重大度：上記のとおり。

#### B6 図表：表の中の手法名の直後に引用

**ルール**：表の中の手法名の直後に引用を付ける（例：XXX [a]）。

- 判定：表の行（または列）の既存手法の名前に、直後の引用（`XXX~\cite{...}`、`XXX [12]`）が無い → `must`。
  - 引用が名前から離れている（別の列、脚注、キャプションにだけある）→ `must`。
  - 対象外：自分の手法（Ours、提案手法の名前、その変種・アブレーション）、出典の無い単純な基準（Random、Oracle、Majority class、Human）。判断がつかないものは `query`。
- 重大度：`must`。

#### B7 図表：関係する実験ごとにまとめて配置する

**ルール**：図表は、関係する実験ごとにまとめて配置する。別の実験の図表が同じページに並び、続きに見えてしまうのを避ける。

- 判定（PDF があればページ単位で見る。LaTeX だけの場合は、ソースの位置と最初に参照する節で判断し、最終的な配置は PDF で確認が必要と書く）：
  - 図表ごとに「どの実験（Experiments の小節・研究課題）に属するか」を、最初に参照する文の節から決める。
  - 同じページに別の実験の図表が並んでいて、続きに見える（同じ大きさ・同じ様式で上下に並ぶ、片方のキャプションだけでどちらの実験か分からない）→ `must`。
  - 同じ実験の図表が離れたページに散っている → `should`（1つの図にサブ図でまとめる、`figure*` で並べる、配置指定 `[t]` を使う、`\FloatBarrier` で節を区切る、などを提案）。
  - 図表が参照する本文から2ページ以上離れている → `should`。
- 重大度：上記のとおり。

---

## 主張の台帳の作り方（A15–A20 の手順）

1. **主張を集める**：Abstract、Introduction（特に最後の段落と Contributions）、各節の結果を述べる文、Discussion、Conclusion から、手法・結果・性質についての主張の文をすべて拾う。`scan.md` の「主張の語」の一覧を出発点にし、語が無い主張（*Our method is robust to noise.*）も拾う。
2. **証拠を探す**：主張ごとに、支える証拠を本文から探す（表・図の番号、定理の番号、引用、なし）。
3. **証拠の種類を決める**：measured / replicated（評価した条件の数も書く）/ interpretation / theory（仮定も書く）/ untested。
4. **語と照合する**：上の表の語と比べ、強すぎる（`must`）・弱すぎる（`should`）・範囲や条件が書かれていない（`must`）を判定する。
5. **証拠が見つからない主張**：本文のどこにも証拠が無い強い主張は `query`（*この主張の根拠となる実験・定理・文献はどれですか*）にし、修正案には untested として弱めた文と、証拠がある場合の文の両方を示す。
6. 同じ主張が Abstract・Introduction・Conclusion で強さが違う場合（Abstract では suggest、Conclusion では prove など）は、強さをそろえる提案をする（`must`）。
