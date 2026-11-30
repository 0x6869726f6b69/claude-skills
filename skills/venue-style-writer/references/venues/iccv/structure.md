# ICCV の構成の型：物語の設計と節ごとの型

根拠：ICCV 2025 の最高評価論文 127 本の本文の集計（「127 本中」「%」）、精読した 40 本（Oral 24 + Highlight 16）の段落単位の分析（「x/40」）、全採択 2,701 本の要旨・タイトルの比較（`corpus.md`）。英語の型の文は `phrasebook.md` にある。

## 目次

0. 物語の設計（書く前に埋める）
1. タイトル
2. 要旨
3. 序論
4. 関連研究
5. 手法
6. 実験
7. 結論・限界
8. Fig. 1 とキャプション
9. 論文の種類による変形
10. 紙面の配分

---

## 0. 物語の設計（書く前に埋める）

精読した 40 本で、最高評価論文と普通の論文を分けているのは文の飾りではなく **論証の骨格** だった。英語の質が粗い Oral もある（非母語話者らしい文法の論文も複数ある）。だから文を書く前に、次の 8 項目を埋める。埋まらない項目があれば、それは文章ではなく研究の側の課題なので、著者への提案に回す。

| # | 項目 | 書き方 | 最高評価論文での頻度 |
| --- | --- | --- | --- |
| 1 | 一文要約 | "We show that [finding / insight], and use it to build [method] that [result] on [benchmarks]." | — |
| 2 | 問題の定義 | 入力・出力・設定（何が与えられ、何を求めるか） | 手法の節は "Given [input], we aim to …" で始まる型が多い |
| 3 | gap と、その **2 種類以上の証拠** | 既存の系統を順に挙げ、それぞれの限界を言う（代替案の階段）。証拠は ①自分で測った数値 ②失敗例の図 ③先行研究の暗黙の前提の指摘 ④構造的・理論的な議論 ⑤資源（データ・指標）が無いことを数えて示す、から 2 つ以上 | 先行研究の前提の指摘 ≈ 30/40、自分の測定や図 ≈ 20/40。Highlight の 1 バッチでは 8/8 が 2 種類以上 |
| 4 | 鍵となる洞察 | 手法が **なぜ** 効くかの一文。"Our key {insight \| observation \| idea} is that …" か、見方の転換（"Rather than treating X as Y, we cast it as Z"）、要因の分解（"We identify two factors that govern …"） | 要旨で洞察を明示 ≈ 17/40。本文で key insight / idea / observation と名指し 20%（127 本中） |
| 5 | 設計と理由 | 鍵となる設計は 1–2 個に絞り、gap の数と部品の数を 1 対 1 に対応させる。各設計に「素朴な案 → この設定で駄目な理由 → 我々の選択」 | 問題とモジュールの 1 対 1 対応 6/8（Oral の 1 バッチ）。設計理由を目的節で書く 40/40 |
| 6 | 主張と証拠の地図 | 主張ごとに、それを支える表・図・アブレーションを決める。比較の公平さの条件も決める | 公平さを明記 ≈ 26/32 |
| 7 | Fig. 1 で伝えること 1 つ | 問題（失敗例）か、結果（teaser）か、概念か。1 枚で 1 つのメッセージ | 1 ページ目に Fig. 1 があるのは 84% |
| 8 | 貢献（通常 3 項目）と限界（1–2 個） | 貢献の最後の項目は実験の主張にする。限界は具体的な原因つき | 貢献リスト 32/40、うち 3 項目が最多 |

**骨格の用語を固定する**：鍵となる用語（gap の名前、2 要因の名前、比喩）を、タイトル・要旨・序論・手法の小見出し・実験の小見出し・結論で同じ語のまま使う（精読した論文の 5/8 前後で見られた）。LoftUp は「architecture と objective」の二分を要旨・序論・関連研究の小見出し・手法の節・実験の小見出しで繰り返し、どこを読んでも論文の地図の上の位置が分かるようにしている。SalBias は gap に名前を付け、結果をすべて「その gap の何 % を埋めたか」で語る。

## 1. タイトル

| 型 | 最高評価（327 本） | 例の構造 |
| --- | --- | --- |
| 名前: 説明 | 64%（Oral 52%、Highlight 67%） | [Name]: [Key idea / means] for [Task]、[Name]: [Verb-ing] [object] via [means] |
| 名前なしの記述・概念の名詞句 | 36%（Oral 48%） | 問題名・現象名そのもの（"[Adjective] [Task]"、"[Concept] Prior"）。課題や概念の新しさが売りの論文 |
| 主題: 問い | 1% 前後 | 分析論文（"[Topic]: What does [model] know about [X]?"） |

- 長さの中央値 9 語（p10–p90 は 6–12）。Oral は 8 語でやや短い。
- 説明部は前置詞句で手段・対象・条件を入れる：*for* [task]（43%）、*via* [means]（13%）、*with*（16%）。
- 説明部の先頭に、既存との差を表す形容詞を置く型：*Training-Free*、*Inversion-Free*、*Deterministic*、*Non-Conservative*。
- 名前は機能を表す合成語か頭字語（Null+Swap、Re+Cam のような）。発音でき、本文で何度も使える長さにする。
- 疑問形・"Is All You Need"・"Towards" はどれも少数（1–4%）。
- **2–3 案を出す**：(a)「名前: 説明」、(b) 名前なしの記述型（鍵となる考え・問題名を中心に）、必要なら (c) 説明部の先頭に差分の形容詞。

## 2. 要旨

**数字**：語数の中央値 168（p10–p90 は 134–212）、文数 7（5–10）、平均文長 22 語。最高評価の要旨は、提案の文が全体の約 1/3 の位置（7 文なら 2–3 文目）に来る。手法やデータセットの名前が入るのは 90%。

**move の順**（40 本のうち、文脈か課題から始めるのが約 34 本、提案から始めるのが 5 本）：

| 文 | 働き | 注意 |
| --- | --- | --- |
| S1 | 文脈：課題とその重要性 | 分野全体の決まり文句（"In recent years, deep learning …"）で始めない。課題を名指しする |
| S2 | gap：何が、なぜ足りないか（原因まで） | "However," で始める要旨は最高評価で 38%（それ以外 44%）。譲歩（"Despite …", "While …"）や、S1 の中に "yet" で組み込む形もある |
| S3 | 洞察・見方（任意だが強い） | "We show / find that …"、"We identify two factors …"、"At the core of [Name] is …"。最高評価の要旨は *we show* 7.6% vs 3.8%、*we derive* 8.0% vs 3.9% |
| S4 | 提案 | "We present [Name], a [category] that [capability]." *we present* は最高評価で 18% vs 12.5%。*we propose*（56%）も普通 |
| S5–S6 | 仕組み（鍵となる部品 1–2 個を、働きで） | 部品の名前を全部並べない。"framework / module / mechanism / strategy" より、何をするかを動詞で |
| S7 | 結果 | 何で何を示したかを具体的に。数値を入れるのは 40 本中 12 本程度で、入れるなら 1–2 個の相対値（効率が売りの論文はほぼ必ず倍率・% を入れる）。"Extensive experiments demonstrate the effectiveness" は最高評価で少ない（1.1 節の表） |
| S8 | 公開・意義（任意） | 最後の文が結果の主張 42%、コード・データの公開 32%。投稿版では身元が分かる URL を書かない（"Code will be released."） |

**分析・理解型の要旨**（Traces など）：手法も数値も無く、「先行研究の見方 → 我々の見方 → 発見 1 → より強い発見 2 → 条件」だけで作る。

## 3. 序論

**数字**：語数の中央値 637（p25–p75 は 558–725）、本文の 15%。段落は 5–7 個。平均文長 22.6 語（手法と並んで長い部類）。序論で Fig. 1 を参照するのは 63%。

**段落の型**（精読 40 本の多数派）：

| 段落 | 働き | 型（詳細は `phrasebook.md` 2） |
| --- | --- | --- |
| P1 | 課題の定義と重要性 | "[Task] is a fundamental problem in [field], underpinning [A, B, C]." / "Given [input], [task] aims to [output]." 40 本すべてが課題の重要性か定義から入る。"In recent years," で始めるのは 124 本中 3 本だけ |
| P2 | 既存の系統と、それぞれの限界（代替案の階段） | 素朴な案 → 別の系統 → 最近の最も近い手法、と順に挙げ、各段を "However, / Yet, / Nonetheless," で退ける。最後の段の限界を、この論文が外す（Oral の 1 バッチで 6/8） |
| P3 | gap の証拠 | 自分で測った数値（"we find that x% of …"）、失敗例の図（"as shown in Fig. 1"）、先行研究の暗黙の前提（"These methods implicitly assume …"）。**ここが論文の説得力を決める**。2 種類以上を組み合わせる |
| P4 | 洞察と提案 | "To address these limitations, we present [Name] …"（転回の文は 40/40 にあり、"To address …" 型が多い。"Inspired by / Motivated by / Building on [observation]" も多い）。続けて鍵となる設計 1–2 個と、それが効く理由（"It matters for two reasons: (1) …, and (2) …"） |
| P5 | 結果の予告（任意） | 数値つきで予告するのは少数。予告するなら最強の比較手法との差を 1–2 個 |
| 貢献 | "In summary, our contributions are as follows:" + 箇条書き | 127 本中 63% が箇条書き、69% が貢献をまとめる文を持つ。項目数の中央値 3（p10–p90 は 3–4）。精読した Oral の 1 バッチでは貢献リストのある 7 本すべてが 3 項目 |

**貢献の箇条書きの作り方**：

- 書き出しは "We propose"（32 本）、"We introduce"（20）、"We present"（11）、"We demonstrate / conduct / design"（各 6）、"We show"（5）、"We construct"（4）、"We identify"（3）。
- 各項目に **何が新しいか（名詞）** と **何をもたらすか（効果）** を入れる。"We propose a distillation strategy." のような部品名だけの項目は弱い。
- 最後の項目を実験の主張にするのが多数派（約 3/4）。"Extensive experiments …" で始めるより、"Experiments on [X, Y, Z] show that [Name] [具体的な効果]" と範囲と効果を書く。
- 貢献の項目は断定で書く（ヘッジつきの貢献は 0/8）。
- 分析型の論文は「提案」の代わりに「先行研究との違い（3 つ）→ 問い（2 つ）→ 主な発見（3 つ）」を並べる型がある（Traces）。

**序論でしないこと**（精読 40 本でほぼ 0）：式を書く（0/40）、論文の構成の段落（"The rest of this paper is organized as follows"：127 本中 2 本）、自分の限界を述べる、先行研究を限界抜きで年代順に語る、"Contributions" の見出しを立てる。

## 4. 関連研究

**数字**：語数の中央値 428（本文の 10%）。平均文長 19.6 語（短め）。序論の直後に置くのが約 38/40（実験の後に置くのは分析論文などの少数）。

- **太字の run-in 見出し（`\paragraph{}`）で 2–4 個に切る**：30/40。最頻は 3 個。番号つきの小節は少数。
- 並べ方は「広い → 狭い」の漏斗（自分に近づく順）か、隣接タスク → 同じタスク。
- 引用はカテゴリごとに束ね（"[Category] methods [main idea] [refs]."）、代表的な手法は 1 本 1 文で "[Method] [n] + 現在形の動詞" で紹介する。1 本ずつ長く要約しない。
- **各段落を本研究との差分で締める**（少なくとも 1 段落：40/40、ほぼ全段落：半数以上）。"In contrast, our method …"、"Unlike these methods, we …"、"Different from [X], …"、"These methods assume …; in contrast, we address the setting where …"。差分の代わりに「その系統の弱点」で締める型もある。
- 最も近い研究は名指しし、手順のレベルで違いを書く（"Most related to ours is [X], which …"）。
- 先行研究を「誤り」と断じない。限界は "fail to", "struggle with", "overlook", "cannot guarantee" で穏当に書く。

## 5. 手法

**数字**：語数の中央値 1,512（p25–p75 は 1,205–1,822）、本文の 36%。Preliminaries を独立させる論文は約 7 割（精読）で、その分量は中央値 300 語。平均文長 24 語で、文長のばらつきが最も大きい（SD 13.3）。

- **冒頭で全体像**：35/40 が概要図か節番号つきの道筋から入る。"Given [input], our goal is to [output] that [constraints]. Fig. [k] gives an overview: we first … (Sec. 3.1), then … (Sec. 3.2), and finally … (Sec. 3.3)." 手法の節の冒頭の句で多いのは "In this section, we …"、"Given a …"、"Our goal is to …"、"An overview of …"。
- **Preliminaries / Problem Formulation**：比較の対象と記法を固めてから入る。既存法を自分の枠組みの特殊例として書き直してから離れる（FlowEdit）と、手法が恣意的な発明ではなく必然の一歩に見える。
- **太字の run-in で部品ごとに区切る**：28/40。小見出しを主張の文にする（"[X] is crucial for …"）と、拾い読みでも結論が分かる。
- **設計の理由**（40/40 が何らかの形で書く）：
  - 目的節を設計の直前に置く："To [goal], we [design]."
  - 素朴な案を退ける："A natural choice would be to [option]. In our setting, however, [property differs], so we instead [choice]."（本文のどこかで 8/8：Oral の 1 バッチ）
  - 既存との差："Unlike [prior], which [costly step], [our component] [alternative], which [benefit]."
  - 問題の連鎖で部品を積む："[Step 1] alone is not enough: [remaining problem]. We therefore add [module] to [fix]."
  - 要件を先に宣言する："A suitable [component] should satisfy two requirements: … Existing choices violate …; ours satisfies both (Prop. 1)."
  - 構造的・物理的な事実 1 文で正当化する："Because [fact], [design] makes [behavior] possible."
- **形式と直観を対にする**：定義・式の後に "Intuitively, …"（13% の論文、ほとんどが手法の節）や、極端なケースでの確認（"Note that for [limiting case], Eq. (k) reduces to …"）を 1 文添える。
- 却下した代替案を同じ記法で並べると、実験で「原因は conditioning の違い」などと診断できる（ReCamMaster）。
- 予想される反論（計算量など）に先回りし、実験の節へ前方参照する（"as we verify in Sec. 4.3"）。
- 長い証明・導出は補足資料へ。本文には結論の式と直観を残す。

## 6. 実験

**数字**：実験の語数の中央値 1,119（本文の 27%）＋分析・アブレーションの節（ある場合は中央値 393）。平均文長 19.4 語（短め）、12 語未満の文が 20%（全節で最多）。図は 1 本あたり中央値 6 枚、表は 4 枚。補足資料を参照する論文 55%。

**順序**：設定 → 主比較 → アブレーション → 分析・定性・応用（約 36/40）。

- **設定は太字の run-in で**：**Datasets.**（21 本）**Baselines.**（17）**Implementation details.**（14）**Evaluation metrics.**（9）。評価の目的（なぜこのタスク・この指標か）を先に 1 文書く（Oral の 1 バッチで 7/8）。
- **公平さを明記する**（約 26/32）："For a fair comparison, we keep [training data / backbone / schedule] fixed and replace only [component]." 同じ初期化・反復数・ハードウェア、どの手法も学習に使っていない評価データ、など。
- **主比較の語り方**：
  - 段落を "As shown in Tab. [k], …" で始める（"as shown in Tab." 60%、"Tab. N shows / reports" 51%）。
  - **最強の比較手法との差を数値で本文に書く**（約 28/40）。"[Name] surpasses the strongest baseline, [B], by [Δ] on [metric]."
  - 比較手法の失敗を、その設計前提の言葉で説明する（約 24/32）："This is because [baseline family] [specific weakness]."
  - 差が大きい所・小さい所を、データの性質で説明する（"The larger gain on [B] is expected, since [B] contains more [property]."）。
  - **負けた所・トレードオフを数値つきで書く**（約 26/40）。勝ち負けを分布で示す（"best on n of N; weakest on …, which we examine in Sec. x"）と信頼が上がる。
- **アブレーション**：
  - 見出しは "Effect of [X]." / "Impact of [X]." / "Ablation on [X]." か部品名。問いの形の見出しは少数。
  - 積み上げ型（"Starting from [baseline], we add one component at a time (Tab. k)"）が多い。強い型として、**先行の最良手法から自分の手法へ 1 段ずつ変える**（SalBias）と、どの変更がどれだけ効いたかが SOTA との差の分解として読める。
  - 連鎖型（"直すと別の問題が出る → 次の部品で直す"）は、手法の節の「問題の連鎖」と対応させる。
  - 自明な代替案との直接比較（"それなら量子化すればよいのでは"に先に答える）。
- **なぜ効くかを最終指標の外で見せる**：中間量・機構の可視化（attention、距離行列のヒートマップ、学習曲線、トレードオフの散布図）を、序論や手法の動機の図と対応させる（約 11/16）。
- **定性結果は具体的な行・領域を指す**："In the third row, [baseline] [failure], whereas [Name] [correct behavior]." 競合の失敗を反対向きの 2 種類に整理すると、"両方を満たすのは ours だけ" と言える。
- 効率（時間・メモリ・パラメータ数）を報告する論文が多い（Oral の 1 バッチで 7/8）。
- 統計的検定はほぼ無い（seed や信頼区間の記載も少数）。代わりに「全データセット・全指標で一貫して」で頑健さを語る。ただし差が小さいときは、分散を示す方が誠実。
- "Interestingly," / "Notably," で注目点に旗を立てるのは 1 本あたり数回まで。

## 7. 結論・限界

**数字**：結論の語数の中央値 114（p25–p75 は 91–144）、本文の 2.7%。1 段落（3–6 文）が 40/40。

- 冒頭："In this paper, we [presented / introduced] [Name], [one-line description]."（結論の冒頭の句で最多："in this paper, we" 29 本、"in this work, we" 22 本）。続けて鍵となる考えと主な結果を言い直す。
- **結論で新しい結果や新しい主張を出さない**（0/40）。
- 限界：結論・限界・分析の節で限界に触れるのは 127 本中 54 本（43%）。精読でも 17/40 前後。ICCV では必須ではないが、**書く論文の方が誇張が少なく論証が締まっている**（精読の所見）。書くなら 1–2 個を具体的な原因とともに（"[Name] does not handle [case], since [cause]."）、future work はその延長の 1 文に。
- 最後の文は一般化した教訓（"More broadly, our results suggest …"）か期待（"We hope …" は 16%）。"We believe" は 17%（多くは結論）。
- 分析色の強い論文は、複数段落で含意・提言（"We recommend that future work …"）を書く型がある。

## 8. Fig. 1 とキャプション

- 1 ページ目に Fig. 1（teaser）がある：84%。図は 1 本あたり中央値 6 枚（4–10）、表は 4 枚（2–7）。
- Fig. 1 の役割（精読）：結果の teaser（約 15 本）、問題・失敗例・動機の提示（約 10 本）、概念・pipeline・データの全体像（約 7 本）。強い型は **1 枚で「問題 → 洞察 → 効果」を見せる絵コンテ**（パネルを序論の文が順に参照する）と、失敗例 1 つ（逸話）に統計（母集団）を添えて「選んだ例だけでは」という反論を封じる形。
- Fig. 1 のキャプション：語数の中央値 54（18–106）。最初の文は 11 語前後の見出し（何を示す図か、または主張）。続けて読み方と takeaway。teaser のキャプションが要旨の縮約になっている論文が多い（精読の 1 バッチで 5/8）。
- その他の図のキャプションは中央値 37 語、表は 22 語。**少なくとも 1 枚のキャプションに主張（takeaway）の文を入れる**（1 バッチで 8/8）。
- キャプションの型："[What is shown]. [How to read: panels / colors / rows]. [Takeaway: what the reader should conclude]."

## 9. 論文の種類による変形

| 種類 | 骨格 | 精読で見た例（`corpus.md`） |
| --- | --- | --- |
| **単一の原因・洞察型** | 要旨は「発見 → Accordingly → 手法」。gap を経験的に立証する（反例、介入実験、Q1/Q2）。鍵は 1 つで、手法の要素は少ない。ヘッジは解釈の文に限る | FlowEdit、CorrCLIP、Diffusion Image Prior、Counting Stacked Objects |
| **部品を積む型** | 課題と部品を 1 対 1 に対応させ、手法の冒頭でその表を言う。部品ごとに「なぜ既存では足りないか」の仮説を立て、アブレーションで 1 つずつ回収する。連鎖型のアブレーション | FixTalk、E-SAM、DiT + wavelet、RAGDiffusion |
| **効率型** | 要旨に倍率・% を入れる。コストを会計する（何 % を占めるか、何 MB → 何 GB）。「所与とされてきた部品」を疑い、引いても困らないことを示す。精度とコストを両方追うアブレーション | Removing Cost Volumes、Heavy Labels Out!、EDM |
| **データセット・ベンチマーク型** | 既存データを数えて比べる（"even the largest …"、汎用データ中の割合）。構築の工程ごとに品質を定量化する（手動検査の精度）。Takeaways で分野への教訓を出す。データは camera-ready までに公開できること | Derm1M、MIORe、ChartCap、CT-ScanGaze |
| **分析・理解型** | 序論は「先行研究との違い → 問い → 発見」。判定の規則と交絡の制御を結果より先に書く。"we propose" を使わない。結論は含意・提言を複数段落で | Traces（What does CLIP know about your camera?）、Modeling Saliency Dataset Bias |
| **理論・幾何・最適化型** | 解の前に要件を宣言し、Proposition で満たすことを示す。仮定の意味と満たし方を書く。抽象的な gap を数え上げ（自由度の数など）や図で具体化する。誇張語をほぼ使わない | Certifiably Optimal Rotation Averaging、SO(3) の動力学、Deterministic Pose Confidence、Constrained Gaussian Splatting |

## 10. 紙面の配分

本文 8 ページ（図表を含む、参考文献は別）。下の語数は **散文だけ**（キャプション・表・式を除く）の中央値で、合計は約 4,150 語（p10–p90 は 3,650–4,820）。

| 節 | 語数の中央値（p25–p75） | 本文に占める割合 |
| --- | --- | --- |
| 要旨 | 176（155–196） | 4% |
| 序論 | 637（558–725） | 15% |
| 関連研究 | 428（371–538） | 10% |
| Preliminaries（ある場合） | 300（217–545） | 7% |
| 手法 | 1,512（1,205–1,822） | 36% |
| 実験 | 1,119（924–1,369） | 27% |
| 分析・アブレーション（独立の節がある場合） | 393（280–1,222） | 10% |
| 結論（＋限界） | 114（91–144） | 3% |

節の数は中央値 5（序論・関連研究・手法・実験・結論）で、127 本中 69 本がちょうどこの順。次に多いのは Preliminaries を手法の前に挟む型（15 本）。小節（x.y）は中央値 8 個。
