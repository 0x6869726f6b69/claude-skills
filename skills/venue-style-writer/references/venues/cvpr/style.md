# CVPR の文体：語の選び方・論証の運び・リズム

数字の出典は `corpus.md` にある。

- 本文の数字：CVPR 2025・2026 の最高評価論文 60 本（「60 本中」「%」）。
- 精読の数字：40 本を 8 本ずつ 5 つのバッチで読んだ（「x/8」はバッチの中の本数、「x/40」は 40 本の合計）。
- 要旨の比較：2025 年の最高評価（Oral + Highlight）483 本 vs それ以外 2,388 本。z が負なら、最高評価で少ない。
- **すべて相関**。分野の偏り（3D・姿勢・カメラの論文が Oral に多い）も含む。

ICCV の `style.md` と重なる所が多い。違いが大きいのは 2.1（素朴な案を退ける）、2.3（Oral の「見方を変える 1 文」）、2.6（発見を見出しにする）、3（*significantly*）、6.1（引用の主語）。

## 目次

1. 語の選び方
2. 論証の運び
3. 主張の強さ（範囲・ヘッジ・強調）
4. リズム（文と段落の長さ）
5. 人称・態・時制
6. 引用と相互参照
7. 再現性と効率の書き方

---

## 1. 語の選び方

### 1.1 最高評価の要旨で少ない語・形

| 語・形 | 要旨での使用（最高評価 / それ以外） | z | 代わりに |
| --- | --- | --- | --- |
| we propose | 49% / 56% | −2.9 | *we present / we show / we introduce*、または洞察・観察を主語にする |
| enhance | 30% / 37% | −2.9 | 何がどう変わるか（"recovers [X] that [baseline] misses"） |
| コードの URL・"code is available" | 7.5% / 11% | −2.4 | 投稿版は書かない（2026 年はリンク禁止）。書くなら "Code will be released." |
| achieves | 42% / 47% | −2.3 | 何を何で示したか（"[Name] reduces [error] on [benchmark]"） |
| However,（文頭） | 38% / 44% | −2.3 | 1 文目で文脈と限界を *yet* でつなぐ、譲歩（"Despite …"）で書く |
| extensive experiments | 26% / 31% | −2.1 | 評価の範囲を具体的に（"on [N] benchmarks spanning [domains]"） |
| in-depth / thorough | 0.6% / 2.0% | −2.1 | 何を分析したかを言う |
| mechanism | 8.9% / 12% | −1.8（傾向） | 何をするものかを動詞で |
| state-of-the-art | 40% / 44% | −1.7（傾向） | 比較の相手と条件を言う |

log-odds で最高評価の要旨に少なかった語：*primarily, thus, semantic, training, effectiveness, impressive, networks, approaches, generalizable, extensive, retrieval, significant, efficient, often, proposed, computational, improving, enhancement, ensuring, explore*。
- → 「提案した手法の有効性と効率を、広範な実験で示す」という言い回しが、最高評価の要旨では少ない。

### 1.2 最高評価の要旨に多い語・形

| 語・形 | 要旨での使用（最高評価 / それ以外） | z |
| --- | --- | --- |
| we present | 18.6% / 14.0% | +2.6 |
| we show (that) | 6.0% / 3.6% | +2.4 |
| We から始まる要旨 | 19% / 13% | — |
| key insight | 10.6% / 8.9% | 差は小さい |

- log-odds で多かった語：*camera, pose, estimation, optical, stereo, measurements, egocentric, coordinate, SLAM, reconstruction, resolution, RGB, geometry, depth, multi-view, scenes, human, plausible, infer, estimates, raw, idea, describe*。
  - → 最高評価の CVPR 論文は、**何を測り、推定し、再構成するかを、カメラ・姿勢・幾何の具体的な語で言う**。3D・姿勢推定の論文が Oral に多いという分野の偏りも含む。
  - *intricate* も最高評価に多かった（4.8% vs 2.3%）が、分野の偏りとみなし、使うことは勧めない。
- **タイトル**：
  - *for* が少ない（44% vs 49%、z = −3.3）。「[Name]: [手段] for [タスク]」に頼らず、何をするかを動詞か名詞で言う型も考える。
  - *3D* が多い（18% vs 15%、z = +2.5）。*LLM / MLLM / VLM* はやや少ない（7.7% vs 9.2%、傾向）。
  - 「名前: 説明」は差が無い（64% vs 63%）。

### 1.3 本文で控えめにする語

最高評価論文の 1,000 語あたりの p90 を超えたら、多いと考える。

| 語 | p90 | 使う論文 | 補足 |
| --- | --- | --- | --- |
| *module* | 3.4 | 55% | 部品の名前で呼ぶ。"X module, Y module を導入" と並べる序論は、精読では Highlight に多かった |
| *approach* | 3.3 | 97% | |
| *achieves* | 3.1 | 98% | |
| *utilize / employ* | 2.8 | 92% | *use* で足りる |
| *enhance* | 2.7 | 75% | |
| *strategy* | 2.6 | 77% | |
| *framework* | 2.2 | 73% | 何をするものかが名詞で言えるなら、そちらを使う |
| *we propose* | 1.8 | 83% | |
| *novel* | 1.6 | 80% | 精読では "novel" と "the first" の多用は Highlight と一部の Oral に偏り、真似しない弱点として挙がった |
| *state-of-the-art* | 1.5 | 75% | |
| *Specifically,* | 1.4 | 83% | |
| *mechanism* | 1.4 | 52% | |
| *significantly* | 1.2 | 87% | 検定が無いなら使わない（3 節） |
| *paradigm* | 0.7 | 38% | 自分の研究に "new paradigm" は使わない |

- 誇張語（*groundbreaking, revolutionary, unprecedented, delve, paving the way*）は、精読ではほぼ 0。*remarkable / seamless / superiority* は 15–23% の論文に出るが、精読では「数値で言えることを形容詞で言っている」弱点とされた。
- 自己評価の形容（*intelligently, sophisticated, overwhelming, optimal solution, meticulously*）、口語（*Obviously, Totally, We guess*）、短縮形（*can't*）は、Oral・Highlight にもあったが真似しない。
- "To the best of our knowledge" は 15% の論文が使うが、精読では 1/40。新規性は "the first [benchmark] for [task]" と対象を限って 1 回だけ言うか、再定式化で言う。

### 1.4 主張の動詞

- *we introduce* が 92% の論文、*we propose* が 83%、*we present* が 67%、*we derive* が 55% に出る。*we show (that)* は 32%、*we prove / theorem* は 17%。
- 観察は *we observe / find*（*we observe* は 55% の論文）、解釈は *suggest / indicate*、原因の推定は *we attribute [X] to [Y]*、仮説は *we hypothesize that …*。仮説を立てたら、検証する実験の節を指す（"We hypothesize that …, which we verify in Sec. [x]"）。
- データ・ベンチマークには *contribute / build / collect / curate*、手法には *propose / introduce*、と動詞を分ける論文がある（精読のデータ・ベンチマーク論文）。

## 2. 論証の運び

### 2.1 素朴な案を一度出し、理由を言って退ける

精読で最も共通した論証の型（あるバッチで 7/8、ほかのバッチでも多数）。序論か手法の節で、誰でも思いつく案を名指しし、この設定で駄目な理由を言ってから、提案に進む。

- "A straightforward remedy is to [naive approach]. However, [reason], so [consequence]."
- "Ideally, one would [simple design]. In practice, this causes [problem]. We therefore [alternative]."
- "Simply [combining A with B] has two drawbacks: (i) [problem 1], because [cause]; and (ii) [problem 2], because [cause]."
- 反実仮想で設計を守る："If [component] were [alternative], the process would require either [cost A] or [cost B], both of which [undesirable effect]."
- 自明な対策では直らないことを、要旨か序論で先に言う："… and this cannot be remedied by [obvious fix]."

### 2.2 課題に名前か番号を付け、部品とアブレーションに 1 対 1 で対応させる

- 序論で課題を 2–3 個に分ける（バッチごとに 4–6/8）："Two challenges follow: (i) [named challenge 1] … ; (ii) [named challenge 2] …"、"Problem 1 / Problem 2"。
- 序論の地図を先に渡す：P1 の最後で "two key challenges: A and B" と予告し、P2 で A、P3 で B を扱ってから提案に進む。
- 手法の冒頭で同じ名前を呼び戻す（"To address these two challenges, [Name] has two components: …"）。解を "For the former, … For the latter, …" と課題に対応させる。
- 「1 つ目の部品で残る 2 つ目の問題 → 2 つ目の部品」の 2 段の gap は、部品が両方要る理由を自然に言える。
- アブレーションで、部品（または素朴な拡張の欠陥 (i)(ii)(iii)）を 1 つずつ戻し、表の行と主張を対応させる。"This confirms our claim in Sec. [x]." で閉じる。
- 用語は固定する。課題・要件・失敗の型の名前を、要旨・Fig. 1・序論・定性比較・結論で同じ語のまま繰り返す。
- **見出しの数値も固定する**。要旨・貢献・図のキャプション・結論で、同じ 2–3 個の数値を同じ値・同じ単位で使う。要旨と本文、キャプションと本文で数値が食い違う論文（points と % の混在、0.3% と 30% の取り違え）が、Oral・Highlight にもあった。
- **略語を増やしすぎない**。部品ごとに 4–6 個の略語を作ると、2 段組の狭い段では読み手が覚えきれない（精読で弱点に挙がった）。

### 2.3 Oral は「見方を変える 1 文」と、そのために設計した証拠を持つ

精読の 4 つのバッチが、Oral について同じことを書いた。Oral は主張を 1 つに絞り、問題の見方を変える 1 文と、それを直接確かめる専用の証拠を持つ。Highlight は部品の説明が中心で、数値を表に任せる傾向がある。文章の完成度（誤字・語の揺れ）には区分による差は見えなかった（どちらも各バッチ 3–4 本なので傾向として読む）。

- 見方を変える型：
  - "We reformulate [task] as [new process]."
  - "Rather than [conventional one-step operation], [Name] [does X] through [Y]."
  - "We view [model] as [alternative abstraction]."
  - "[Prior method] is a special case of [Name] when [parameter] = [value]."
- 証拠の型：
  - **gap を手法の前に測る**：予備実験、分散の分析、計算時間のプロファイル、データの偏りの統計（"[x]% of [items] [exhibit bias]"）。
  - **自分で量を定義し、それで既存の対策を退ける**："We call this quantity [term]. Existing remedies such as [A] or [B] change [surface quantity] but leave [term] unchanged."
  - **上限（oracle）との比較**、**oracle の情報を段階的に外す評価**。
  - **専用の検証**：主張が「外部の基準装置と同等の精度」なら、その装置との差を測る節を置く。
  - **境界の場合で既知の手法を回収する**："Setting [hyperparameter] to [extreme 1] recovers [known method 1], while [extreme 2] recovers [known method 2]." 手法の位置づけと、ハイパーパラメータの意味が同時に伝わる。
- Oral の一部は、「何を測るか」自体を変える（新しい評価、新しいタスクと指標、既存の指標を使わない理由）。その選択に理由を付ける。

### 2.4 gap は「足りない」ではなく、原因と量で立てる

- 先行研究の前提・要件の指摘（バッチごとに 4–5/8）と、自分の観察・計測（3–4/8）を重ねる。資源・データの不足（3/8）は、データ・ベンチマーク論文の主な立て方。
- 序論に数値を入れて gap を量る論文が、あるバッチで 4/8（処理時間、千倍の差、データの偏り 70%、失敗の割合）。
- 失敗例か観察の図を序論で使う：あるバッチで 5/8。図 1 枚を序論で 2 回使う型もある（1 回目は gap の証拠、2 回目は結果の予告）。
- 理由のある問いに転じる："These observations raise a natural question: can [we] [achieve goal] without [costly component]?" 研究の問いを独立の 1 文で置く論文は、2026 年に 2 本あった。

### 2.5 反論に先回りする

- **調整の差ではないことを示す**：ベースラインにも同じハイパーパラメータの探索をかけ、それでも勝つことを示す。改善の大きさを、モデルを大きくしたときの改善量など意味のある量に換算する。
- **評価を縮めたら、全体と一致することを示す**："To verify the fidelity of this reduced protocol, we compare it with [full protocol] in Fig. [n]."
- **別の説明を消す実験**："One could suspect that [alternative explanation]. We test this by [targeted experiment]; [result] shows that the gain comes from [our mechanism]."
- **査読者の疑問を見出しにする**：Discussion の太字の見出しを "Does [gain] come only from [external resource]?" とし、証拠を重要な順に 3 つ並べる。
- **結果の前に予想を書く**：改善が期待できないタスクで「同等にとどまると予想する。悪影響があれば差が出る」と先に書く。同等という結果が、合格と読める。
- **指標とベースラインの選択に理由を付ける**（あるバッチで 5/8）："We report [metric A] rather than [metric B], because [B] rewards [property], which is not the goal of [our task]." 比較しない手法は、しない理由を書く。

### 2.6 発見を文の形の見出しにする（ベンチマーク・分析の論文）

- 実験の段落の見出しを主張の文にする："[Model family] excel at [A] but lack [B]."、"[Name] reduces [error]."。本文は「根拠 → 解釈 → 含意」の順に書く。2 段組で拾い読みする読者に効く。
- "Takeaways" や "Key observations are as follows. First, … Second, …" で発見をまとめる。
- 仮説と裏づけを分ける："We hypothesize that this stems from [cause]. This is supported by [independent observation]."
- ベンチマーク自体の妥当性を測定で示す（人の判定との相関、偏りの検査、データの重複の検査）。

### 2.7 負けを理由つきで認め、別の軸の勝ちで受ける

- 自分が勝たない数値や、効かない部品に触れる論文は、バッチごとに 6–7/8。
  - "[Baseline] is slightly better in [metric] ([a] vs. [b]); we attribute this to [reason], since [metric] mainly reflects [property]."
  - "We observe a slight drop in [metric] compared with [method], but at a [k]× speedup."
- **認めてから反論する**：競合が有利な条件を先に認め、その理由（メモリを大量に使う、など）を言ってから、自分の利点を 2–3 個挙げる。
- 推測で終えない。"likely due to …" で止めず、介入して確かめるか、確かめていないなら "a plausible cause is …" と書く。

## 3. 主張の強さ（範囲・ヘッジ・強調）

- ヘッジ語は 1,000 語あたり 1.1（p10–p90 は 0.4–2.8）で、ICCV（0.9）・ECCV（1.0）と同じく少ない。強調語は 5.2（3.5–8.0）。
  - 数値で強く言う所（主表、速度）と、控えめに言う所（原因の推定、一般化）を分ける。
  - ヘッジは、仮定・例外・推測の箇所に限る。貢献の箇条書きは断定で書く。
- **条件つきの保証**：理論・最適化の論文は "under mild conditions"、"as long as [assumption] holds" と前提を明示し、強い主張が過大に見えないようにする。証明は補足資料の節番号で送る。
- **検定の無い *significantly***：87% の論文が使うが、検定は 2%、ばらつきは 17% の論文にしかない。精読でも、統計なしで 10 回以上使う論文が真似しない弱点に挙がった。検定をしたときだけ使い、それ以外は数値か *substantially / clearly* で書く。
- *the first* は、対象を限った形で 1 回まで。根拠の薄い "the first" の繰り返しは、精読で弱点に挙がった。
- 全称（"all existing methods fail"）を避け、何本中何本、どの条件で、と書く。

## 4. リズム（文と段落の長さ）

| 節 | 平均文長の中央値（語） | 12 語未満の文 | 35 語を超える文 |
| --- | --- | --- | --- |
| 要旨 | 21.8 | 13% | 6% |
| 序論 | 22.7 | 11% | 9% |
| 関連研究 | 20.8 | 16% | 6% |
| 手法 | 23.1 | 15% | 12% |
| 実験 | 19.7 | 21% | 6% |
| 結論 | 20.5 | 9% | 5% |

- ICCV（序論 23 語、関連研究・実験 19–20 語）とほぼ同じ。ICLR・ICML（21–25 語）より短い。実験の段落は「設定の短い文 → 数値の文 → 解釈の 1 文」で刻む。
- 手法は長い文と短い文の振れ幅が大きい（標準偏差 13.5 語）。式の導入・定義は長く、設計の理由は短く書く。手法の節で、式の後に "In simple terms, …" / "Intuitively, …" と平たく言い直す 1 文を置く型がある。
- **段落は 300 語を超えたら分ける**。400–800 語の序論の段落は Oral・Highlight にもあったが、2 段組の狭い段では読みにくいので真似しない。
- 序論は 5 段落前後（p10–p90 は 2–9）。
- コロンは定義と列挙の導入に、括弧は図・補足資料への参照に使う。ダッシュでの挿入は少ない。

## 5. 人称・態・時制

- *we* は 1,000 語あたり 14.3 回（p10–p90 は 9.3–20.4）、*our* は 5.7 回、受動態の目安は 8.5 回。手法・実験は *we* で能動に書く。実装の詳細は受動態でもよい（"The model is trained for …"）。
  - 2026 年の論文は *we* が少なめ（12.3 回 vs 2025 年 16.0 回）。Oral と Highlight の差はほぼ無い。
- **時制**：主張・手法の記述・結果の読みは現在形で書く（"[Name] outperforms …"、"Tab. 2 shows …"）。結論の冒頭の要約は過去形（"We presented …"）が多い。1 本の中でそろえる。
- *In this paper* は 55% の論文、*In this work* は 47% が使う。1 回だけにする。

## 6. 引用と相互参照

### 6.1 引用の形式

- **60 本すべてが番号の引用**（`\cite{}`、`ieeenat_fullname`）。1 本あたりの中央値は 58 か所。
- **主語にするときは「手法名 + [n]」**（精読で 36/40）："[Method] [n] + 現在形の動詞"（"[Method]~\cite{x} predicts …"）。データセット名 + [n] も同じ。
  - 「著者名 et al. [n]」は 33% の論文が使う（精読で 16/40）。名前の無い手法、古典、データセットを作った研究に使う（`\etal` マクロ）。
  - **裸の番号を主語にしない**（"[12] show that"）。自動の集計では文頭が [n] になる論文が 37% あったが（ICCV は 56%）、精読で主語にしていたのは 3–4/40 で、読みにくいと評された。
- **前置詞の目的語**なら番号だけでよい（"Following [n], we …"、"unlike [53, 65]"）。
- **束ね方**：
  - カテゴリ名の直後に置く（"[Category] methods [3, 7, 12]"）。番号は昇順にし、連番は範囲で書く（[3–6]）。
  - 序論の 1 段落目では、応用や流行ごとに束を分けて付ける。
  - 1 つの束は 2–8 本がふつう。10 本を超える束は、狭い段で読みにくいので分けるか代表例にする。
  - 同じ束に名前を付けて何度も呼ぶ（"prior arts [21, 26, …]"）と、対立する系統を固定できる。

### 6.2 相互参照

| 形 | 使う論文（60 本中） |
| --- | --- |
| Fig. / Figure | 68% / 43% |
| Tab. / Table | 42% / 65% |
| Sec. / Section | 38% / 27% |
| Eq. / Equation | 40% / 2% |

- 図は **Fig.** が多数。表は **Table** の方が多い。Author Kit の `\cref` は Fig. / Tab. / Sec. を出し、文頭の `\Cref` は Figure / Table / Section を出すので、両方が混ざる。
- 精読では、略形と全形が半々で、混在している論文が各バッチに 1–2 本あった。**規則ではなく、1 本の中でそろえることが大事**。このスキルでは `\cref` / `\Cref` に任せる（略形が既定）。
- 補足資料は "the supplementary material" と呼び、節・表の番号まで指す（"Sec. B of the supplementary material"）。最高評価の版には "Appendix" と呼ぶ論文もあるが、CVPR の補足資料は別のファイルなので、投稿版では "supplementary material" とする。

## 7. 再現性と効率の書き方

| 項目 | 本文にある論文（60 本中） |
| --- | --- |
| ±・std・CI | 17% |
| seed | 7% |
| 有意性の検定 | 2% |
| 計算資源（GPU の種類・時間） | 27%（精読では、GPU の機種を本文に書く論文が 22/40） |
| 速度・遅延・メモリ（FPS、ms、GB） | 38%（精読では効率を何らかの形で報告する論文が 23/40） |
| コードの公開・GitHub | 28%（採択版。投稿版はリンク禁止） |
| ユーザースタディ | 15% |

- 実装の詳細は、実験の節の最初に太字の run-in で、本文に書く：データ、学習の反復数、学習率、バッチ、GPU の機種と台数、学習時間。残りのハイパーパラメータは補足資料へ送る。
- 速度は、計測の条件（GPU、解像度、入力の数）とともに書く。表のキャプションに書いてもよい："[Name] runs at [x] FPS on a single [GPU] at [resolution], [k]× faster than [baseline]."
- 表の見出しの ↑↓ と、「太字が最良・下線が 2 位」の説明をキャプションに書く（精読でバッチごとに 3–5/8）。
- 他論文の報告値を使った行は、印（*）を付けて理由を書く。公開コードで学習し直したなら、そう書く。
- ユーザースタディは、参加者数・組の数・選好率を書く。
- 投稿版は "Code will be released." とだけ書く（2026 年はリンク禁止）。
