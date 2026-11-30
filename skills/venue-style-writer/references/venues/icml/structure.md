# ICML の構成の型：物語の設計と節ごとの型

根拠：ICML 2025・2026 の最高評価論文 80 本の本文の集計（「80 本中」「%」）、精読した 40 本の段落単位の分析（「x/40」、バッチごとなら「x/8」）、採択 9,982 本の要旨・タイトルの比較（`corpus.md`）。英語の型の文は `phrasebook.md` にある。

## 目次

0. 物語の設計（書く前に埋める）
1. タイトル
2. 要旨
3. 序論
4. 関連研究
5. 手法・理論
6. 実験
7. 結論・限界・Impact Statement
8. 図とキャプション
9. 論文の種類による変形（理論・手法・分析・ベンチマーク・Position）
10. 紙面の配分

---

## 0. 物語の設計（書く前に埋める）

ICML の最高評価論文は、精読した 40 本のほとんどが「1 つの問い（または 1 つのトレードオフ）への答え」として読めるように組まれていた。文を書く前に次を埋める。

| # | 項目 | 書き方 | 最高評価論文での頻度 |
| --- | --- | --- | --- |
| 1 | 一文要約 | "We show that [finding], [under which conditions], and use it to [method / analysis] that [result]." | — |
| 2 | 中心の問い | 論文が答える問いを 1 文で（"Can [minimal change] achieve [goal] without [known cost]?"）。序論で斜体の独立行にする論文もある | 序論で問いを明示 約 12/40 |
| 3 | gap と前提 | 先行研究が **暗黙に置いている前提** を名指しし、それが崩れる場面を言う。自分の予備実験・失敗例・概算（"roughly 99% of [resource] is idle"）があれば添える | 前提の指摘 約 30/40、自前の観察 約 10/40 |
| 4 | 2 項の構造 | 「2 つの系統」「2 つの理由」「2 つの課題」「訓練側と推論側」などの二分を立て、手法がそれぞれをどう解くかを対応させる | 1 バッチで 5/8 |
| 5 | 理論の役割 | 定理があるなら、それが **主張そのもの / 設計の導出 / なぜ効くかの説明** のどれかを決める | 定理あり 40%（80 本中） |
| 6 | 主張の範囲 | 「どの条件で・どの設定で」成り立つかを決める（"under mild assumptions"、"in the regime where …"、"among [class of methods]"） | 要旨で範囲を付ける 1 バッチで 4–6/8 |
| 7 | 主張と証拠の地図 | 主張ごとに定理か実験（問い）を対応させる。実験は簡単な設定 → 現実的な設定の順 | 簡単 → 現実の順 1 バッチで 6/8 |
| 8 | 名前を付ける概念 | 自分の概念・現象・指標に名前を付け、全編で同じ語を使う | 1 バッチで 8/8 |

**骨格を見出しまで通す**：タイトルの対句を要旨の "On the [A] side, … On the [B] side, …"、序論の太字の段落、節の見出しまで通す（Train for the Worst / Plan for the Best）。原則に番号やラベル（①②③、P1–P5）を振り、手法の部品とアブレーションの問いに同じ番号を付ける、という型もある。

## 1. タイトル

| 型 | 最高評価（Position 論文を除く 872 本） | 例の構造 |
| --- | --- | --- |
| 名前: 説明 | 49%（それ以外 54%、z = −2.7） | [Name]: [What it does] for [Task] |
| 名前なしの記述・主張 | 約半数 | 主張の文（"[Method] Provably Converges to …"）、記述の名詞句、対句（"Train for the Worst, Plan for the Best"） |
| 問い | Oral 6.3%、Spotlight 3.5%（それ以外 2.6%、z = +3.1） | "Do We Really Need [X] for [Task]?"、"When and How Does [X] Enable [Y]?" |
| Position: 主張の文 | Position 論文のすべて | "Position: [Community] Must / Should [Action]" |

- 長さの中央値 9 語。*for* を含むタイトルは最高評価で少なめ（35% vs 41%）。
- **理論・分析の論文はタイトルに名前を入れない**ことが多い（精読の 1 バッチで理論・分析 4/4）。名前つきは手法の論文が中心。
- 2–3 案を出す：(a)「名前: 説明」、(b) 主張・問い・対句の型、Position なら (c)「Position: …」。

## 2. 要旨

**数字**：語数の中央値 162（p10–p90 は 125–199）、7 文（5–9）、平均文長 23 語。

| 文 | 働き | 注意 |
| --- | --- | --- |
| S1 | 文脈 | 約 35/40 が文脈の文から入る。分野の決まり文句（"In recent years …"）は使わない |
| S2 | gap | 対比語（However / Despite / yet）で始めることが多い（1 バッチで 6/8）。**理論論文は gap を「理解の欠如」として 1 文で言う**（"…, yet it remains unclear how to …"）。最高評価の要旨は *However* がやや少ない（29% vs 33%） |
| S3 | 転回 | "In this work, we …"、"We introduce / present …"、"Here, we …"、課題文を受ける "In response, …" "To address this, …"。最高評価は *we propose* が少ない（40% vs 48%）。*we show* が多い（17.5% vs 12.8%） |
| S4–S5 | 仕組み・結果 | 段階の連鎖（"We first …. Building on this, we …. Finally, we introduce …"）も多い。**性能の % を書く要旨は少数**（精読 40 本で約 10 本。多くは規模——分、実験の数、ベンチマーク数——だけを書く）。書くなら "up to [x]×" "by [Δ] on average" と範囲つきで |
| S6 | 範囲と意義 | 主張に条件を付ける（"particularly when …"、"under mild assumptions"、"in some regimes surpasses"）。最後を一般化した意義で締める（"These findings highlight …"、"Overall, [X] clarifies …"） |

- **コードの URL を要旨に書く論文は、最高評価で少ない**（14% vs 22%、z = −5.5、Position 論文を除く）。投稿版では書かない（匿名性）。
- 最高評価の要旨に多いもの：*we show*、*surprisingly*（2.8% vs 1.3%）、問いの文（4.5% vs 2.5%）、*we prove / theorem*（10.9% vs 8.1%）、*we find / observe that*（8.2% vs 6.2%）。
- 要旨で自分の手法を "state-of-the-art" と言う論文は、精読した 1 バッチで 0/8。

## 3. 序論

**数字**：語数の中央値 678（p25–p75 は 547–820）、本文の 13%。平均文長 24.9 語（長め）。

**段落の型**（精読 40 本の多数派）：

| 段落 | 働き | 型（詳細は `phrasebook.md` 2） |
| --- | --- | --- |
| P1 | 分野の文脈 | 現在完了の文脈文（"[X] has emerged as …" "[X] has achieved remarkable success in …"。1 バッチで 6/8）か、課題の定義。"In recent years," で始めるのはほぼ無い |
| P2 | 既存の系統と前提 | 「2 つの系統」（"Two lines of work …. One keeps [X] and changes [Y]; the other replaces [X] with [Z]."）か、系統を順に挙げて共通の前提を抜き出す（"These approaches differ in […] but rest on a shared premise: …"） |
| P3 | gap | 前提が崩れる場面と、その帰結。自前の観察・予備実験・概算があればここ。**中心の問いを斜体の独立行に置く**型もある（"This leads to the central question of this paper: *…?*"） |
| P4 | 答え | "In this work, we …" で答え（手法・理論・分析）を言い、2 項の構造に沿って "On the [A] side, … On the [B] side, …" と対応させる。悪い知らせから反転する型（"While the above might appear to be bad news, …"）も効く |
| 貢献 | 列挙 | 箇条書き（80 本中 44%）、**太字ラベルの段落**（"**[Noun phrase].** We derive … (Section 3)."）、文中の (i)(ii)(iii)。精読 40 本で約 32 本が何らかの形で列挙する。項目は 2–4 個（3 個が最多） |

**貢献の書き方**：

- 書き出しは "We propose"（9 本）、"We introduce"（7）、"We show"（5）、"Extensive experiments"（4）、"We provide / We present"（3）。動詞に *prove* *derive* *identify* *formalize* を使うと、ICML らしい「示した」型になる。
- 太字のラベルを付ける形（"**Algorithmic:** …" "**Theoretical:** …" "**Empirical:** …"）も ICML に多い。
- 各項目に節番号か定理番号を添える（"(Section 4)" "(Theorem 3.2)"）。
- 「問題を identify / formalize したこと」を貢献に数えてよい。

**序論で控えること**：論文構成の段落は 80 本中 7 本（9%）と少ない（ICCV よりは多い）。入れるなら 1–2 文。序論に定理を置かない（平易な言い換えや主要な式の予告だけにする。核心の閉形式を序論で番号つきで出して項ごとに読む型は 1 本あった）。

## 4. 関連研究

**数字**：語数の中央値 471（関連研究がある 58 本）、本文の 10%。平均文長 25.0 語（ICCV の 19.6 語より長い。著者・年の引用が文を長くする）。

**位置**（80 本中）：序論の直後の独立した節 58%、検出できる独立の節なし（序論・Background・論証に統合）28%、実験の後など後ろ 9%、序論の小節（1.1）6%。精読では「拡張した関連研究は付録 A」と書く論文が複数あった（2026 年の手法・理論論文に多い）。

- **太字の run-in で 2–4 個に切る**。切り方は「自分の設定の軸」で分類すると、最後のカテゴリ＝本研究の手薄さが自然に見える（例：データへのアクセスの度合い full / partial / none で並べる）。
- **各段落を本研究との差、または未解決の問いで締める**（関連研究のある論文のほぼすべて）。"In contrast, we …"、"Unlike these methods, [Name] …"、"None of them addresses …, which is the focus of this work."、"This leaves open …"。
- 最も近い研究は名指しして、どの点で違うかを列挙する（"[Closest work] and ours both …, but differ in [n] respects: …"）。
- 直交する研究は "These techniques are orthogonal to ours and could be combined with [Name]." と処理する。
- 引用の形は `style.md` 6。

## 5. 手法・理論

**数字**：手法・理論の節の語数の中央値 2,016（p25–p75 は 1,278–3,228）、本文の 39%。Preliminaries / Background / Problem Formulation を持つ論文は多い（見出しの頻度：Background 9、Preliminaries 7、Problem Formulation / Definition / Setup 8）。平均文長 23 語。

- **冒頭で地図を示す**："In this section, we …"（最多の書き出し）、節・式・定理の番号つき。手法なら "Given [input], our goal is to …"、"The basic idea is …"。
- **要件から設計を導く**：要件を箇条書きにし、「1 つ目は [設計 1] に、2 つ目は [設計 2] に導く」と 1 対 1 で引き出す。
- **素朴な案を先に試して、失敗を見せてから直す**："To expose this gap, we first train a naive variant …"（同じ表・図で失敗と回復を見せる）。
- **既存の仕組みの問題を手法の前の節にする**型もある（"Issues with [X]"）。
- 部品を積むときは「前の小節が残したボトルネック」で次の小節を始める。

**理論の出し方**（定理を持つ論文で共通）：

1. **直観を先に**："For intuition, consider [concrete instance]."、"Informally, …"、または独立した "Intuition" の小節 → "We formalize this in the next theorem."（"Theorem (informal)" の囲みは精読 40 本で 0）。
2. **定理・命題に内容を表す名前を付ける**（"Theorem 3.1 (Convergence of …)"）。他者の結果は見出しの括弧で出典を書く。番号は節ごとの通し番号（Definition 4.1, Theorem 4.6）。
3. **仮定を明示し、擁護する**（定理を持つ論文のすべて）：実務での成立、引用、最小の反例による必要性、実験での検証、"may appear restrictive. However, …"。強すぎる場合は「Section k で緩める」と書く。
4. **直後に平易な読み**（すべて）："In words, Theorem [k] says that …"、"Theorem [k] guarantees [P] but not [stronger P]"、"Note that …"。**定理が言わないこと** をその場で書く。
5. **証明は付録**（本文に完全な証明を置く論文はほぼ無い）。場所を示す："(proof in Appendix A.2)"、"All proofs are deferred to Appendix [X]." 本文には 1–3 行のスケッチか、証明戦略の違いだけ。
6. **既知の手法を特殊例として回収する**（1 バッチで 5/8）："Setting [η] to 0 recovers [A], and to 1 recovers [B]."、"covers … as special cases"、"reduces to"。統一の主張が検証できる 1 行になる。
7. **Remark** に、拡張・実装上の注意・理想化と現実のずれ（近似比として定量化するなど）・限界を置く。
8. 理論の役割を自分で限定する誠実さも評価されている（"we view this result as a motivation rather than a guarantee"）。

## 6. 実験

**数字**：語数の中央値 1,319（p25–p75 は 997–1,549）、本文の 27%。平均文長 21.4 語。seed・std・CI を本文かキャプションで書く論文 42%（80 本中）、有意差検定はほぼ無い。

- **冒頭で問いか地図を示す**："We design the experiments to answer [N] questions."（RQ を明示的に列挙するのは精読で約 7/40、ベンチマーク論文に多い）。問いはアブレーションの中（Q1–Q4）や各実験の冒頭（"To test the hypothesis that …"）に置くことも多い。
- **太字の run-in**：**Experimental setup.** / **Results.**（1 バッチで 7/8）、**Baselines.**（11 本）、**Datasets.**、**Evaluation.**、**Implementation details.**。
- **簡単・制御された設定 → 現実的・大規模** の順。理論論文の実験は「検証」で、合成データ + 少数の実データ。正解の分かる設定で既知の構造を回収するのを sanity check として最初に置く。
- **公平さを明記する**（約 23/40）：同じ backbone・計算量・base LLM・プロンプト、先行の設定を変えずに再現、任意のモジュールを全手法で無効化。
- **結果の語り**：主な数値を本文にも書く（表に任せきりにしない）。"(a vs. b)"、"from a to b"、"x× speedup"。原因を付ける（"We attribute this to …"）。結果を前の節の理論に結び直す（"consistent with the analysis in Section k"）。
- **交絡を問いの見出しにして潰す**："**Is this merely due to [confound]?**" → 統計的な統制。帰無の予測を先に書いて測る（"If [effect] were an artifact of [X], [measurement] would stay flat. Instead, …"）。
- **不利な結果・適用範囲の外を本文で書く**（約 25/40）。勝ち方を分布や順位で言う（"the only method in the top-2 on all metrics"、"best in 7 of 9"）。
- **ばらつき**：seed 数と ±std（または 95% CI）を書く。キャプションにだけ書く論文が多いが、本文で 1 回触れると誠実さが伝わる。差が小さいときは必ず書く。
- 主張を見出しの文にする（"**[Baseline family] performs inconsistently.**"）、Finding の囲み（"**Finding 2:** …"）も効く。

## 7. 結論・限界・Impact Statement

**数字**：結論の語数の中央値 135（p25–p75 は 102–187）、本文の 3%。結びの節は Conclusion 73%、Discussion 18%（2026 年の論文に多い）。独立した Limitations の節は 80 本中 14%。

- 結論は 1–2 段落。冒頭は "In this paper / work, we …" "We introduced …"。新しい結果を出さない（0/40）。
- 理論論文は結論で「理論から実務の選択指針」を出すと強い（"use [A] when …, and use [B] when …"）。
- 展望は 1 文（"We hope …" 16 本、"We believe …" 17 本）。
- **限界**：独立の節は少数だが、Discussion・結論・実験の中で具体的に書く論文は多い。書くなら 2–3 項目を原因つきで（"First, … Second, …"）。限界を「計算上の限界」と「概念上の限界」に分け、後者が手法の欠陥ではなくデータや設定の性質だと示す型もある。査読者は限界への正直さを評価するよう指示されている。

**Impact Statement**（Position 論文以外は必須）：

- 80 本中 95% が持ち、中央値 38 語。**44% は ICML の既定の 2 文をそのまま使う**。
- 基礎研究・理論なら既定の 2 文か、1–2 文の変形で足りる（最高評価でも差はついていない）。
- **データを集めた・人に関わる・悪用されうる応用**の論文は具体的に書く：「利点と恩恵を受ける人 → 誤用の可能性と、既存のツールで既にできることとの比較 → 緩和策（データのライセンス、重みを公開しない など）」の 3–5 文。
- 番号なしの `\section*{Impact Statement}` を Acknowledgements と同じ位置（References の前）に置く。

## 8. 図とキャプション

- キャプションの数は中央値 7（2–11）で ICCV（11）より少ない。図より文と式で語る。
- 1 ページ目に Fig. 1 があるのは 31%。Fig. 1 の役割は、旧 vs 新・問題 vs 解決の teaser、手法の全体図、問題の図解。理論論文は序論に図を置かないことも多い。
- キャプションの語数の中央値 33。主張（takeaway）の文を入れる。
- 表に入りきらない ±std はキャプションに「N seeds の平均、誤差は ±1 std」と書く。

## 9. 論文の種類による変形

| 種類 | 骨格 | 精読で見た例（`corpus.md`） |
| --- | --- | --- |
| **理論** | gap は「理解の欠如」。直観 → 定理（名前つき）→ 平易な読み → 仮定の擁護 → 範囲の明言（十分条件のみ・下界のみ）→ 実験は検証。既知の結果を特殊例として回収する。タイトルに名前を入れない | LoRA Training Provably Converges …、Score Matching with Missing Data、Exact Functional ANOVA …、Foundations of Equivariant Deep Learning |
| **手法** | 前提の指摘 → 素朴な案の失敗 → 要件から設計 → 公平な比較 → 不利な結果も。改善を「次点との差」と「全指標で上位」の両方で言う | Network Sparsity Unlocks …、AdaSplash、DistiLLM-2、Reverse Flow Matching |
| **分析・理解** | 中心の問い → 仮説 → 介入 → 帰無の予測 → 棄却 → 次の仮説。Finding の囲み、問いの見出し、主張型のキャプション。貢献は findings として列挙 | When and How Does CLIP Enable …、Great Models Think Alike …、The Obfuscation Atlas |
| **ベンチマーク・データ** | RQ を序論から結論まで通す（"To investigate RQk"、節末の "Summary and Findings:"）。データの規模・設計の理由・既存ベンチマークの欠落。Impact Statement を具体的に | On Path to Multimodal Generalist、scSSL-Bench、Data-Juicer Sandbox |
| **Position** | タイトル = 主張の文。序論の終わりで "we advocate for the following position:" と繰り返す。歴史の教訓（両論併記 + 譲歩）→ 仕組みの論証 → 既存の取り組みの隙間 → 提言（誰が何をするか）→ **Alternative Views**（反対意見を見出しの文にし、強い形で述べてから退ける）→ Limitations。極端な読みを自分で否定する（"We do not argue for …; rather, we contend that …"）。原則にラベル（P1–P5）を振り、事例の各手順に付ける。Impact Statement は不要 | Position: Principles of Animal Cognition …、Position: The Alignment Community is …、Position: Responsible AI for AI companions … |

## 10. 紙面の配分

本文 8 ページ（参考文献・Impact Statement・付録は別）。下の語数は **散文だけ** の中央値で、合計は約 5,060 語（p10–p90 は 4,260–5,970）。式が多い論文は少なめになる。

| 節 | 語数の中央値（p25–p75） | 本文に占める割合 |
| --- | --- | --- |
| 要旨 | 163（141–183） | 3% |
| 序論 | 678（547–820） | 13% |
| 関連研究（ある場合） | 471（354–701） | 10% |
| Preliminaries / Background（ある場合） | 464（275–681） | 10% |
| 手法・理論 | 2,016（1,278–3,228） | 39% |
| 実験 | 1,319（997–1,549） | 27% |
| 分析・アブレーション（独立の節がある場合） | 375（220–937） | 8% |
| 結論 | 135（102–187） | 3% |
| Impact Statement | 38（33–91） | 1% |

節の数は中央値 6、小節 7。最も多い並びは「序論 → 関連研究 → 手法 → 実験 → 結論」（80 本中 18 本）で、次が「序論 → 手法 → 結論」（8 本、理論論文に多い）。
