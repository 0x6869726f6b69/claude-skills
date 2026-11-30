# NeurIPS の文体：語の選び方・論証の運び・リズム

数字の出典は `corpus.md`。

- 本文の数字：NeurIPS 2025 の最高評価論文 60 本（main 48、D&B 4、Position 8）。
- 要旨の比較：最高評価（Oral + Spotlight）833 本 vs それ以外 5,016 本。タイトルが "Position:" で始まる論文は除いた。z が負なら最高評価で少ない。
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
| we propose | 38% / 45% | −3.6 | *we show / we prove / we find / we introduce*、または何が分かったかを主語にする |
| extensive experiments | 15% / 20% | −3.3 | 評価の対象と範囲（"on [N] benchmarks spanning [domains]"） |
| framework | 37% / 43% | −3.3 | 何をするものかを名詞か動詞で |
| novel | 29% / 34% | −2.9 | 新しさは対比（"Unlike …"）と、何が初めてできるかで示す |
| However,（文頭） | 34% / 38% | −2.3 | 1 文目で文脈と限界を *yet / but* でつなぐ（"[X] is standard for [task], yet …"） |
| Specifically, | 9% / 12% | −2.2 | 具体化は次の文の主語で |
| enhance / strategy / state-of-the-art | 21% / 24%、15% / 17%、25% / 28% | −1.7〜−1.8（傾向） | 何がどう変わるかを書く |

log-odds で最高評価の要旨に少なかった語：*experimental, shifts, sensitive, methods, utilizing, domain, applied, leverages, especially, baseline, specifically, overlooking, effective, enhance, propose, applicable, extensive, particularly, hallucinations, limitations, framework, ensuring, proposed, novel, existing, establishes, demonstrate*。→ 「既存手法の限界を見落としに対処する効果的な枠組みを提案し、広範な実験で有効性を示す」という定型の言い回し。

### 1.2 最高評価の要旨に多い語・形

| 語・形 | 要旨での使用（最高評価 / それ以外） | z |
| --- | --- | --- |
| we show (that) | 16.0% / 11.3% | +3.8 |
| surprisingly / surprising | 3.4% / 1.9% | +2.6 |
| we prove / theorem | 8.6% / 7.0% | +1.7（傾向） |
| We から始まる要旨 | 16% / 13% | — |
| key insight / insight | 22% / 16% | — |

log-odds で多かった語：*scaling, unclear, tradeoff, laws, agnostic, special, open-weight, uncover, why, suggest, quantifies, necessary, smaller, case, harm, find, question, failures, perfect, rare, property, bounds, strictly, strongly*。→ 最高評価の NeurIPS 論文は、**「なぜ・どこまで・何が必要か・どんな代償があるか」を明らかにする語彙**（*why, necessary, tradeoff, bounds, unclear, failures*）と、規模の語（*scaling laws*）で要旨を書く。分野の偏り（理論・スケーリング・安全性が Oral に多い）も含む。

タイトルでは、*for* を含むものが少なく（35% vs 41%、z = −3.2）、主張の文（4.1% vs 2.6%、z = +2.5）と問い（1.8% vs 1.0%、z = +2.0）が多い。

### 1.3 本文で控えめにする語

最高評価論文の 1,000 語あたりの p90 を超えると多い：

| 語 | p90 | 補足 |
| --- | --- | --- |
| *approach* | 3.0 | |
| *strategy* | 2.4 | |
| *framework* | 2.4 | |
| *utilize / employ* | 2.4 | |
| *achieves* | 2.4 | |
| *enhance* | 1.8 | |
| *we propose* | 1.5 | |
| *state-of-the-art* | 1.4 | |
| *significantly* | 1.3 | 3 節 |
| *Specifically,* | 1.1 | |
| *mechanism* | 1.1 | |
| *novel* | 1.0 | 62% の論文が使う。精読の Oral の手法論文は 0–数回 |
| *paradigm* | 0.7 | 技術的な意味（学習の枠組み）以外では使わない |
| *crucial / pivotal / vital*、*very / quite* | 0.6 | |

- *delve* は 2 本だけ。*remarkable* は 37% の論文が使うが、分野一般の成功を述べる冒頭に限られる。
- 誇張語（*groundbreaking, revolutionary, unprecedented, paradigm shift, game-changer*）は精読 40 本で 0。感嘆符も 0。
- 強調語の重ね（"excellently aligning", "strongly supporting"）、*synergistic / seamlessly* の繰り返し、*shocking* のような感情の語は、最高評価論文にもあるが真似しない。統計の数値があれば形容詞は要らない。

### 1.4 主張の動詞

- 証明したことは *prove / establish / show*、実験で見つけたことは *find / observe / show*、解釈は *suggest / indicate*、仮説は *hypothesize / postulate*。経験的な結果を *proven* と書かない。
- main と D&B では *we believe* をほとんど使わず（Position だけ）、信念ではなく *postulate / hypothesize / suggest / likely* で述べる。
- 現象・量・パターンに名前を付ける："We refer to [pattern] as the [Name], since it [what it characterizes]."、"We call these [items] [term]."。以後その語だけを使う。

## 2. 論証の運び

### 2.1 通念・最も近い先行研究の前提に挑む

精読 40 本で最も多い型（バッチごとに 4–5/8）。

- 通念の型："A common assumption in [field] is that [X] is necessary for [Y]. We test this assumption directly."、"This view rests largely on evidence from [restricted regime]; we show that it does not carry over to [realistic regime]."
- 前提の型："Existing [approaches] assume [assumption]; this assumption fails when [condition 1] or [condition 2]."
- 逆説の型：既知の公式から矛盾する帰結を導き（「この最適解は訓練データしか生成しない」）、独立した 1 行の問いにする。gap を文献の欠落ではなく論理の矛盾として立てるので強い。
- 束ねる型：散らばった先行の観察を "In [n], …" で 3–5 個並べ、最後の 1 文で "A common thread runs through these reports: each can be read as a consequence of [single cause]." とまとめる。自前の実験なしで gap に説得力が出る。
- 理論の型：「既知の上界と下界の差」「30 年来の未解決問題」「対立する 2 つの理論の和解」。
- 新しさは「先行研究の逆の主張」との対比で言う："The observation that [phenomenon] is new: [prior work] in fact reports the opposite."

### 2.2 問いを立て、最後に答える

- 問いを独立した行・斜体・番号（Q1–Qk）で置く。結論か Discussion で "Q[k]: [one-line answer]." と 1 行ずつ答える。読者が「結局何が分かったか」を確実に持ち帰れる。
- 広い問いを、量で答えられる問いへ二段で絞る（"Question 1 → Question 2"）。先行研究も同じ見方をしていると示してから絞ると、主定理に入る前に「何を測れば答えになるか」で合意できる。
- 2 つの系統の相補性から「両方の長所を得られるか」を問う："This contrast raises a natural question: can a single method [property of A] while also [property of B]?" → "We answer this question affirmatively by …"

### 2.3 既知の手法・結果を特殊例として回収する

- "When [parameter] is set to [value], [our objective] reduces to that of [prior method]; [our method] is therefore a strict generalization of it."（60 本中 25%、精読では理論・手法の論文の大半）
- 回収すると、先行との比較がそのままアブレーションとして読める："Because [prior method] is a special case of [ours], any improvement over it can be attributed to [the added capability]."
- 記法がそろってから先行研究と比べる（手法の節の末尾に "**Relation to prior work.**"）。差分が式の 1 項で言える。
- 理論でも、既知の結果（古典的な性質、既存最良の計算量、標準設定の特徴付け）と一致することを示す。

### 2.4 交絡を切り分け、予測を検証する

- 「1 つだけを動かす」："To isolate [factor], we [hold X fixed] and vary only [Y]; any remaining difference in [metric] must therefore come from [cause]."
- 競合する効果を先に名指しする："Varying [knob] changes both [A] and [B]; to separate them, we [intervention] while keeping [B] fixed."
- 理論から予測を引き出す："[Theorem] further predicts that [quantity] should [direction] as [factor] changes. We test this by [controlled manipulation]."
- 部品を意図的に壊す："We deliberately [break / remove] [component]; meaningful results appear only when [component] is correct."
- 自明なベースラインで指標を較正する："For reference, a [trivial baseline] attains [value], whereas [system] attains [value]."
- 直観に反する現象は 3 段で："At first glance, [phenomenon] seems [unexpected]. One hypothesis is that [H]. To test it, we …"

### 2.5 範囲を自分で宣言し、反論に先回りする

- 主張しないことを先に言う："We emphasize that we do not claim [stronger property]; every statement about [aspect] refers only to [narrower component]."
- 境界条件を結果の節で自分から示す："While [method] matches or improves [metric] in most settings, [condition] remains a case where [alternative] is preferable, because [mechanism]."
- 未解決を次の節の動機にする："Although we have shown [partial result], we have not yet excluded [alternative explanation]; Section [n] addresses this point directly."
- 予想外の結果への疑いを先に処理する："Although these results may seem surprising, we verify in Appendix [X] that our implementation reproduces [reference] under [original settings]."
- 一見した失敗を洞察に反転させる（修辞疑問で矛盾を立て、可視化で原因を示す）。

### 2.6 意義を 3 か所で言う

- 置き場所：要旨の最後の文、序論の最後の段落、結論の最初の文（精読で多数）。
- 型：(a) 通念を覆す、(b) 対立する理論を和解させる、(c) 他分野で起きた規模の効果が新しい領域でも起きる、(d) 未解決問題を解く・差を閉じる、(e) 「少ない資源で同じ性能」、(f) 分野ごとの含意（"For [audience A], our results suggest …; for [audience B], …"）、(g) 研究慣行への含意（単一モデルからの結論の信頼性など）。
- 自己評価の語（"establishing a new paradigm"、"set a new standard"）で意義を言わない。何が分かり、誰が何に使えるかで言う。

## 3. 主張の強さ（範囲・ヘッジ・強調）

- **ヘッジ語は 1,000 語あたり中央値 1.9**（ICML 1.7、ICCV 0.9、ACL 3.0）。**強調語は 4.8**（ICML 3.7、ICCV 5.8）。論文ごとの差が大きい（ヘッジ p10–p90 は 0.6–6.7）。Position 論文はヘッジが多く、手法の論文は少ない。
- **ヘッジを置く場所**：結果の解釈（"which suggests that"、"likely because"、"We hypothesize that"）、境界条件、限界。**要旨と貢献の箇条書きにはほとんど置かない**。
- **"significant(ly)"**：82% の論文が本文で使うが、有意差検定は 8–12% だけ。検定か区間があるときだけ使い、無ければ *substantially* か数値で書く（最高評価論文の悪い習慣で、真似しない）。
- **"the first"**：1 本の中で何度も言わない（最高評価論文にも 3–6 回繰り返す例があるが、かえって検証を誘う）。言うなら 1 回、範囲つきで。*to the best of our knowledge* は 17% の論文が各 1 回。
- 要旨の断定（*will*）と本文のヘッジ（*may / could*）を食い違わせない（Position で見られた弱点）。
- 数値は 1 か所で定義し、要旨・本文・キャプションで同じ値を使う（要旨と本文で数値がずれる例が最高評価論文にあった）。

## 4. リズム（文と段落の長さ）

節ごとの平均文長（語、論文ごとの平均の中央値と p10–p90）：

| 節 | 平均文長 | 文長のばらつき（SD） | 12 語未満の文 | 35 語超の文 |
| --- | --- | --- | --- | --- |
| 要旨 | 22.9（19.0–28.5） | 6.9 | 7% | 7% |
| 序論 | 24.2（19.9–29.8） | 10.2 | 11% | 14% |
| 関連研究 | 22.0（17.2–29.4） | 9.2 | 14% | 10% |
| Preliminaries | 24.2（18.8–32.5） | 12.1 | 17% | 14% |
| 手法・理論 | 22.4（19.1–27.8） | 12.6 | 16% | 13% |
| 実験 | 20.6（15.9–25.5） | 10.2 | 20% | 9% |
| 分析・アブレーション | 21.1（18.5–26.3） | 10.4 | 17% | 12% |
| 結論 | 22.6（18.5–29.3） | 8.0 | 10% | 10% |

- 序論と Preliminaries の文が長く、実験の文が短い（12 語未満の文が 2 割）。
- 段落は太字の run-in 見出しで区切る（精読 40 本のほぼ全部）。結果の見出しは主張の文にする。
- Position 論文は文が長く（平均 24–29 語）、脚注で細部を逃がす（1 本に 10–36 個）。main は付録へ送る（本文から付録を 7–19 回参照）。
- 序論の 1 段落に手法の全体を詰め込まない（280 語の段落のような例は真似しない）。同じ文を序論と手法の節で繰り返さない。

## 5. 人称・態・時制

- *we* は 1,000 語あたり中央値 12.8 回、*our* は 3.7 回、受動態の目安 8.0 回。
- 時制は **現在形が多数派**：*we use* 123 vs *we used* 4、*we evaluate* 79 vs 4、*we show* 57 vs 4、*we compare* 48 vs 5、*we observe* 46 vs 8、*we train* 42 vs 3、*we find* 34 vs *we found* 13、*we prove* 18 vs 0。
- 先行研究の発見を語るときは過去形も使い（"Smith et al. [12] found that …"）、主張の中身は現在形。
- 会話調（"let's"、"We've"）、"Please refer to …" の連発、"It is trivial to see why" のような読者に負担を押しつける言い回しは、最高評価論文にもあるが真似しない。

## 6. 引用と相互参照

### 6.1 引用の形式

- **番号の引用が 72%**（60 本中 43 本）、**著者・年が 23%**（14 本）、混在 3 本。精読では、理論の論文に著者・年や alpha 型のキーが多く、CV・システム・データ・Position の論文に番号が多い。どちらも許容されているので、**全編で一貫させる**。原稿の .bib と著者の好みが優先で、決まっていなければ番号（`\cite{}`）。
- **番号の引用を主語にするとき**は「著者名か手法名 + [n]」が主流（精読で番号の論文のほぼ全部）："Smith et al. [12] show that …"、"MethodX [12] uses …"、"[Dataset] [12] provides …"。裸の番号を主語や場所にする（"[12] show that"、"In [23], …"）のは少数で、真似しない。
- Position 論文は著者名 + [n] を主語にする（3/3、"As Smith [40] notes"）。法学風のピンポイント（"[n, p. x]"）、例示の "[e.g., n]" も使う。
- 番号の束ねは "[3, 7, 12]" や範囲 "[1–5]"。7–9 件の束は珍しくないが、十数件を 1 つの括弧に入れない。
- 著者・年の論文は natbib（`\citet` / `\citep`）。括弧の引用を名詞として使わない（"In (Smith et al., 2024)" は誤用）。先行論文の定理番号まで指す（"[Smith et al., 2023, Thm. 2.1]"）のは理論論文の作法。

### 6.2 相互参照

- **略さない形が多数派**：*Figure N* 75% の論文 vs *Fig. N* 38%、*Table N* 65% vs *Tab. N* 15%、*Section N* 67% vs *Sec. N* 18%。式は *Equation* 22% と *Eq.* 23% で同程度。1 本の中ではどちらかに統一する。
- 付録への参照が多い（88% の論文）。言い回しは短く："Details are included in Appendix [X]."、"All proofs are deferred to Appendix [X]."、"see Appendix [X] for details"、"For completeness, we provide the derivation in Appendix [X]."、"due to space constraints"。キャプションの末尾で送る（"Details in Appendix B.3."）型もある。
- 付録の結果を本文で 1 文に要約してから送る（"In Appendix [X], we show that [result]."）。本文から付録の図番号だけを指して主張の根拠にしない。
- 定理・仮定は番号で参照する（"Theorem 3"、"Assumption 2"）。

## 7. 再現性と統計の書き方

NeurIPS の Paper Checklist は再現性・error bar・計算資源を問う。最高評価論文でも本文の記述は少ない（下表）ので、**書けば差がつく** 項目として扱う。

| 項目 | 最高評価論文（60 本中） | 書き方 |
| --- | --- | --- |
| ばらつき（±・std・CI・error bar） | 33% | "mean ± std over [N] seeds"、"95% confidence intervals over [N] runs"。何を表すか（std か標準誤差か）と、何回の試行かを書く |
| seed の明記 | 17% | 本文かキャプションに 1 回 |
| 有意差検定 | 8–12% | 検定の名前と p。比較の差が小さいとき |
| 計算資源 | 13%（精読では GPU の型番 25%） | "All experiments run on [N] [GPU type]; training takes [time]." 細部は付録 |
| コードの公開 | 38%（精読では 5 割強） | 投稿版は匿名のリンクか補足資料。採択版で URL |
| 定理 | 35% | 仮定の明示と証明の場所 |
| LLM の名指し | 30% | 版と推論設定。LLM を方法の部品として使ったなら実験設定に書く（LLM Policy） |

- 評価の妥当性：LLM で作った問題を同じ LLM で採点する、などの設計は本文でその妥当性を論じる（最高評価の D&B 論文にも論じていない例があったが、真似しない）。
- 汚染：学習データが非公開のモデルを評価するなら、"overlap with [our data] cannot be excluded; the reported scores are best read as an upper bound on [capability]." のように読み方を指定する。
