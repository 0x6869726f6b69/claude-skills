# ICLR の文体：語の選び方・論証の運び・リズム

数字の出典は `corpus.md` にある。

- 本文の数字：ICLR 2025・2026 の最高評価論文 60 本。
- 要旨の比較：最高評価（Oral + Spotlight）820 本 vs それ以外（Poster）8,241 本。z が負なら最高評価で少ない。
- **すべて相関**。

## 目次

1. 語の選び方
2. 論証の運び
3. 主張の強さ（範囲・ヘッジ・強調）
4. リズム（文と段落の長さ）
5. 人称・態・時制
6. 引用と相互参照
7. 再現性と統計の書き方

---

## 1. 語の選び方

### 1.1 最高評価の要旨で少ない語・形

| 語・形 | 要旨での使用（最高評価 / それ以外） | z | 代わりに |
| --- | --- | --- | --- |
| framework | 28% / 39% | −5.9 | 何をするものかを名詞か動詞で言う（"a training objective that …"、"a test that …"） |
| extensive experiments | 12% / 18% | −4.6 | 評価の対象と範囲（"across [N] model families and [M] tasks"） |
| paradigm | 6% / 10% | −3.7 | 技術的な意味（学習の設定）以外では使わない |
| we propose | 38% / 44% | −3.2 | *we show / we prove / we find / we introduce*。または、何が分かったかを主語にする |
| enhance | 17% / 22% | −3.2 | 何がどう変わるかを書く（"reduces [error] by …"、"makes [X] possible"） |
| state-of-the-art | 22% / 27% | −3.1 | 比較の相手と条件を名指す（"matches [baseline] at [k]× lower cost"） |
| fundamental | 6% / 9% | −2.7 | なぜ基礎的なのかを 1 句で言う |
| achieves | 35% / 40% | −2.5 | 結果の向きと大きさで言う |
| approach | 36% / 40% | −2.1 | 手法の名前か、何をするかで言う |
| However,（文頭） | 36% / 39% | 傾向 | 1 文目で文脈と限界を *yet / but* でつなぐ |

log-odds で最高評価の要旨に少なかった語：*framework, reasoning, original, experiments, robust, extensive, lightweight, preserve, strong, paradigm, semantic, fail, establishes, struggle, textual, baselines, adaptive, trade-off, multi-agent, datasets, stability, rewards, signals, systematically, existing, benchmarks, fine-grained, multimodal*。
- → 「既存手法は [課題] に苦しむ。我々は軽量で頑健な枠組みを提案し、広範な実験で強い性能を示す」という、定型の言い回し。

### 1.2 最高評価の要旨に多い語・形

| 語・形 | 要旨での使用（最高評価 / それ以外） | z |
| --- | --- | --- |
| we show (that) | 17.8% / 11.3% | +5.5 |
| we prove / theorem | 8.4% / 5.9% | +2.9 |
| surprisingly / surprising | 3.2% / 1.9% | +2.4 |
| We から始まる要旨 | 14.5% / 10.4% | — |
| key insight / insight | 22% / 17% | — |

- log-odds で多かった語：*emergence, discover, laws, definition, how, connection, simulate, scaling, intractable, well-known, hence, truth, random, investigating*。
  - → 最高評価の ICLR 論文は、**「何が現れ、何が分かり、何とつながるか」を言う語彙**（*emergence, discover, laws, connection, how*）と、定義・証明の語（*definition, intractable, well-known, hence*）で要旨を書く。
  - 分野の偏り（スケーリング則、表現の幾何、理論が Oral に多い）も含む。
- *delve* も最高評価でわずかに多かった（1.0% vs 0.2%）が、件数が少ない。使わない。
- **タイトル**：
  - コロン（50% vs 57%、z = −3.9）、「名前: 説明」（42% vs 47%、z = −2.8）、*for*（33% vs 40%、z = −4.0）が少ない。
  - 主張の文と、理解型の書き出し（*Understanding / On / Rethinking / What / Why / How*）は傾向として多い。

### 1.3 本文で控えめにする語

最高評価論文の 1,000 語あたりの p90 を超えたら、多いと考える。

| 語 | p90 | 補足 |
| --- | --- | --- |
| *approach* | 2.9 | |
| *achieves* | 2.6 | |
| *enhance* | 2.1 | |
| *utilize / employ* | 2.1 | *use* で足りる |
| *framework* | 1.9 | |
| *strategy* | 1.6 | |
| *significantly* | 1.5 | 77% の論文が使う。検定が無いなら使わない（3 節） |
| *state-of-the-art* | 1.2 | |
| *Specifically,* | 0.9 | |
| *we propose* | 0.9 | 80% の論文が使うが、1 本あたり 1–2 回 |
| *novel* | 0.8 | 62% の論文が使う。精読では 1 本 1–2 回まで。7 回使う Oral もあったが真似しない |
| *module* | 0.6 | |
| *fundamental* | 0.5 | |
| *very / quite* | 0.5 | |
| *mechanism*、*paradigm*、*crucial / pivotal / vital* | 0.4 | |

- 誇張語（*groundbreaking, revolutionary, unprecedented, paradigm shift*）は精読 40 本でほぼ 0。
- 宣伝調の語（*revolution, undoubtedly, excitingly, incredibly, remarkable / excellent / creative / innovatively, novelly*）や、結論の大仰な締め（*new paradigm, setting a new standard, the key to advancing*）は Oral にもあったが、真似しない。主張を支える証拠があっても、語で損をする。
- *remarkably / astonishingly simple* は、自分の結果の単純さを言うときにだけ使われていた。
- 文頭の *To this end,* は 60 本中 8 本だけ。代わりに *To address [X], we …* を使う。

### 1.4 主張の動詞

- 種類ごとの動詞：
  - 証明したこと：*prove / establish / show*
  - 実験で見つけたこと：*find / observe / show*
  - 解釈：*suggest / indicate*
  - 説明の候補：*hypothesize / posit / conjecture / attribute … to*
- 経験的な結果を *proven* と書かない。
- 理論・分析の論文は *propose / introduce* より *show / prove / establish / formalize / analyze* を好む（*propose* を一度も使わない Oral もある）。手法・データの論文は *introduce / propose / design / build / develop*。
- *we believe* はほとんど使わない（精読のあるバッチで 0/8）。信念ではなく *hypothesize / suggest / likely* で述べる。
- **現象・量・失敗に名前を付ける**："We refer to [pattern] as [Name]"。序論で名付けた現象を、定理・実験の見出しで同じ語で回収する。

## 2. 論証の運び

### 2.1 支配的な手法の前提を名指しする

精読で最も多い gap の立て方（バッチごとに 4–6/8）。

1. 標準手法の価値を先に認める（"[Method] has become the default for [task], largely because [advantage]."）。
2. その導出・評価が黙って置いている前提を 1 つ名指しする（"Its derivation, however, quietly relies on [assumption]." / "Prior work evaluates only settings in which [favorable condition] holds."）。
3. 前提が崩れたら何が起きるかを、問いの連続で立てる（"What happens to [guarantee] when it fails? How far does [method] drift, and can the drift be corrected?"）。
4. 貢献を、その問いの答えの順に並べる。

- 理論で前提の崩れを証明できるなら、補題・命題で示す。既知の失敗の原因（データ不足、最適化の誤差、被覆の不足）を 1 つずつ外し、「新しい失敗モードである」ことを守る。
- **両面のジレンマ**も同じ働きをする："[A] ensures [property 1] but forgoes [property 2], whereas [B] obtains [property 2] at the expense of [property 1]."
- 序論に自前の予備実験の数値を並べる論文は少ない（あるバッチで 0/8）。gap の証拠は、前提の指摘、具体的な失敗例（図・小さな反例）、理論の 3 つが中心。

### 2.2 問いを 1 文で立て、仮説を 1 文で添える

- 序論に疑問文 37%（60 本中）。独立した行・斜体・"we ask:" の形で 1 文にする。
- 問いの直後に 1 文の仮説を置く（"We hypothesize that [mechanism]."）。実験の節で "To test this hypothesis, we [controlled manipulation] and measure [quantity]." と回収する。
- **知見を 1 文の命題として独立に表示する**："The main premise of this work is that [one-sentence claim]." 論文全体の主張が 1 行に圧縮され、査読者が検証の対象を取り違えない。
- 番号つきの RQ は少ない（8%）。答えは、太字の主張文か、命題の番号つきの問い（"(k) Does [X] determine [Y]? (Proposition [n]) — Yes."）で返す。

### 2.3 既知の手法・結果を特殊例として回収する

- 30%（60 本中）。定理を持つ論文の大半が、どこまでが既知でどこからが自分かを明示していた。
- 型："When [parameters] take [classical values], [our operator / bound] reduces exactly to [known object]; outside this case it [richer behavior]."
- 差分の説明が 1 文で済み、先行研究との比較がそのまま検証になる。
- 類推で洞察を導入する型（"We take inspiration from [well-understood domain], where [hand-designed operator] became [learnable component]."）も、回収と組み合わせると強い。

### 2.4 最強の反論を自分で立て、対照で潰す

分析・理解型の Oral の芯になる型。

- **偽の相関でない場合の帰結を先に列挙する**："If [observed structure] were an artifact of [confound], we would not expect [prediction 1] or [prediction 2]; we test both below."
- **構造を壊す対照**：ランダムな行列・部分空間、シャッフル、構造を壊したデータ分割、学習前のチェックポイント、意味の無い入力。
- **1 因子だけを動かす**："To isolate the effect of [component], we keep [everything else] fixed and change only [component]."
- **資源をそろえる**：パラメータ数・計算量・トークン量をそろえる。そろわないなら、ベースラインに予算を足す。
- **効果量の読み方を添える**：高次元での類似度の基準、偶然の確率への言い換え（"the probability that random rankings are this close is [p]"）。
- **2 つの要因を問いで立てて切り分ける**："Which of [A] and [B] drives the gain? We construct [variant] that keeps [A] but removes [B]."

### 2.5 不利な結果を書き、条件つきの主張に変える

- 負けた点・弱い点を本文で書いて原因を説明する論文は、精読で約 2/3。
- **小さい利得を条件で説明する**："Gains are large on [A] and marginal on [B]. In [B], performance is limited by [other bottleneck], so [component] is not the deciding factor." 弱点が主張の精度に変わる。
- **見かけの勝ちを解剖する**：ベースラインの指標が高い場合でも、診断を見せて「望む性質を反映していない」ことを示す。
- **予想どおりの null 結果**には理由を付ける（"This outcome is expected, because in [regime] both methods model [object] equally well."）。
- 比較がベースラインに有利なら、"conservative in favor of [baseline]" と明言する。

### 2.6 意義を「何が分かったか」で言う

- 査読の問いは、意義を「コミュニティに価値のある新しい知見」としている。SOTA を主張の柱にしない Oral・Spotlight は、精読のバッチごとに 3–5/8。
- 意義は、**要旨の最終文と結論の最終文の 2 か所**で言う（精読で一貫）。例："These results highlight [principle] as a key consideration for [goal]"、"This perspective provides a principled explanation for [phenomenon]"。
- 動機は、序論の P1–P3 で外的な価値（安全性、コスト、実務の複雑さ、分野の目的）に結びつけて言う。

## 3. 主張の強さ（範囲・ヘッジ・強調）

- ヘッジ語は 1,000 語あたり 1.5（p10–p90 は 0.45–3.2）で、ICML（1.7）・NeurIPS（1.9）よりやや少ない。強調語は 4.1（2.1–6.8）。
  - 断定するのは、定理と表の数値。
  - 解釈は *may / could / suggests / likely* で書く。
  - 主張の強さを語で下げる書き方もある（*to some extent, some evidence of, proof-of-concept, state-of-the-art level*）。
- **範囲を自分で切る**（あるバッチで 5/8）："We do not claim [stronger property]; our claim is limited to [narrow statement]."、"This evaluation does not show that [attacker] has no recourse; it compares worst cases."、threat model や評価の目的を独立の段落で明文化する。
- **範囲の限定の 3 段構え**：「単純だが基礎的で、解析はすでに非自明」→「拡張は範囲外」→「ただし定性的には後の節で論じる」。
- **全称を避ける**："all past works", "impossible", "renders all existing techniques ineffective", "outperforms all existing" は Oral にもあったが、真似しない。
  - 範囲は「本論文の設定では」に限る。
  - 何本中何本で勝ったかを書く（"in 3 of 4 languages"、"14 of 18 metrics"）。
- **注意書きは脚注に**：本文は断定し、前提の条件を脚注に置く書き方が、Oral の一部に見られた（1 本で脚注 9–13 個）。多用はしない。
- **検定の無い *significantly***：
  - 77% の論文が使い、精読では seed も分散も示さずに使う Oral が多かった。
  - 真似しない。検定をしたときだけ使い、それ以外は *substantially* か数値で書く。
  - t 検定つきで使う論文もある。
- *first* は 98% の論文に出るが、多くは序数の意味。新規性の *the first* は、対象を限定した形で 1 回まで（"the first [scale]-level [resource]"）。*To the best of our knowledge* は 12% の論文が使い、どれも 1 回だけ。

## 4. リズム（文と段落の長さ）

| 節 | 平均文長の中央値（語） | 12 語未満の文 | 35 語を超える文 |
| --- | --- | --- | --- |
| 要旨 | 24.4 | 7% | 12% |
| 序論 | 24.8 | 11% | 18% |
| 関連研究 | 24.9 | 11% | 17% |
| 手法・理論 | 24.6 | 16% | 14% |
| 実験 | 21.5 | 16% | 11% |
| 結論 | 22.2 | 8% | 11% |

- ICML（序論・関連研究 25 語）に近く、NeurIPS（序論 24 語・実験 20.6 語）より実験の文がやや長い。
- **短い文の置き場所**：問い、仮説、定理の平易な読み、限界の宣言、太字の主張文。10–25 語で書く。
- 背景・解釈・条件は 30 語を超えてよい。
- 段落は 40–270 語と幅がある。**250 語を超えたら分ける**。300 語超の段落や 1,000 語の結論を持つ Oral もあったが、真似しない。
- 結果のまとめの段落（200–250 語）を 1 つだけ置く型がある。
- **記号の使い方**：
  - コロン：一般 → 具体、用語の命名、列挙の導入（精読でほぼ全部）。
  - ダッシュ：挿入による言い換えとトレードオフ。
  - 斜体：研究の問い、対比語、強調。
  - 引用符：分野の用語や口語の導入。
- 米英の綴りを混ぜない。略語（"c.f."）を揺らさない。

## 5. 人称・態・時制

- *we* は 1,000 語あたり 14.5 回（p10–p90 は 10.2–19.8）、*our* は 4.2 回、受動態の目安は 8.1 回。手法・実験は *we* で能動に書く。
- **時制**：
  - 主張・発見・定理は現在形："[X] induces [Y]"、"Theorem 2 shows"。
  - 実験の手順は過去形でも現在形でもよい。1 本の中でそろえる。
  - 関連研究は、*show / propose*（現在形）と *showed / proposed*（過去形）が混在する。段落の中でそろえる。
- 序論の *In this paper / In this work* は 55% の論文が使う。1 回だけにする。

## 6. 引用と相互参照

### 6.1 引用の形式

- **60 本すべてが natbib の著者・年**（`\citet` / `\citep`）。番号式は 0 本。
- 主語にする引用（"[Author] ([Year]) show"）は、引用の約 2 割。1 本あたりの中央値は 6 回で、括弧の引用は 31 か所。
- **使い分けは論文の種類と場面で決まる**：
  - 理論・分析の論文は、先行研究の主張・観察・定理を論拠にするとき `\citet` を主語にする（1 本で 9–25 回）。
    - "[Author] ([Year]) show that …"
    - "Following [Author] ([Year]), we …"
    - "as shown by [Author] ([Year], Theorem 1)"
  - 手法・システム・データの論文は、手法・モデル名を主語にし、著者を括弧に送る（"[Method] ([Author], [Year]) constructs …"）。著者を主語にした引用が 0 回の Oral もある。
  - 著者を主語にする 3 つの場面：
    - (a) 先行研究の特定の主張を批判するとき
    - (b) 構成や手順を直接受け継ぐとき（"following the protocol of"）
    - (c) 自分の結果を特定の先行研究と比べるとき（"While [Author] ([Year]) find …, our …"）
- **束ね方**：
  - 一般的な主張には、括弧に 2–5 本。
  - 分野の地図を示すときは 5–15 本（年代順に並べると歴史が示せる）。
  - 代表例だけなら "(e.g., [A]; [B]; [C])"。個別の主張には 1–2 本。
  - 参照位置まで示してよい（"[Author], [Year], Cor. 2.18"）。
- **真似しない誤用**（精読で約 1/3 の論文にあった）：
  - 括弧の引用を名詞・主語にする（"In contrast to ([Author], [Year])"、"the prior work of ([Author], [Year])"）。
  - 括弧に入れるべき所に `\citet` を裸で置く（"cosine scheduler [Author] ([Year])"）。
  - `\citet` を括弧の中に並べる。
  - 著者名を二重に書く。
  - → 主語なら `\citet`、それ以外は `\citep` に統一する。
- 要旨に引用を入れる論文は少ない（あるバッチで 1/8）。入れるのは、現実に起きている問題の裏取りのときだけ。

### 6.2 相互参照

| 形 | 使う論文（60 本中） |
| --- | --- |
| Figure / Fig. | 73% / 35% |
| Table / Tab. | 70% / 10% |
| Section / Sec. | 62% / 28% |
| Equation / Eq. | 15% / 27% |

- 略さない形が多数。1 本の中で、どちらかにそろえる（`\cref` の設定で統一する）。
- 付録は同じ PDF の "Appendix [X]" と呼ぶ（"supplementary material" と呼ぶより自然）。
- 付録への参照は、括弧に入れて文の流れを止めない（"(see Appendix [X])"、"(proofs in Appendix A)"）。

## 7. 再現性と統計の書き方

| 項目 | 本文にある論文（60 本中） |
| --- | --- |
| ±・std・CI・error bar | 27% |
| seed・独立な試行の数 | 18% |
| 有意性の検定・p 値 | 10% |
| 計算資源（GPU の種類・GPU 時間） | 22% |
| コードの公開・GitHub | 35%（要旨・脚注・Reproducibility Statement を含めると、精読で約 2/3） |

- 最高評価論文でも本文の記述は少ない。ただし ICLR の査読は、実験の厳密さと再現性を長所として挙げている。また Reproducibility Statement は、本文の場所を指す索引なので、指す先が本文に要る。
  - "mean ± std over [N] seeds" をキャプションか本文に書く。
  - 計算資源を 1 文で書く（"[N] × [GPU]; about [h] hours per run"）。
- 統計量を、読者の直観に届く形に言い換えると効く（"To put this into perspective, [chance-level comparison]."）。
- 指標の読み方を定義と一緒に書く（"A value of [upper] means …; a value of [lower] means …"）。
- データ・モデルのバージョン（API のモデル名と日付）を明記する。
- 実験の公平性（計算量・パラメータ数・データ量をそろえたか）は、本文の 1 文で書く。
