# ICML の文体：語の選び方・論証の運び・リズム

数字は ICML 2025・2026 の最高評価論文 80 本の本文と、採択 9,982 本の要旨から（`corpus.md`）。要旨の比較は、Position 論文（主張を述べる論文）を除いた最高評価 871 本 vs それ以外 8,825 本。z が負なら最高評価で少ない。**すべて相関**。

## 目次

1. 語の選び方
2. 論証の運び
3. 主張の強さ（範囲・ヘッジ・強調）
4. リズム（文と段落の長さ）
5. 人称・態・時制
6. 引用と相互参照

---

## 1. 語の選び方

### 1.1 最高評価の要旨で少ない語・形

| 語・形 | 要旨での使用（最高評価 / それ以外） | z | 代わりに |
| --- | --- | --- | --- |
| コードの URL・"code is available" | 14% / 22% | −5.5 | 投稿版では書かない（匿名性）。採択後も要旨には入れない論文が多い |
| we propose | 40% / 48% | −4.1 | *we show / we prove / we derive / we introduce*、または何を示したかを主語にする |
| achieves | 34% / 39% | −3.0 | 何がどれだけ変わったかを書く（"reduces [error] by …"）。範囲を付ける |
| strategy | 11% / 15% | −2.8 | 何をするかを動詞で（"reweights", "anneals"） |
| However,（文頭） | 29% / 33% | −2.6 | 譲歩の構文（"Although …, …"、"…, yet …"）で 1 文に収める |
| intricate / nuanced | 0.2% / 1.2% | −2.6 | 削る |
| enhance | 12% / 15% | −2.2 | improve、または何がどう良くなるか |
| approach | 31% / 34% | −2.0 | 傾向のみ。手法名か具体的な名詞 |
| novel | 21% / 23% | −1.9（傾向） | 新しさは対比（"Unlike …"）と範囲で示す |
| framework / utilize・employ / paradigm / extensive experiments | 40% / 43% など | −1.6〜−1.7（傾向） | 部品の名前より働き。評価の対象と範囲を書く |

log-odds で最高評価の要旨に少なかった語：*existing, methods, propose, two-stage, address, issue(s), strategy, adaptively, achieves, various, designed, heavily*。→ 「既存手法の問題に対処する 2 段階の戦略を提案し、達成する」という定型の言い回し。

### 1.2 最高評価の要旨に多い語・形

| 語・形 | 要旨での使用（最高評価 / それ以外） | z |
| --- | --- | --- |
| we show (that) | 17.5% / 12.8% | +3.9 |
| surprisingly / surprising | 2.8% / 1.3% | +3.6 |
| 問いの文（?） | 4.5% / 2.5% | +3.4 |
| we prove / establish、theorem | 10.9% / 8.1% | +2.9 |
| we find / observe / reveal that | 8.2% / 6.2% | +2.2 |
| explain / why、understand | 4.8% / 3.8%、10.6% / 9.1% | +1.4〜+1.5（傾向） |

log-odds で多かった語：*understood, what, how, exact, derivation, prove, establish, theory, equivalence, emergence, finding, known, imply, closed (form), sufficiently, nearly*。→ 最高評価の ICML 論文は、**「何がわかったか・何を証明したか・なぜそうなるか」** の語彙で要旨を書く。分野の偏り（理論・解釈・科学への応用が Oral に多い）も含む。

### 1.3 本文で控えめにする語

最高評価論文の 1,000 語あたりの p90 を超えると多い：*framework*（p90 2.9）、*utilize / employ*（1.6）、*enhance*（1.4）、*strategy*（1.4）、*Specifically,*（1.2）、*state-of-the-art*（1.0）、*novel*（0.6）、*very / quite*（0.6）、*crucial*（0.4）、*extensive experiments*（0.4）。

*novel* を本文で使う論文は 48%（ICCV は 77%）。精読した Oral の 1 バッチでは 4 本中 3 本が一度も使わない。

### 1.4 貢献・主張の動詞

- 証明したことは *prove / show / establish*（*provably*）、論証したことは *argue / contend*（*probably*）と書き分け、タイトルまで一貫させる。
- *we show that* は 60% の論文が本文で使う。*we find / observe that* は結果の節に多い。
- 自分の概念・現象に名前を付ける："which we refer to as [name]"、"We call this [name]"。以後その語だけを使う。

## 2. 論証の運び

### 2.1 gap は「既存研究が暗黙に置く前提」で立てる

精読 40 本の約 3/4 が、先行研究の前提（線形化、静的な設定、平均だけを見る、元のデータに自由にアクセスできる、評価が単一の数値 など）を名指しして gap を作る。

- 型："These approaches differ in [detail] but rest on a shared premise: [premise]. This premise does not hold for [case of interest]."
- 前提が崩れたときの帰結を具体的に言う（何が、どれだけ失われるか）。概算で規模を示すと強い（"if [scenario], roughly [x]% of [resource] is idle"）。
- 自前の観察（予備実験、素朴な案の失敗）は、序論か手法の冒頭に置く（約 10/40）。
- 理論論文は gap を「理解の欠如」として言う（"…, yet it remains unclear when / why …"）。

### 2.2 中心の問いと 2 項の構造

- 論文全体を 1 つの問いへの答えとして読めるようにする。中心の問いを序論で明示する（約 12/40）。斜体の独立行にする型もある。
- 2 項の構造（2 つの系統・2 つの理由・訓練側と推論側）を立て、答えをそれぞれに対応させる。後で「前述の 2 つの限界を克服する」と明示的に回収する。

### 2.3 既知の手法を特殊例として回収する

「我々の枠組みは [A] と [B] を特殊例として含む」は、ICML で最もよく使われる位置づけの手段（1 バッチで 5/8）。パラメータの値で示すと、統一の主張が 1 行で検証できる（"Setting η = 0 recovers [A], and η = 1 recovers [B]"）。既知の真実を回収する実験を sanity check として最初に置く型もある。

### 2.4 素朴な案 → 失敗 → 修正を、同じ表・図で見せる

素朴な変種を実際に動かして失敗を見せ（"To expose this gap, we first train a naive variant …"）、修正で同じ指標が回復することを同じ表で示す。設計が好みではなく必然に見える。

### 2.5 反論に先回りする

- 交絡を問いの見出しにして潰す（"**Is this merely due to [confound]?**"）。
- 帰無の予測を先に書いてから測る（"If [effect] were an artifact of [X], [Y] would stay flat."）。
- 自明だという反論を自分で挙げて退ける（"A standard construction is [known example]; however, it is worst-case and rarely arises in practice."）。
- 仮定が強いという反論に先に答える（"[Assumption] may appear restrictive. However, …"）。
- 理想化と現実のずれを Remark で定量化する。

### 2.6 悪い知らせから反転する

手法の弱点や困難を先に証明し尽くしてから、"While the above might appear to be bad news, …" で反転し、軽い変更で回避できることを示す。弱点を自ら立証すると、解決の価値が上がる。

## 3. 主張の強さ（範囲・ヘッジ・強調）

- **ヘッジ語は ICCV の約 2 倍**（1,000 語あたり中央値 1.7、ICCV 0.9）、**強調語は少なめ**（3.7、ICCV 5.8）。ICML では、主張の範囲を正確に言うことが強さとして読まれる。
- 範囲の付け方："under mild assumptions"、"particularly when [condition]"、"up to [x]×"、"in our setting"、"under the benchmarked setting"、"among [class of methods]"、"approaches — and in some regimes surpasses — [reference]"。精読では要旨の見出しの主張に範囲を付ける論文が 1 バッチで 4–6/8。
- **貢献の箇条書きは断定で書く**（ヘッジは解釈・原因推定の文だけ）。
- "the first" を言うなら、直後に範囲を付ける（"To our knowledge, [method] is the first to [property] in [setting]. Because its [cost] grows with [factor], it is best suited to [regime]."）。
- 理論論文の強い副詞（*completely*, *exactly*）は、範囲の限定と既知の結果の回収とセットで使う。
- "significant(ly)" は統計の裏づけ（p 値・CI）があるときに使う。無ければ "substantially" か数値。
- 誇張語（*groundbreaking, unprecedented, revolutionary, remarkable* を自分の結果に）は精読でほぼ見られない。大文字や感嘆符での強調は真似しない。

## 4. リズム（文と段落の長さ）

節ごとの平均文長（語、論文ごとの平均の中央値と p10–p90）：

| 節 | 平均文長 | 文長のばらつき（SD） | 12 語未満の文 | 35 語超の文 |
| --- | --- | --- | --- | --- |
| 要旨 | 22.7（17.9–27.7） | 7.2 | 10% | 8% |
| 序論 | 24.9（21.6–30.6） | 11.1 | 13% | 17% |
| 関連研究 | 25.0（20.2–29.7） | 11.6 | 12% | 17% |
| Preliminaries | 23.3（17.8–28.5） | 11.9 | 18% | 14% |
| 手法・理論 | 23.0（19.0–27.3） | 12.6 | 16% | 13% |
| 実験 | 21.4（17.9–25.0） | 11.0 | 19% | 10% |
| 結論 | 23.2（16.5–26.9） | 7.9 | 11% | 10% |
| Impact Statement | 19.8（15.6–28.8） | 6.7 | 10% | 5% |

- ICCV と比べて、**序論と関連研究の文が長い**（著者・年の引用が文を長くする。関連研究は ICCV より 5 語長い）。実験の文は短め。
- 手法・理論の節は、長い定義の文の後に短い文で要点や直観を言う（"Intuitively, …" は 23% の論文）。
- 段落は太字の run-in で区切る（精読の全バッチでほぼ全論文）。

## 5. 人称・態・時制

- *we* は 1,000 語あたり中央値 13.5 回、*our* は 3.4 回（ICCV の約半分。"our method" より手法名を主語にする）。受動態の目安 8 回。
- 時制は **現在形が多数派**：*we use* 169 vs *we used* 15、*we evaluate* 120 vs 15、*we observe* 85 vs 9、*we compare* 69 vs 7。過去形がやや残るのは *we found*（27 vs *we find* 75）と *we trained*（16 vs 63）。
- 先行研究の発見を語るときは過去形も使い（"X et al. (2023) found that …"）、論文の主張の中身は現在形（"they show that …"）。

## 6. 引用と相互参照

### 6.1 著者・年の引用（natbib）

- **括弧の引用が中心**：80 本すべてが使い、1 本あたり中央値 56 回。`\citep{…}` → (Smith et al., 2024; Lee & Kim, 2025)。
- **叙述の引用**（`\citet{…}` → Smith et al. (2024)）は 56% の論文が使い、中央値 2 回。その研究が文の主語になるとき（直接の土台、比較対象、批評、系譜）に限る。理論・分析の論文に多く、手法の論文は少ない。
- 手法名を主語にして括弧で引用する形が多い："SimBa (Lee et al., 2024) further …"、"[Name] ([Author], [year]) [verb] …"。略語と引用は 1 つの括弧にまとめる："(SSMs; Gu et al., 2021)"。
- **誤用を避ける**：括弧の引用を名詞や前置詞の目的語として使う（"In (Smith et al., 2024), the authors …"、"Following (X, 2025), …"）。精読の複数のバッチで見つかった崩れで、`\citet` を使えば防げる。叙述の引用の直後に同じ文献を括弧で重ねない。
- "et al." は著者が 3 人以上のとき（スタイルファイルの規定）。

### 6.2 相互参照

- **略さない形が多数派**：*Figure N* 63 本 vs *Fig. N* 17 本、*Table N* 62 vs *Tab. N* 2、*Section N* 52 vs *Sec. N* 9。スタイルファイルの `\usepackage[capitalize,noabbrev]{cleveref}` が `\cref` でこの形を出す。式は *Equation (N)* 31 本、*Eq. (N)* 21 本と混在。
- 付録の参照が非常に多い（*Appendix X* を 64 本が使い、合計 638 回）。"(proof in Appendix A.2)"、"deferred to Appendix C due to space constraints"。
- 定理は "Theorem 3.1"、仮定は "Assumption 2" と番号で参照する（`\cref{thm:…}`）。
