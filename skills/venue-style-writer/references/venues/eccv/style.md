# ECCV の文体：語の選び方・論証の運び・リズム

数字の出典は `corpus.md` にある。

- 本文の数字：ECCV 2026 の最高評価論文 60 本。
- 要旨の比較：最高評価（Oral + Spotlight）163 本 vs それ以外 2,671 本。最高評価が少ないので、z の絶対値は ICLR・NeurIPS より小さく出る。z が負なら、最高評価で少ない。
- **すべて相関**。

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
| extensive experiments | 19% / 27% | −2.1 | 評価の範囲を具体的に（"on [N] benchmarks across [domains]"） |
| we propose | 41% / 49% | −2.1 | *we introduce / we show / we reformulate*、または観察を主語にする |
| enhance | 9% / 15% | −1.9 | 何がどう変わるか（"recovers [X] that [baseline] loses"） |
| framework | 44% / 50% | −1.7（傾向） | 何をするものかを名詞か動詞で |
| However,（文頭） | 28% / 33% | −1.5（傾向） | 1 文目で文脈と限界を *yet* でつなぐ |

log-odds で最高評価の要旨に少なかった語：*toward, improving, adaptation, distribution, guidance, fusion, often, fine-tuning, challenge, experimental, textual, hierarchical, mitigate, employs, demonstrate, MLLMs, overhead, iterative, reasoning, preserve*。
- → 「[課題] に対処し性能を改善する融合・適応の枠組みを提案し、実験で有効性を示す」という言い回し。

### 1.2 最高評価の要旨に多い語・形

| 語・形 | 要旨での使用（最高評価 / それ以外） | z |
| --- | --- | --- |
| we show (that) | 6.7% / 4.0% | +1.7（傾向） |
| key insight / insight | 17% / 10% | — |
| We から始まる要旨 | 13.5% / 7.7% | — |
| 数値を含む要旨 | 33% / 28%（Oral は 46%） | — |

- log-odds で多かった語：*feed-forward, ray, patch, weights, predicts, handles, track, sensors, bounded, position, periodic, field, resolution, geometry, sparse, error, retrieved, recovered, decompose, view, kernel, generality*。
  - → 最高評価の ECCV 論文は、**何を予測・分解・回復するかを、幾何・計測・センサの具体的な語で言う**。分野の偏り（3D 再構成・計算撮像が Oral に多い）も含む。
- **タイトル**：
  - *for* がやや少ない（47% vs 53%）。
  - 理解・見直しの書き出し（*On / Revisiting / Rethinking / Why / What / How*）が多い（5.5% vs 2.2%、z = +2.7）。
  - 「名前: 説明」は差が無い（62% vs 65%）。

### 1.3 本文で控えめにする語

最高評価論文の 1,000 語あたりの p90 を超えたら、多いと考える。

| 語 | p90 | 補足 |
| --- | --- | --- |
| *framework* | 3.0 | 85% の論文が使う。何をするものかが名詞で言えるなら、そちらを使う |
| *approach* | 2.8 | |
| *achieves* | 2.5 | |
| *utilize / employ* | 1.9 | *use* で足りる |
| *module* | 1.9 | |
| *state-of-the-art* | 1.5 | 73% の論文が使う。比較の相手と条件を言う |
| *mechanism* | 1.3 | |
| *novel* | 1.3 | 52% の論文が使う。精読では "the first" と "novel" の多用は Spotlight に集中していた |
| *we propose* | 1.2 | |
| *paradigm* | 1.2 | 65% の論文が使う。自分の研究に "paradigm shift" は使わない |
| *Specifically,* | 1.2 | |
| *strategy* | 1.1 | |
| *significantly* | 1.1 | 72% の論文が使う。検定が無いなら使わない（3 節） |
| *enhance* | 1.1 | |

- 誇張語（*groundbreaking, revolutionary, unprecedented*）は精読 40 本でほぼ 0。
- 誇張の重ね（"remarkable … unprecedented … superior"）、口語（"Yes!"、"maybe due to"）、"the first" の繰り返しは Oral にもあったが、真似しない。
- 性質の語（*training-free, single-stage, unified, plug-and-play, feed-forward*）は、新規性を 1 語で言う手段として使われている。1 つの論文で 1–2 個にとどめる。

### 1.4 主張の動詞

- *we introduce* が 90% の論文、*we propose* が 83%、*we present* が 55%、*we derive* が 68% に出る。*we show (that)* は 35%、*we prove / theorem* は 22% にとどまる。
- 観察は *we observe / find*（*we observe* は 57% の論文）、解釈は *suggest / indicate*、原因の推定は *we attribute [X] to [Y]* / *we trace [X] to [Y]* で書く。
- **現象に名前を付ける**："We attribute this to a phenomenon we call [Name]: …"。以後その語だけを使い、処方をその名前から導く。

## 2. 論証の運び

### 2.1 鍵となる観察・再定式化で新規性を言う

- 要旨で洞察・言い換えを明示する論文は、精読のバッチごとに 5/8。
- 序論で、洞察を手法名より前か同時に言う（あるバッチで 6/8）。
- 型：
  - "Our key observation is that [object] already carries [information], because [mechanism]."
  - "We reformulate [problem] as [other problem]: [mechanism in one clause]."
  - "Rather than [predicting X], [Method] predicts [Y], which reduces [hard sub-problem] to [easier sub-problem]."
- 精読では、Oral の多くが再定式化で新規性を語り、"the first" を新規性の主張に使うのは Spotlight に多かった。

### 2.2 系統ごとの欠落を言い、「どれも [X] をしない」で締める

- 既存の手法を 2–3 の系統に分け、それぞれの長所と欠落を言う。最後に "None of these lines of work [does X], even though [X] speaks directly to [difficulty]." と 1 文で締める。
- **共通の前提を名指しする**："Despite their diversity, these methods share a common assumption: [assumption]."
- **両面のジレンマ**："Since [A] is [good at P but lacks Q], while [B] is [good at Q but lacks P], neither suffices on its own."
- 前提の指摘を土台にして、観察の図・数値（Fig. 1 か動機づけの節）や理論を重ねる。動機づけ専用の観察の節（対照的な 2 つの数値 → 「予想に反する」→ 問い）を手法の前に置く論文もある。

### 2.3 反論を序論で片付ける

- "A common concern is that [design choice] is too [costly / unstable] for [setting]. In practice, this is not the case: [quantitative fact] ([Fig. 1])."
- 修辞疑問の直後に、観察の証拠を置く："Does [component] actually help, or is it largely ignored? Surprisingly, we find that …"
- **貢献の種類を明言する**："Our contribution is not [type A]. Instead, we [type B]." 2026 年は貢献の種類ごとに査読の基準が変わるので、これが効く。

### 2.4 なぜ効くかを確かめる

- **予測を先に書く**："Without [bias], [two groups] should perform equally. Instead, …" 主張が反証できる形になり、読者が結果の読み方を先に持てる。
- **介入実験**：推論時に部品を外す、マスクの効果が単なる正則化でないことを対照で示す。
- **反証できる予測で組み合わせを正当化する**："If [A] and [B] interfered, the combination should fall behind one of them in some setting; no such case appears."
- **交絡を 1 つずつ潰す分析の連鎖**：各段が、前の段の交絡を名指しする。分析で得た性質を、手法の部品に 1 対 1 で対応させる。
- **序論の主張をアブレーションで閉じる**：同じデータ・同じ形式で、その部品だけを抜いた対照を置く。
- **仮説へ戻る**："This supports our hypothesis in Sec. [n]."

### 2.5 負けを理由つきで認め、別の軸の勝ちで受ける

- 負けた比較や例外を、理由つきで本文に書く論文は精読で約 3/4。
  - "[Method] leads in most settings; the exception is [setting], where [competitor] reaches [a] vs. our [b]. This is expected, since [mechanistic reason]."
  - "We attribute the remaining gap to [inherent trade-off], the price of [capability gained]."
  - 相手が有利な条件（全教師あり、追加データ）を使っているなら、そう書く。
- 理論が利点の小ささを予測する設定なら、負けを理論の確認に変える。
- 改善を慎重に帰属させる："Because [easier task] is close to saturation, we read the larger gains on [harder task] as coming from [intended mechanism]."
- 効率の比較を概念的な主張に格上げする："[Method] outperforms one-stage models [k]× larger, suggesting that [iterative refinement] cannot be replaced by scale."

## 3. 主張の強さ（範囲・ヘッジ・強調）

- ヘッジ語は 1,000 語あたり 1.0（p10–p90 は 0.2–2.9）で、ICCV（0.9）並みに少ない。強調語は 5.0（2.9–8.9）で多め。
  - 数値で強く言う所（主表、速度）と、控えめに言う所（原因の推定、一般化）を分ける。
  - ヘッジは、仮定・例外・推測の箇所に限る。
- **仮定を明示して範囲を切る**："We assume [assumption]; the resulting error is small unless [condition] (Sec. [x] of the supplementary material)."
- **検定の無い *significantly***：72% の論文が使うが、検定（7%）やばらつき（18%）の裏づけは少ない。真似しない。検定をしたときだけ使い、それ以外は数値か *substantially* で書く。
- *the first* は、対象を限定した形で 1 回まで。新規性は再定式化と観察で言う。
- 全称（"all existing methods fail"）を避け、何本中何本、どの条件で、と書く。

## 4. リズム（文と段落の長さ）

| 節 | 平均文長の中央値（語） | 12 語未満の文 | 35 語を超える文 |
| --- | --- | --- | --- |
| 要旨 | 24.3 | 5% | 9% |
| 序論 | 23.7 | 9% | 11% |
| 関連研究 | 19.7 | 18% | 6% |
| 手法 | 24.3 | 15% | 15% |
| 実験 | 18.9 | 23% | 7% |
| 結論 | 21.1 | 9% | 9% |

- **関連研究と実験の文が短い**。ICCV（関連研究と実験 19–20 語）と同じ傾向で、ICLR・ICML（21–25 語）より短い。実験の段落は「設定の短い文 → 数値の文 → 解釈の 1 文」で刻む。
- 手法は長い文と短い文の振れ幅が大きい（標準偏差 15 語）。式の導入・定義は長く、設計の理由は短く書く。
- 段落は 300 語を超えたら分ける。300–400 語の序論の段落や、引用の大きな束を詰めた 1 段落の関連研究は、Oral にもあったが真似しない。
- **短文の連続で対象を絞り込む**：応用 → 対象 → 量と、1 文ずつ絞ってから思考実験を置く型がある。
- コロンは定義と列挙の導入、括弧は補足資料・図への参照に使う。

## 5. 人称・態・時制

- *we* は 1,000 語あたり 12.4 回（p10–p90 は 8.7–18.7）、*our* は 4.0 回、受動態の目安は 8.2 回。手法・実験は *we* で能動に書く。実装の詳細は受動態でもよい（"The model is trained for …"）。
- **時制**：主張・手法の記述・結果の読みは現在形で書く（"[Method] outperforms …"、"Tab. 2 shows …"）。実験の手順は過去形でも現在形でもよい。1 本の中でそろえる。
- *In this paper / In this work* は 37–38% の論文が使う。1 回だけにする。

## 6. 引用と相互参照

### 6.1 引用の形式

- **60 本すべてが番号の引用**（`\cite{}`、`splncs04`）。1 本あたりの中央値は 59 か所。
- **主語にするときは「手法名 + [n]」**（精読でほぼ全部の論文）："RawNeRF [12] trains …"、"[Method] [n] uses …"。
  - 「著者名 et al. [n]」は 23% の論文が使う。古典的な研究、タスクを提案した研究、理論の研究に使う。
  - **裸の番号を主語にしない**（"[12] show that"）。文頭が裸の [n] になる論文は 28% あったが（ICCV は 56%）、精読ではほぼ 0 だった。
  - 番号を名詞のように並べる書き方（"such as [8], [3], and [30]"）も避ける。
- **前置詞の目的語**なら番号だけでよい（"Following [n], we …"、"Building upon [n]"）。
- **束ね方**：
  - カテゴリ名の直後に置く（"[Category] methods [3, 7, 12]"）。番号は昇順にし、連番は範囲で書く（[3–6]）。
  - 3D・再構成の分野は束が大きくなりやすいが、10 本を超える束は分けるか代表例にする。

### 6.2 相互参照

| 形 | 使う論文（60 本中） |
| --- | --- |
| Fig. / Figure | 90% / 27% |
| Tab. / Table | 62% / 60% |
| Sec. / Section | 73% / 17% |
| Eq. / Equation | 43% / 7% |

- **略形（Fig. / Tab. / Sec. / Eq.）が多数**。ICCV と同じで、ICLR・ACL（略さない）と違う。1 本の中でそろえる（`\cref` の設定で統一する）。
- 補足資料は "the supplementary material" と呼び、節・表の番号まで指す（"Sec. B of the supplementary material"、"(Supp. Tab. 3)"）。2026 年は本文に付録が無いので、"Appendix" とは呼ばない。

## 7. 再現性と効率の書き方

| 項目 | 本文にある論文（60 本中） |
| --- | --- |
| ±・std・CI | 18% |
| seed | 10% |
| 有意性の検定 | 7% |
| 計算資源（GPU の種類・時間） | 23%（精読では GPU の機種と台数を書く論文が多数） |
| 速度・遅延・メモリ（FPS、ms、GB） | 38% |
| コードの公開・GitHub | 35%（採択版。投稿版はリンク禁止） |
| ユーザースタディ | 15% |

- 実装の詳細は実験の節の最初に、本文で書く：データ、学習の反復数、学習率、GPU の機種と台数、学習時間。
- 速度は、計測の条件（GPU、解像度、バッチ、版、ウォームアップ、中央値）とともに書く："[Method] runs at [x] FPS on a single [GPU] at [resolution], [k]× faster than [baseline]."
- 指標を選んだ理由と、読み方を書く。
- ユーザースタディは、参加者数・組の数・選好率（勝ち／負け／引き分けの件数）を書く。
- 投稿版は "Code and data will be released." とだけ書く（2026 年はリンク禁止）。
