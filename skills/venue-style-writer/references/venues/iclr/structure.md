# ICLR の構成の型：物語の設計と節ごとの型

数字の根拠は 3 種類ある（詳細は `corpus.md`）。英語の型の文は `phrasebook.md` にある。

- ICLR 2025・2026 の最高評価論文 60 本の本文の集計。「60 本中」か「%」で示す。
- 精読した 40 本の段落単位の分析。「x/40」で示し、バッチ（8 本）ごとの数なら「x/8」と書く。
- 採択 9,061 本の要旨・タイトルの比較（最高評価 820 本とそれ以外 8,241 本）。

## 目次

0. 物語の設計（書く前に埋める）
1. タイトル
2. 要旨
3. 序論
4. 関連研究
5. 手法・理論
6. 実験・分析
7. 結論・限界・本文の後ろの節（Reproducibility / Ethics Statement、LLM 利用の開示）
8. 図とキャプション
9. 論文の種類による変形（理論・理論＋手法・手法・分析・理解・大規模の実証・データとベンチマーク）
10. 紙面の配分

---

## 0. 物語の設計（書く前に埋める）

精読した 40 本の多くは、次のどちらかとして読めるように組まれていた。
- **「支配的な手法の前提が崩れると何が起きるか」への答え**
- **「何が新しく分かったか」の報告**

SOTA を主張の柱にしない Oral・Spotlight も多い（バッチごとに 3–5/8）。査読の指針も、SOTA でないことだけを理由に落とさないとしている。文を書く前に、次の表を埋める。

| # | 項目 | 書き方 | 最高評価論文での頻度 |
| --- | --- | --- | --- |
| 1 | 一文要約 | "We show that [finding], which [explains / overturns / generalizes] [prior view], and use it to [method / analysis]." | — |
| 2 | 名指しする前提・中心の問い | 支配的な手法の導出が置いている前提、評価の暗黙の条件、未解決の問題のどれかを選ぶ。問いは 1 文で書き、仮説も 1 文で書く | 前提の指摘がバッチごとに 4–6/8 で最多。序論に疑問文 37%（60 本中） |
| 3 | gap の証拠 | 先行研究の前提・射程の指摘、具体的な失敗例（図・小さな反例）、理論による証明（補題で欠点を示す）、自前の観察のいずれか。序論に予備実験の数値を並べる論文は少ない | 自前の観察はバッチごとに 0–3/8。規模の外挿はほぼ 0 |
| 4 | 2 項の構造 | 「系統 A は性質 1 を満たすが 2 を欠き、系統 B はその逆 → 両方を得られるか」「難しさ (1)(2) → 要件 (1)(2) → 部品 (1)(2)」 | 精読で多数 |
| 5 | 特殊例として回収する既知の結果 | "When [parameter] = [value], [our object] reduces to [known result]" | 30%（60 本中）。定理を持つ論文の大半 |
| 6 | 理論の役割 | 定理があるなら、どれにあたるかを決める：主張そのもの / 標準手法の欠点の証明 / 設計の導出 / 現象の説明 / 実験で確かめる予測 | 定理 28%、Proposition・Lemma 32% |
| 7 | 主張と証拠の地図 | 主張ごとに、定理か統制した実験を 1 対 1 で対応させる。偽の相関を疑う反論に対して、どの対照で潰すかを決める | 対照・自己反駁はバッチごとに 1–3/8（分析型の芯） |
| 8 | 範囲と限界 | 何を主張し、何を主張しないか。手法が不利になる条件。結論に書く限界の 2–3 点 | 「示さないこと」の明示はバッチによって 5/8 |

**骨格を最後まで通す**：序論の問い・課題 (i)–(iii) を、次の場所まで同じ番号と語で通す。
- 手法の小節の割り当て
- 実験の太字の主張文
- 結論での答え

精読で最も読みやすかった論文は、この対応を持っていた。例：「(k) Does X determine Y? (Proposition 2) — Yes.」と、命題の番号つきの問いで結果を語る型。

## 1. タイトル

| 型 | 最高評価論文 | 例の構造 |
| --- | --- | --- |
| 名前: 説明 | 42%（それ以外 47%、z = −2.8） | [Name]: [What it does] for [Task] |
| コロンを含む | 50%（それ以外 57%、z = −3.9） | — |
| 主張の文 | 4.5%（それ以外 3.4%、傾向）。精読では理論・分析の論文に多い（8/32） | "[X] Is [Property]"、"[X] Induces [Y]"、"Why [Method] Is [Flaw] and How to Fix It"、"[A] Improves [B]" |
| 理解型の書き出し | 4.9%（それ以外 3.6%、傾向） | "The Geometry of [Concept] in [Model]"、"Understanding [X] Through the Lens of [Y]" |
| 問い | 1.3%（差なし）。精読では 0/40 | — |

- *for* を含むタイトルは最高評価で少ない（33% vs 40%、z = −4.0）。長さの中央値は 9 語。
- **理論・分析の論文は名前を付けず、結果や主張をタイトルにする**（精読で一貫）。名前つきは手法・システム・データの論文。
- 2–3 案を出す：(a)「名前: 説明」、(b) 主張の文、(c) 理解型の名詞句。

## 2. 要旨

**数字**：語数の中央値は 187（p10–p90 は 141–234）、精読では 6–10 文。最高評価とそれ以外で長さの差は無い。

| 文 | 働き | 注意 |
| --- | --- | --- |
| S1 | 文脈 | 文脈から入る論文は精読で 33/40。名前や対象がそれだけで伝わる大規模の手法・モデルの論文だけ、"We introduce [Name], …" から入る（We から入る要旨は 14.5% vs 10.4%） |
| S2 | 限界・前提・問い | 既存手法の限界か前提を 1 文で言う（精読でバッチごとに 5–8/8）。型は "However, …"、"there is a lack of …"、両面のジレンマ（"[A] ensures [P1] but forgoes [P2], whereas [B] …"）。理論・診断型は "We argue that [difficulty] stems from [cause]." |
| S3 | 転回 | "In this work, we …"、"We show that …"、"We introduce …"。**最高評価の要旨は *we propose* が少なく（38% vs 44%、z = −3.2）、*we show* が多い（18% vs 11%、z = +5.5）** |
| S4–S5 | 仕組み・発見 | **性能の数値を入れない要旨が多い**（精読で 30/40）。数値を入れるのは大規模の実証・データ・手法の論文で、"[a] vs. [b]"、"[x]× fewer [resource]" の形。発見を (1)(2)(3) で列挙する要旨もある |
| S6 | 意義・公開 | **最後の文は意義・展望・公開**（精読のバッチで 8/8 の所が多い）。数値で終える要旨は少ない。採択版ならコードの URL で終えてよい（投稿版では匿名性のため書かない） |

- **最高評価の要旨に少ない語**：
  - 主なもの：*framework*（28% vs 39%、z = −5.9）、*extensive experiments*（12% vs 18%、z = −4.6）、*paradigm*（6% vs 10%、z = −3.7）、*enhance*（17% vs 22%、z = −3.2）、*state-of-the-art*（22% vs 27%、z = −3.1）、*fundamental*、*achieves*。
  - log-odds で見ると：*reasoning, robust, extensive, lightweight, strong, semantic, struggle, baselines, adaptive, trade-off, multi-agent, systematically, existing, fine-grained, multimodal*。
- **最高評価の要旨に多い語**：
  - 主なもの：*we show*、*we prove / theorem*（8.4% vs 5.9%、z = +2.9）、*surprisingly*（3.2% vs 1.9%、z = +2.4）。
  - log-odds で見ると：*emergence, discover, laws, definition, how, connection, scaling, intractable, well-known, truth, random*。
  - → **「何が現れ、何が分かり、何とつながるか」の語彙** で書く。
- 2026 年には、本文の要旨が投稿時より長い例があった（採択版で増えた 1 ページを説明に使う）。投稿版は 140–235 語に収める。

## 3. 序論

**数字**：語数の中央値は 688（p25–p75 は 591–862）で、本文の 15% を占める。段落は 9 個、平均文長は 24.8 語。

**段落の型**（精読 40 本の多数派）：

| 段落 | 働き | 型（詳細は `phrasebook.md` 2） |
| --- | --- | --- |
| P1 | 文脈 | 分野の重要性・成功か、標準手法の定義から入る。第 1 文には、対象の定義・重要性・来歴のどれかの中身を入れる。「近年 [X] が注目されている」だけの文で始めない（精読で 0） |
| P2 | 既存の系統と前提 | 標準手法の価値を先に認め（"[Method] is now the default choice for [task]"）、その導出・評価が置いている前提を名指しする。2 つの系統の長所と短所を対にする書き方もある |
| P3 | gap・問い | 前提が崩れる場面、具体的な失敗例、補題で示す欠点。**問いを 1 文で立てる**（独立の行・斜体・"we ask:"）。その直後に **1 文の仮説**（"We hypothesize that …"）を置く論文が、バッチによって 3/8 ある |
| P4 | 答え | "In this work, we …"（精読で多数）、"To address [gap], we introduce …"、"This gap raises a natural question: …"。鍵となる洞察を名指しする論文は 17%（60 本中） |
| P5 | 結果の予告 | 主な発見を先に言う。大規模の実証の論文は数値を予告し、序論の段落を実験の節に 1 対 1 で対応させる。理論の論文は主定理を序論で正式に述べるか、貢献の箇条の中で散文で述べる。informal 版の定理を序論に置く論文は少ない |
| 貢献 | 列挙（任意） | 箇条書きは精読で 23/40（60 本の自動集計では 38%）。項目は 3（最大 5）。各項目に太字の名詞句ラベルを付ける型が最も読みやすい。最後の項目が「実験で検証した」になりやすいが、**何が分かったかを書く**（「実験を行った」だけの項目にしない） |

**貢献の動詞**：
- 理論・分析の論文：*show / prove / establish / formalize / analyze*。*propose* を一度も使わない論文もある。
- 手法・データの論文：*introduce / propose / design / build / develop*。

**序論で控えること**：
- 論文構成の段落（"The rest of the paper is organized as follows"）は、60 本中 1 本だけ。
- 提案の宣言を何度も繰り返さない（1 回の宣言と 1 回の具体化で足りる）。
- "To the best of our knowledge" は 12% の論文が使い、どれも 1 回だけ。
- 1 段落が 250 語を超えたら分ける。

**Fig. 1**：
- 序論で Fig. 1 を使う論文は精読で 28/40。最初の 2 ページに図か比較表を置くのが標準。
- 置き場所は 2 ページ目が最多（47%）で、1 ページ目は 22%。
- 役割：
  - 仕組みの模式図
  - 提案と既存の対比
  - 概念の玩具例（抽象的な失敗を目に見える形にする）
  - gap の診断
  - 結果の teaser
  - 位置づけのチャート

## 4. 関連研究

**数字**：独立した節がある論文（Background を含む、46 本）では、語数の中央値が 579（p25–p75 は 467–841）で、本文の 13% を占める。平均文長は 24.9 語。

**位置**（60 本中。Background の節を含む）：
- 序論の直後：68%
- 独立した節なし：23%。序論・Background・Discussion に統合するか、付録に送る
- 終盤（実験の後）：8%

2026 年（投稿時 9 ページ）は、関連研究を付録に送り、本文では Background で必要な系譜だけを示す論文が目立った（精読で 2026 年の約半数）。

- **本文の関連研究は短い**（最長でも約 600 語）。太字の run-in で 2–4 個に切る（精読で多数）。
- **各段落を本研究との差、または先行研究に欠けているもので締める**（関連研究の段落がある論文のほぼ全部）。締めの文の例：
  - "In contrast, we …"
  - "However, none of these results …"
  - "Our work is complementary to …"
  - "[Line of work] handles [aspect], but leaves [key aspect] unaddressed."
- **関連の度合いで段をつける**："Our work relates broadly to …; more closely to …; most closely to [works], which, however, [lack]."
- **✓/✗ の比較表で関連研究を論証にする**（2 つの軸で既存手法を評価する）。性能ではなく「どの問いに答えるか」の列を置く表もある。
- 付録に送るときは、本文に「[範囲] の詳しいレビューは Appendix [X]」と 1 文書き、最も近い 2–3 本との差は本文に残す。
- 引用の形は `style.md` 6 にまとめた。

## 5. 手法・理論

**数字**：手法・理論の節の語数の中央値は 1,604（p25–p75 は 1,201–2,282）で、本文の 34% を占める。Preliminaries を持つ論文は 20%（中央値 636 語）。平均文長は 24.6 語。

**手法の節**

- **冒頭の 1–3 文で、この節で何をするかを予告する**（精読でバッチごとに 5–8/8）。例："In this section, we first …, then …, and finally …"、"Our high-level strategy is to …"。
- **段落の頭に太字の run-in 見出しを置く**（精読で 37/40。ICLR の本文の基本の単位）。部品・設計基準・段階を刻む。
- **設計の選択ごとに 1 文で理由を書く**（精読でほぼ全部）。型は 2 つ。
  - 「狙い → 設計」："To [goal], we [design]."
  - 「素朴な解 → なぜ駄目か → 我々の選択」："An obvious remedy is to [naive]; however, this [failure]. We instead [choice], because [reason]."
- **定義を一度置いてから壊して強化する**：素朴な定義 → 捉えきれない具体例 → 強化した定義 → 旧定義との関係。読者が「なぜこの定義でなければならないか」に納得してから本物が来る。
- **抽象と具体の二層で書く**：抽象的な数学の文の直後に、括弧で対象領域の例を置く（"(e.g., [domain example])"）。
- **設計選択の索引の表**（選択 / 説明 / 根拠の節 / 最終決定）は、大規模の実証・システムの論文で、査読者が判断を監査できるようにする。

**理論の出し方**（定理を持つ論文。精読では約 15/40 で、2026 年の Oral に多い）

1. **仮定を "We assume …" か "Assumption [k] ([name])" で 1 つずつ置く**。直後に平易な言い換えと、妥当性の根拠を書く（先行研究の経験的な報告、自分の図）。普遍的な要件ではなく「妥当な場合」として扱うと書く。
2. **直観を先に置く**："Intuitively, …" の 1 文、極限の場合分け（"When [condition 1], … When [condition 2], …"）、手で計算できる小さな例（N = 4 など）。
3. **定理・命題に内容の名前を付ける**："Theorem [k] ([plain-language claim])"。精読では定理を持つ論文の半数以上。
4. **定理の後に平易な読みと含意を置く**（精読で全部）。型は "This theorem states that …"、"In simple terms, …"、"We highlight [k] implications: (1) … (2) …"。予想外の項が出るなら "somewhat unexpectedly, an additional [term] appears, reflecting [intuition]"。
5. **証明は付録に送る**（精読で全部）。命題の直後に場所を示すか、節の冒頭で "All proofs are given in Appendix [X]." と一度だけ書く。本文に proof sketch（2–4 文か、直観的な動詞での骨子）を置くと、長い証明でも核が伝わる。
6. **既知の結果を回収する**（定理を持つ論文の大半）："When [parameters] take [classical values], [our bound] reduces exactly to [known result]"。どこまでが既知で、どこからが自分かを明示する。
7. **標準手法の欠点を補題で証明してから提案する**（"Why … and How to Fix It" の型）。既知の失敗の原因（データ不足、最適化の誤差、被覆の不足）を 1 つずつ外し、「新しい失敗モードである」ことを示す。
8. **定理を動機の文で鎖にする**："For [step] to be reliable, we additionally need [property]. Theorem [k] provides exactly this."
9. **理論と実験を往復させる**：実験の所見を "This corroborates Lemma [n]"、"This trend matches the regime assumed in [Case n]" で 1 つずつ理論に戻す。
10. **理想の規則と実装の間に定理を置く**：理想の規則が実装できない理由を 1) 2) で挙げ、観測できる代理量に落とし、代理量の誤差に上界を与える。「ヒューリスティックに逃げた」という批判を先に潰せる。

## 6. 実験・分析

**数字**：実験の節の語数の中央値は 1,338（p25–p75 は 1,054–1,538）で、本文の 28% を占める。独立した分析・アブレーションの節（18 本）は 437 語。平均文長は 21.5 語で、ほかの節より短い。

- **節の冒頭で、実験が答える問いか検証する予測を示す**。
  - 例："Our experiments address two questions: (i) … (ii) …"、"The experiments test three predictions of the theory: (i) … (ii) … (iii) …"
  - **番号つきの RQ（RQ1, Q1）は少ない**（60 本中 8%）。
- **太字の run-in で段落を組む**（精読でほぼ全部）。型は 2 通り。
  - 設定・結果の組：**Setup.** / **Baselines.** / **Results.**、**Motivation.** / **Setup.** / **Results.**
  - **太字の主張文**：結果の段落を、現在形の主張文で始める（バッチによって 6/8）。
  - 節の題や小節の見出しを主張にすると、目次だけで論証が追える。
  - 番号つきの "Finding 1" の箱は少ない（60 本中 5%）。使うならベンチマーク型の論文で、序論の問いと 1 対 1 にする。
- **交絡を切り分ける**：
  - 「[X] を固定して [Y] だけを変えた」
  - パラメータ数・計算量をそろえる（"matched to roughly [N] parameters"、ベースラインに [k] 倍の予算を与える）
  - 2 つの要因を問いで立てて、切り分ける変種を作る
- **自分の結果への最強の反論を立てて、対照で潰す**：
  - 「偽の相関なら [予測 a] も [予測 b] も起きないはず」と先に言い、確かめる。
  - 対照の例：ランダムな部分空間・シャッフル・構造を壊したデータ・学習前のチェックポイント。
  - 効果量の読み方を添える（"a cosine of [v] is non-trivial in [d] dimensions"、"the chance of [similarity] under random rankings is [p]"）。
- **toy・合成の実験から始める**（22%）。toy の利点（交絡が無い）と限界（実用の価値は小さい）を自分で言い、現実のタスクへの動機にする。
- **結果の語り**：
  - 本文に数値を書くのは、見出しになる比較（対ベースライン、対前の最良、計算量の倍率）だけにする。残りは表に任せる。
  - 結果の直後に「なぜ」を 1 文で添える（"We attribute this to …"、"This suggests that …"）。
  - 理論・確率モデルの論文は、数値を図表に任せ、本文は方向と理由を語る。
- **不利な結果・境界条件を本文で書く**（精読で約 2/3）。
  - 例："The one exception is [setting], where [method] trails [baseline] by [margin]; we attribute this to [cause]."
  - **小さい利得は条件つきの主張に変える**：「[タスク B] では [別のボトルネック] が性能を決めるので効きにくい。[部品] は、それがボトルネックのときに最も効く」。
  - ベースラインが追加の資源を使うなら、"conservative in favor of [baseline]" と書く。
- **ばらつきを書く**：
  - ±・std・CI がある論文は 27%、seed の明記は 18% にとどまる。
  - 精読では、seed も分散も示さずに *significantly* を使う Oral が多かったが、真似しない。
  - "mean ± std over [N] seeds" をキャプションか本文に書く。差が小さいときは必ず書く。

## 7. 結論・限界・本文の後ろの節

**結論**
- 語数の中央値は 120（p25–p75 は 99–211）で、本文の 3%。**短い**。見出しは Conclusion が最多（38 本）。"Discussion"、"Conclusion and Limitations" もある。2026 年の Oral は、最後の節を "Discussion" と呼ぶ例が増えていた。
- 1 段落が多い（精読で 29/40）。冒頭は "We presented / introduced [X]" が多い。新しい結果は出さない（精読で 40/40）。
- **序論の問いに答え、意義をもう一度言う**：意義は要旨の最終文と結論の最終文の 2 か所で言う。
- 今後の課題は 1 文で書く。具体的な設計の指針まで書く論文もある。

**限界**
- 規定に無い。本文に限界がある論文は約 3 割にとどまる（見出しに "Limitation" が入る 15%、結論の中で触れる 13%）。精読では、2026 年の Oral で書く例が増えていた（あるバッチで 2026 年が 3/3、2025 年が 1/5）。
- **書く**：結論の中に "**Limitations.**" の run-in で 2–4 文置く。型は「限界 → それぞれに今後の方向を対にする」。
  - 範囲："Our analysis relies on [asymptotic / idealized assumptions] and does not describe [full regime]; we view it as a starting point."
  - 検査していないこと："Our approach covers [checks] but not [checks], which require [input]; our conclusions apply only to [scope]."
  - 規模："We could not test [scale] because of [constraint]; whether [finding] carries over remains open."
- Broader Impact の節は不要（60 本中 0 本）。悪用の道がある研究なら、Ethics Statement で 1–2 文触れる。

**本文の後ろの節**（参考文献の前、番号なし。ページ数に数えない）
- **Reproducibility Statement**：最高評価の 2026 年 60%、2025 年 26% が置く（付録に置く例も含む）。本文に置いた論文では 41 語（34–75）。
  - **索引型にする**：「理論の仮定と証明は [§ / Appendix X]、実験の手順とハイパーパラメータは [Appendix Y]、データは [公開状況]、コードは [匿名リンク / 採択後に公開]」。
  - 公開を約束するだけの Statement は弱い（精読で指摘があった）。
- **Ethics Statement**：人・敏感なデータ・悪用の恐れがあるときに置く。2026 年は 40% が置いていた（50–60 語）。
  - 型は「研究の性質 → 直接の負の影響は想定しない → ただし下流の応用では [配慮] が要る」。
  - データセットの論文は、責任ある取り扱いを本文で述べ、付録を指す。
- **LLM 利用の開示**（2026 年から。LLM が着想や執筆に大きく関わったとき）：2026 年の最高評価 25 本中 11 本が、**付録**に置いていた。
  - 例（約 60 語）："We used [LLM] to [polish the writing / check notation]. All content was verified by the authors, who take full responsibility."
  - このスキルで本文を書いたなら該当しうるので、notes に下書きを書く。
- 謝辞（Acknowledgments）と著者の貢献は、採択版で番号なしの小見出しとして置く。投稿版には謝辞を入れない。

## 8. 図とキャプション

- キャプションの数は中央値 9（4–13）、語数の中央値は 29。
- Fig. 1 は 2 ページ目が最多（47%）、1 ページ目が 22%。
- **キャプションの第 1 文で主張を言い切る**。設定の詳細はキャプションの後半に書く。
- **価値づけてから図に送る**："The resulting structure is strikingly simple; Figure 1 summarizes it."
- 観察 → 仮説 → 手法を、図の 3 段で使い分ける論文がある：gap の観察の図、効果の図、teaser。
- error bar・陰影の意味をキャプションに書く。
- 図の中に本文並みの文字を詰めない。図は構造を見せる。理論の論文でも、概念図が 1 枚あると専門外の読者の入口が広がる（図が 1 枚も無い Oral もあったが、真似しない）。

## 9. 論文の種類による変形

| 種類 | 骨格 | 精読で見た例（`corpus.md`） |
| --- | --- | --- |
| **理論** | gap は「理論が無い」「既知の上界と下界の差」「既知の結果が [制約] でしか言えない」で立てる。<br>流れ：定義（下界と上界の定義を並べ、双対性を 1 段落で解説する）→ 手で計算できる小さな例 → 定理（内容の名前つき）→ 平易な読み・含意 → 既知の結果の回収 → proof sketch（本文）と証明（付録）。<br>タイトルに名前を入れない。図が無くても通るが、概念図を 1 枚置く | Transformers are Inherently Succinct、Computational Explorations of Total Variation Distance、Theory on Mixture-of-Experts in Continual Learning、InfoNCE Induces Gaussian Distribution |
| **理論＋手法** | 要旨と序論は「診断（"We argue that …" / 標準手法の前提）→ 洞察 → 提案」の順。<br>流れ：標準手法の欠点を補題・命題で証明 → 提案 → 提案の性質の定理 → 実験で補題を 1 つずつ回収（"This corroborates Lemma [n]"）→ 命題の番号つきの問いで結果を語る | Why DPO is a Misspecified Estimator and How to Fix It、Better autoregressive regression with LLMs via regression-aware fine-tuning、Information Shapes Koopman Representation、Quotient-Space Diffusion Models、Recovering Manifold Structure Using Ollivier Ricci Curvature |
| **手法** | 前提の指摘か観察から始める。<br>流れ：課題 (1)(2) → 洞察（類推か仮説で導入）→ 部品（狙い → 設計、素朴な案を退ける）→ 先行を特殊例として回収 → 公平な比較（パラメータ数・計算量をそろえる）→ アブレーション → 不利な結果と条件つきの主張。<br>貢献の箇条書き（3 項目） | Rodrigues Network for Learning Robot Actions、Backtracking Improves Generation Safety、Proxy Denoising for Source-Free Domain Adaptation、Hyperparameter Trajectory Inference with Conditional Lagrangian Optimal Transport、DTO-KD、RefineStat、GrabS |
| **分析・理解** | 流れ：通念・前提 → 1 文の問い → 1 文の仮説 → 偽の相関なら成り立たない予測を列挙 → 1 因子だけを動かす統制実験と、構造を壊す対照 → 発見を太字の主張文で → 範囲の限定（"Although [objects] are not exact instances of [setting], these diagnostics suggest …"）。<br>タイトルは主張か名詞句。知見を 1 文の命題として独立に表示すると、査読者が検証の対象を取り違えない | Sequences of Logits Reveal the Low Rank Structure of Language Models、The Geometry of Categorical and Hierarchical Concepts in Large Language Models、Severing Spurious Correlations with Data Pruning、Overparametrization bends the landscape |
| **大規模の実証・システム** | 提案先行か観察先行で書き、要旨と序論に数値を置く。<br>流れ：交絡の管理と公平性を言葉で明示（違いを 1 つの層だけにする、独自の比較指標で 1 つの数にまとめる）→ 設計探索の各段を「先行研究の値 → 制御比較 → 決定」で閉じる → 設計選択の索引の表 → コード・重み・データの公開を前に出す。<br>序論の段落を実験の節に 1 対 1 で対応させる | Transfusion、OLMoE、Representation Alignment for Generation、Eagle、NV-Embed、MetaEmbed |
| **データ・ベンチマーク** | gap は「既存の評価が [範囲] を覆わない」「[指標] が無い」で立てる。<br>流れ：作り方を段階ごとに「どれだけ捨てたか・どれだけ節約したか」の数値で書く → 人や正解との比較でベンチマーク自体の妥当性を示す → 序論の問い（Q1–Q3）を節と発見に 1 対 1 で対応させる → 何がまだ解けないかを数値で示す。<br>関連研究に「答える問い」の列を持つ比較表を置く | OmniCorpus、MMQA、EigenBench、World-In-World、Generative Universal Verifier as Multimodal Meta-Reasoner |

## 10. 紙面の配分

本文は 2025 年が 10 ページ、2026 年は投稿時 9 ページ・採択版 10 ページ。参考文献・付録・本文の後ろの節は数えない。
- 下の語数は **散文だけ** の中央値で、合計は約 4,780 語（p10–p90 は 4,060–5,710）。
- 2026 年に 9 ページで投稿するなら、約 10% 少なく見積もる。
- 式の多い論文は、散文が少なめになる。

| 節 | 語数の中央値（p25–p75） | 本文に占める割合 |
| --- | --- | --- |
| 要旨 | 192（165–217） | 4% |
| 序論 | 688（591–862） | 15% |
| 関連研究・Background（ある場合） | 579（467–841） | 13% |
| Preliminaries（ある場合） | 636（467–764） | 13% |
| 手法・理論 | 1,604（1,201–2,282） | 34% |
| 実験 | 1,338（1,054–1,538） | 28% |
| 分析・アブレーション（独立の節がある場合） | 437（222–1,172） | 10% |
| 結論 | 120（99–211） | 3% |

- 節の数は中央値 6、小節は 7。
- 最も多い並びは「序論 → 関連研究 → 手法 → 実験 → 結論」（60 本中 18 本）。
- 93% の論文が本文から付録を参照する。言い回しの例：
  - "See Appendix [X] for …"
  - "Due to space limits, we state the necessary setup here and leave the details to Appendix [X]."
  - "For space, we report [one] here and defer [other] to Appendix [X]."
  - 括弧に入れて文の流れを止めない。
- **本文に残すもの**：定義、定理の主張と直観、設計の理由、主表、鍵となるアブレーション、対照実験の論理、結果の解釈。
- **付録に送るもの**：証明、ハイパーパラメータ、追加のモデル・データセット・言語、プロンプト全文、定性例、詳しい関連研究、感度分析。
