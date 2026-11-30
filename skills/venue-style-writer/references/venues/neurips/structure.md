# NeurIPS の構成の型：物語の設計と節ごとの型

根拠は 3 つ（詳細は `corpus.md`）。英語の型の文は `phrasebook.md` にある。

- NeurIPS 2025 の最高評価論文 60 本の本文の集計。「60 本中」「%」で示す。
- 精読した 40 本の段落単位の分析。「x/40」、バッチごとなら「x/8」で示す。
- 採択 5,849 本の要旨・タイトルの比較（最高評価 833 本 vs それ以外）。

## 目次

0. 物語の設計（書く前に埋める）
1. タイトル
2. 要旨
3. 序論
4. 関連研究
5. 手法・理論
6. 実験・分析
7. 結論・限界・Paper Checklist
8. 図とキャプション
9. 論文の種類による変形（理論・手法・分析・システム・D&B・Position）
10. 紙面の配分

---

## 0. 物語の設計（書く前に埋める）

NeurIPS の最高評価論文は、精読した 40 本のほとんどが **「1 つの問いへの答え」か「1 つの通念・前提への挑戦」** として読めるように組まれていた。文を書く前に次を埋める。

| # | 項目 | 書き方 | 最高評価論文での頻度 |
| --- | --- | --- | --- |
| 1 | 一文要約 | "We show that [finding], which [overturns / explains / generalizes] [prior view], and use it to [method / analysis]." | — |
| 2 | 挑む前提・中心の問い | 通念（"[X] is thought to require [Y]"）、最も近い先行研究の前提、未解決の問題、既知の上界と下界の差、のどれか。問いは 1 文で | 前提への挑戦 バッチごとに 4–5/8。序論に疑問文 37%（60 本中） |
| 3 | gap の証拠 | 自前の観察（序論の図・予備実験）、導出から出る逆説、文献の状態（未解決・差）、散らばった先行の観察を 1 つの原因に束ねる、先行の失敗の小さな例 | — |
| 4 | 2 項の構造 | 「2 つの系統の長所と短所 → 両方の長所を得られるか」「課題 (1)(2) → 技法 (1)(2)」 | 精読で多数 |
| 5 | 特殊例として回収する既知の結果 | "[parameter] = [value] recovers [prior method]" | 25%（60 本中）。理論・手法の論文の大半 |
| 6 | 理論の役割 | 定理があるなら、主張そのもの / 設計の導出 / 現象の説明 / 実験で検証する予測 のどれか | 定理 35% |
| 7 | 主張と証拠の地図 | 主張ごとに定理か実験を 1 対 1 で対応させる。交絡があれば何を固定して何を動かすかを決める | — |
| 8 | 範囲と限界 | 何を主張し、何を主張しないか。手法が不利になる条件。限界の段落に書く 2–3 点 | — |

**骨格を最後まで通す**：序論の問い（Q1–Qk）や課題 (i)–(iii) を、手法の小節の割り当て（"(i) and (ii) are addressed in Section 4.1"）、実験の見出し、結論での 1 行ずつの答えまで通す。精読で最も読みやすかった論文はどれもこの対応を持っていた。

## 1. タイトル

| 型 | 最高評価論文 | 例の構造 |
| --- | --- | --- |
| 名前: 説明 | 43%（それ以外 44%。Oral だけだと 33%） | [Name]: [What it does] for [Task] |
| 主張の文 | 4.1%（それ以外 2.6%、z = +2.5） | "[X] Is Always Better Than [Y]"、"[X] Does Not Arise from [Y]"、"Scaling [X] Can Enable [Y]" |
| 問い | 1.8%（それ以外 1.0%、z = +2.0） | "Is [X] Necessary? [Subtitle]" |
| 記述の名詞句 | 理論に多い | "Optimal [Bounds] for [Setting]"、"[Analysis] of [Object] in [Regime]" |
| Position | Position のすべて | "[Actor] Should [Action]"、"Position: [Claim]"、命令形 |

- *for* を含むタイトルは最高評価で少ない（35% vs 41%、z = −3.2）。長さの中央値 9 語。
- **理論・分析の論文は名前を付けず、結果や主張をタイトルにする**（精読のバッチごとに理論 2/2、3/3）。名前つきは手法・システム・データの論文。
- 2–3 案を出す：(a)「名前: 説明」、(b) 主張・問いの型、Position なら (c) 立場の文。

## 2. 要旨

**数字**：語数の中央値 182（p10–p90 は 134–227）、7 文（5–10）、平均文長 23 語。最高評価とそれ以外で長さの差は無い。

| 文 | 働き | 注意 |
| --- | --- | --- |
| S1 | 文脈（＋限界） | 65% が文脈から入る。1 文目で文脈と限界を *yet / but* で同居させる型が多い（"[Technique] has become standard for [task], yet [limitation]."）。**We から入る**のは 16%（それ以外 13%）で、Oral の手法論文に見られる |
| S2 | gap・問い | 通念の提示 → 挑戦（"A common assumption is … We test this directly."）、問い（"We study whether and how …"）。最高評価の要旨は文頭の *However,* が少ない（34% vs 38%、z = −2.3） |
| S3 | 転回 | "In this work, we …"、"We introduce / present …"、"We show that …"。**最高評価は *we propose* が少なく（38% vs 45%、z = −3.6）、*we show* が多い（16% vs 11%、z = +3.8）** |
| S4–S5 | 仕組み・発見 | 精読では性能の数値を入れる要旨が約 4 割。main の分析・理論の論文は数値を入れず、主張の向きで言う。入れるなら "up to [x]×"、"[a] vs. [b]" |
| S6 | 意義・公開 | 意義・含意（"These results suggest …"、分野ごとの含意）か、コード・データの公開で締める。両方ある場合は意義が先 |

- 最高評価の要旨に少ない語：*extensive experiments*（15% vs 20%、z = −3.3）、*framework*（37% vs 43%、z = −3.3）、*novel*（29% vs 34%、z = −2.9）、*Specifically,*、*enhance*、*strategy*、*state-of-the-art*。log-odds では *experimental, methods, utilizing, leverages, especially, baseline, effective, extensive, particularly, proposed, existing, demonstrate*。
- 最高評価の要旨に多い語：*we show*、*surprisingly*（3.4% vs 1.9%、z = +2.6）、*we prove / theorem*（傾向）。log-odds では *scaling, unclear, tradeoff, laws, uncover, why, suggest, quantifies, necessary, strictly, failures, bounds, question, find*。→ **「なぜ・どこまで・何が必要か」を明らかにする語彙** で書く。
- 投稿版では要旨にコードの URL を書かない（匿名性）。Position は要旨で立場を述べる（規定）。

## 3. 序論

**数字**：語数の中央値 623（p25–p75 は 521–808）、本文の 15%。段落は 10 個。平均文長 24 語。

**段落の型**（精読 40 本の多数派）：

| 段落 | 働き | 型（詳細は `phrasebook.md` 2） |
| --- | --- | --- |
| P1 | 文脈 | 分野の成功・重要性か通説から入る（バッチで 7/8）。具体的な問い・フックから入る論文もある。"In recent years," は使わない（0/40） |
| P2 | 既存の系統と前提 | 2 つの系統の長所と短所、先行研究が置いている前提、散らばった先行の観察（"In [n], …"）を並べて最後に 1 文で「同じ原因の現れ」とまとめる |
| P3 | gap・問い | 前提が崩れる場面、導出から出る逆説、未解決の差。**問いを独立した行・斜体・番号（Q1–Qk）で置く** 論文が多い。広い問いから量で答えられる問いへ二段で絞る型もある |
| P4 | 答え | "In this work, we …"（バッチで 5–6/8）、"To address these challenges, we introduce …"、"We answer this question affirmatively by …"。鍵となる洞察を "Our key insight is that …" と名指しする論文は 23% |
| P5 | 結果の予告 | 主な発見を先に言う（精読の大半）。理論論文は **主定理の informal 版を序論に置く**（純粋な理論論文に多い。"Theorem 1.1 (informal)"） |
| 貢献 | 列挙（任意） | 箇条書き 40%（60 本中）、項目は 3（最大 6）。精読では「箇条書きなし」も半数前後で、代わりに Problem / Solution の run-in、節ごとの予告、§ 参照を織り込んだ段落を使う |

**貢献の書き方**：項目は "We + 動詞"（propose / introduce / prove / show / provide / validate）か、1 項目だけ手法名を主語にした主張文（"[Name] achieves …"）。各項目に節・定理の番号を添える。

**序論で控えること**：論文構成の段落はほぼ無い（2–8%）。"To the best of our knowledge" は少ない（17% の論文、各 1 回）。"the first" を何度も繰り返さない。序論に数式を並べない（理論の設定に要るときだけ）。

**Fig. 1**：序論で Fig. 1 を参照する論文は 43%。置き場所は 2 ページ目の上が最多（51%）。役割は、gap の証拠（配置だけ変えると結果が変わる、など）、結果の teaser、概念の対比、手法の全体図。

## 4. 関連研究

**数字**：語数の中央値 370（関連研究がある 42 本、p25–p75 は 289–496）、本文の 8%。平均文長 22 語。

**位置**（60 本中）：序論の直後 58%、独立した節なし（序論・Preliminaries・結果の節に統合）35%、終盤（実験の後か結論の直前）7%。精読では、詳しいレビューを付録に回すと本文で宣言する論文が複数あった（"For a comprehensive review, see Appendix [X]."）。

- **本文の関連研究は短い**（1–5 段落）。太字の run-in で 2–4 個に切る（精読で約半数）。
- **各段落を本研究との差、または先行研究に欠けているもので締める**（関連研究のある論文のほぼ全部）："In contrast, we …"、"Unlike [line], which [assumption], our approach …"、"In this work, we …"。
- 最も近い先行研究は名指しで違いを書く（"[Closest work] also [shared element]; unlike it, we [difference], because [reason]."）。直交する研究は "can be combined with" で処理する。
- **先行研究を自分の定式化の特殊例として書く** と、差分の説明が 1 文で済む（`style.md` 2.3）。
- 引用の形は `style.md` 6。

## 5. 手法・理論

**数字**：手法・理論の節の語数の中央値 1,745（p25–p75 は 1,226–2,870）、本文の 38%。Preliminaries / Background を持つ論文 27%（中央値 582 語）。平均文長 22 語。

**手法の節**

- **冒頭で地図を示す**（精読で約半数）："In this section, we …"、"[Method] consists of [N] components …"、課題リスト (i)–(iii) を小節に割り当てる（"(i) and (ii) are addressed in Section 4.1, and (iii) in Section 4.2"）。
- **素朴な案を挙げて退ける**（精読で多数）："A natural first attempt is to [naive approach]. This fails because [reason], so any solution must [requirement]."
- **観察 → 設計**：問題を測定・解析で示してから "To address this, we …"、"Guided by the observation that …" で部品を置く。課題 (1)(2) と洞察 (1)(2) を 1 対 1 に。
- **記法がそろってから先行研究と比べる**：手法の節の末尾に "Relation to prior work." を置き、先行手法を自分の変数の特殊例として言い直す。
- 太字の run-in 見出し（"**[Component].**"）で部品・設計の理由を区切る（精読でほぼ全部）。

**理論の出し方**（定理を持つ論文）

1. **仮定に名前を付けて列挙する**（"Assumption 1 ([name])"、または定理文の中の "Let …"）。仮定の妥当性を一言で守る（"Assumption 2 is mild: it holds, for instance, for …"）。
2. **直観を先に**："Intuitively, …"、独立した直観の小節（概算であると明言）、論文を通して使う小さな例・トイ例を先に置いて後で回収する。
3. **定理の名前を平易な主張にする** 型がある（"Theorem 3 ([plain-language claim])"）。純粋な理論論文は序論に informal 版を置き、"(informal; see Theorem 5 for the formal statement)" と対応させる。
4. **定理の後に平易な読み**（全部）："In words, …"、"In other words, …"、Remark で仮定の緩和と既知の結果との関係、"This result does not imply [stronger claim]; rather, it explains why …"。定理の後に「実用上の含意」を (i)(ii) で箇条書きにする型もある。
5. **証明は付録**（ほぼ全部）。節の冒頭で一度 "All proofs are deferred to Appendix [X]." と宣言するか、定理ごとに付録の番号を指す。証明の骨格（障害を番号で並べ、各障害を小節へ前方参照する）を本文に 1 段落置くと長い証明でも迷子にならない。
6. **既知の結果を回収する**（理論の論文の大半）：既知の公式・上界・古典的な性質と一致することを示し、"so our analysis strictly generalizes [ref]" と言う。
7. **理論と実験を対応させる**：定理ごとに「理論のレート」と「実測の傾き」を 1 つの表に並べる。定理から予測を引き出し（"[Theorem] further predicts that …"）、統制実験で確かめる。
8. 非厳密な予測と厳密な定理を二層に分け、どちらがどちらかを明示する論文もあった。

## 6. 実験・分析

**数字**：実験の節の語数の中央値 1,260（p25–p75 は 968–1,485）、本文の 28%。独立した分析・アブレーションの節（18 本）は 656 語。平均文長 20.6 語。

- **冒頭で問いを示す**：RQ を明示する論文は 10%（60 本中）。精読では各節を問いや仮説で開く型が多い（"To test the hypothesis that …"、"[Theorem] predicts that …. We test this by …"）。
- **太字の run-in**：**Setup.** / **Results.**、**Set up of Figure [n].** / **Comments on Figure [n].**（手順と読み方の対）、**Hypothesis.** / **Evaluation.**。
- **見出しとキャプションの第 1 文を主張の文にする**（精読でバッチごとに 2–5/8）："**[Component] [verb] [comparison] in [setting].**"、番号つきの主張の見出し（"1. [Finding]."）。
- **交絡を切り分ける**：「[X] を固定して [Y] だけを変えた」。部品を意図的に壊した対照実験（"we deliberately [break] [component]; meaningful results appear only when …"）。自明なベースライン（ランダムに答えるモデルの値）で指標を較正する。
- **性能差を分解する**（D&B に多い）：入力を真値・人手・言い換えに差し替え、「見る力・推論・知識」のどこが欠けているかを特定する。
- **結果の語り**：数値を本文に書く（精読の大半）。"(a vs. b)"、"from a to b"、"up to [x]×"、「少ない資源で同じ性能」（パラメータ数・データ量・センサー数の削減率）。原因を付ける（"We attribute this to …"、"which suggests that …"）。
- **不利な結果・境界条件を本文で書く**（精読で多数）：手法が不利になる場合を箇条で挙げ、それぞれの仕組みを添える。予想外の結果には、査読者が抱く疑いを先に処理する（"Although this may seem surprising, we verify in Appendix [X] that our implementation reproduces …"）。
- **ばらつきを書く**：±・std・CI がある論文は 33%、seed の明記は 17%。最高評価論文でも少ないが、Checklist の 7 は error bar の定義と計算方法を求める。"mean ± std over [N] seeds" をキャプションか本文に。差が小さいときは必ず書く。

## 7. 結論・限界・Paper Checklist

**結論**：語数の中央値 184（p25–p75 は 117–256）、本文の 4%。見出しは Conclusion が最多（38 本）。"Conclusion and Limitations" が 5 本、Discussion が 8 本。

- 結論は 1 段落が多い（精読でバッチごとに 4–6/8）。冒頭の語句を結論で繰り返す「ブックエンド」も多い。新しい結果を出さない。
- **序論の問いに 1 行ずつ答える**型が強い（"We conclude by revisiting the questions raised in Section 1. Q1: …"）。
- 展望は 1 文（"We hope / believe …" は 22%）。今後の課題に触れる論文は 35%。

**限界**

- 本文に限界がある論文は約半数（見出しに "Limitation" が入る 25%、結論の中で触れる 23%）。**付録に回すと本文で予告する論文は精読で 0 本**。Checklist の回答だけで済ませている論文も多い。
- **真似しない**：限界の段落を本文に置く。結論の中に "**Limitations.**" の run-in で 2–4 文、または独立の節。型は「限界 → 理由・緩和・影響の向き → 今後」。
  - 範囲："Our evaluation covers only [scope]; extending it to [case] would require [what]."
  - 計算資源："Because of [constraint], we could not [scale / setting]; whether [finding] carries over remains open."
  - 仮定："[Theorem] assumes [assumption], which fails when [case]."
  - 上限・下限："Since [data] may overlap with [training data], the scores are best read as an upper bound."
- **否定的な社会的影響**：本文で触れる論文は 7–20%（精読でバッチごとに 0–3/8）。攻撃・生成・監視に使える研究なら、結論か限界の段落で 1–2 文（悪用の道 → 緩和策）。基礎理論なら書かなくてよい（Checklist で NA と理由）。
- Impact Statement の節は不要（ICML と違う）。

**Paper Checklist**（本文の後ろ。著者が埋める）

- このスキルは notes に回答の下書きを書く：主張（要旨・序論の主張が結果と合うか）、限界、理論の仮定と証明、再現性、データとコードの公開、実験の設定、統計的な有意性（error bar）、計算資源、倫理規定、broader impact、安全策、既存資産のライセンス、新しい資産のドキュメント、クラウドソーシングと人を対象にした研究、IRB、LLM の利用。
- 各項目に Yes / No / NA と、本文のどこが根拠か（節・図表の番号）を書く。No なら理由（"error bars are not reported because it would be too computationally expensive"）。

## 8. 図とキャプション

- キャプションの数は中央値 7（1–12）。語数の中央値 28。Position 論文は図が少ない。
- Fig. 1 は 2 ページ目の上が最多（51%）。1 ページ目は 5% だけ（タイトル・要旨・序論の冒頭で 1 ページ目が埋まる）。
- **キャプションの第 1 文で主張を言い切る**（精読でバッチごとに 3–5/8）。設定の詳細はキャプションの後半か本文の "Set up of Figure [n]."。
- 図の読み方を本文で案内する（"As Fig. 1 shows, holding [component] fixed and changing only [factor] alters [outcome] substantially."）。
- error bar・陰影の意味をキャプションに書く（"Shaded regions show ±1 standard error over [N] networks."）。
- 本文から付録の図番号を直接参照して主張の根拠にしない（本文だけで主張を検証できるようにする）。

## 9. 論文の種類による変形

| 種類 | 骨格 | 精読で見た例（`corpus.md`） |
| --- | --- | --- |
| **理論** | gap は「未解決の問題」「既知の上界と下界の差」「対立する理論」。序論に informal 版の主定理 → 問題設定 → 直観（トイ例）→ 定理（仮定に名前）→ 平易な読み → 既知の結果の回収 → 証明の骨格（本文）と証明（付録）→ 実験で検証（任意）。タイトルに名前を入れない。結論が無い論文もあったが、要点と未解決の問いを 1 段落書く | Optimal Mistake Bounds for Transductive Online Learning、Generalized Gradient Norm Clipping & Non-Euclidean (L0, L1)-Smoothness、Robust learning of halfspaces under log-concave marginals、Dynamical Decoupling of Generalization and Overfitting … |
| **手法** | 前提の指摘か観察 → 課題 (1)(2) → 洞察 (1)(2) → 部品 → 先行を特殊例として回収 → 公平な比較 → 壊した対照実験・アブレーション → 境界条件。貢献の箇条書き（3–4） | Mean Flows for One-step Generative Modeling、Adjoint Schrödinger Bridge Sampler、Auto-Compressing Networks、Perception Encoder |
| **分析・科学** | 通念 → 問い → 仮説 → 交絡を固定した実験 → 理論からの予測と検証 → 発見を主張の見出しで → 分野ごとの含意。タイトルは主張か問い | On the Closed-Form of Flow Matching、Is Noise Conditioning Necessary?、1000 Layer Networks for Self-Supervised RL、Measuring and Controlling Solution Degeneracy …、Utility Engineering |
| **システム** | ワークロードの測定 → 2 つの課題 → 2 つの洞察 → 設計 → 実運用の指標での倍率 | ElasticMM、PhySense |
| **D&B** | 既存データの欠陥（✓/✗ の比較表、"No existing [resource] simultaneously offers …"）→ 作り方（出典、包含・除外の基準、段階と件数）→ 品質管理の数値（二重注釈、裁定、一致度、残存誤り率）→ ライセンス・ホスティング・倫理審査を本文に → ベンチマークの結果で「何がまだ解けないか」を数値で → なぜ解けないかを分解 → 汚染への注意と非目標 | NOVA、CoralVQA、OrthoLoC、BEDLAM2.0 |
| **Position** | 立場をタイトル（should / must / 命令形 / 問い）・要旨（"This position paper argues that …"）・序論（1 文だけの段落か枠）の 3 か所で → 判断の基準を定義（例：legitimacy と credibility）→ 論点の地図 → 証拠（法、事例、統計、文献）→ **Alternative Views**（独立の節で 2–4 個、相手の言葉で見出しにし、譲歩してから反論）→ 主体ごとの提言（研究者・学会・政策）。新しい実験は無くてよい | NeurIPS should lead scientific consensus on AI policy、Stop the Nonconsensual Use of Nude Images in Research、Machine Unlearning Doesn't Do What You Think、Position: Machine Learning Conferences Should Establish a "Refutations and Critiques" Track |

## 10. 紙面の配分

本文 9 ページ（参考文献・チェックリスト・付録は別。採択後は 10 ページ）。下の語数は **散文だけ** の中央値で、合計は約 4,610 語（p10–p90 は 3,820–5,860）。式の多い論文は少なめになる。

| 節 | 語数の中央値（p25–p75） | 本文に占める割合 |
| --- | --- | --- |
| 要旨 | 188（162–207） | 4% |
| 序論 | 623（521–808） | 15% |
| 関連研究（ある場合） | 370（289–496） | 8% |
| Preliminaries（ある場合） | 582（415–708） | 14% |
| 手法・理論 | 1,745（1,226–2,870） | 38% |
| 実験 | 1,260（968–1,485） | 28% |
| 分析・アブレーション（独立の節がある場合） | 656（394–1,082） | 15% |
| 結論 | 184（117–256） | 4% |

節の数は中央値 6、小節 8。最も多い並びは「序論 → 関連研究 → 手法 → 実験 → 結論」（60 本中 18 本）、次が「序論 → 手法 → 結論」（5 本、理論論文に多い）。88% の論文が本文から付録を参照する（"Details are included in Appendix [X]."）。本文に残すのは、中心の主張ごとに 1 つの図か表とその読み方、理論なら定理と直観。付録に送るのは、証明、拡張したレビュー、ハイパーパラメータ、標準偏差つきの完全な表、感度分析。
