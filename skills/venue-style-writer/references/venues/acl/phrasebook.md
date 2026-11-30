# ACL フレーズ集：働き（move）ごとの定型句と型

中身は 2 種類。

- ACL 2025・2026 の受賞論文 68 本の本文で数えた定型句（件数つき）。
- 精読した 40 本から構造だけを抜き出して書き直したテンプレート。

**ここにあるのは、多くの論文で共通に使われる定型句と、特定の論文の文ではない「型」だけ。** 論文の文を写さないこと（剽窃として扱われうる。ACL は AI の利用を checklist で開示させる）。

表記：

- `[...]` は埋めるスロット、`{A | B}` はどちらか。
- 〔N 本〕は、その句を含む論文の数（68 本中。1 本で何度使っても 1）。
- 引用は `\citep` → (Author et al., 2024)、`\citet` → Author et al. (2024)、`\citealp` → Author et al., 2024（括弧なし）。

## 目次

1. 要旨
2. 序論
3. 関連研究
4. 手法・資源の構築
5. 実験・分析
6. 結論・Limitations・倫理
7. 種類ごとの型（資源・社会的影響・分析）
8. 接続の言い回し（頻度表）

---

## 1. 要旨

**S1–S2 文脈と gap**

- `[Field] has largely approached [problem] through [default assumption]. We argue that in [class of settings], [neglected property] matters.`
- `Existing [resources | evaluations] largely {measure | target} [narrow condition], leaving [broader condition] — [one-clause definition] — largely untested.`（受賞論文の要旨に *leaving* が多い）
- `[Prior line of work] has shown that [established finding]; however, [these resources] {do not capture | overlook} [specific property].`
- `Existing [resources] are limited in [dimension 1], [dimension 2], and [dimension 3]. More fundamentally, they [core flaw], so [consequence for evaluation].`
- `[Mechanism] is usually adopted for [reason A], yet it has repeatedly been reported to [unexpected effect B], and existing accounts do not explain why.`（分析・理論の論文の「パズル」型）
- 問いで始める（分析論文）：`Do [models] actually [have capability], or do they [reproduce it only under condition]?`

**S3 転回**〔In this work, we 24 本、We introduce 23、In this paper, we 20、We present 18、Here, we 12、We propose 10〕

- `We introduce [Name], {the first | a} [resource type] for [task], comprising [N units] in [N languages] from [N sources], {created | annotated} by [native | expert] speakers.`
- `To close this gap, we introduce [Name], a [artifact type] that [core operation] by [mechanism].`
- `Through [analysis] of [object], we trace [observed problem] to [root cause]; building on this, we [design choice].`
- `We explain this through [analytical lens from another field].`
- 現象の命名：`We identify a [named bias]: [content of the bias].`（2026 年の要旨はコロンで言い切る型が増えている）

**S4–S6 発見・範囲・意義**

- `We find that [finding 1], and that [finding 2]. [Finding 3] holds across [models | languages], except for [case].`
- `We show that while [approach] offers [benefit A] and [benefit B], it {falls short of | underperforms} [baseline] when [condition].`（トレードオフを要旨に書く）
- `[Best model] reaches only [x] on [our resource], compared with [y] for [human experts].`
- `These findings {underscore | highlight} the need for [practice change].`（受賞論文の要旨に *underscore*・*need* が多い）
- `Based on these results, we recommend [practice change] for [audience].`
- `We release [resource] {under [license] | to support [use]}.`（投稿版では匿名のリンクか「公開予定」とだけ書く）

## 2. 序論

**P1 文脈と動機**

- `[Capability] is increasingly used for [application], where [stakeholder] must [desired behavior] without [explicit cue or support].`
- `[Region | population] accounts for [share] of [languages | speakers], yet [resource type] for these languages remains [scarce | text-only | translated].`
- `[Question] has been studied in two largely separate traditions: [tradition A] \citep{a} and [tradition B] \citep{b}. [Insight from B] has not yet been tested within [A].`

**P2 gap の証拠（監査・比較・階段）**〔rely (heavily) on 44 本、fail(s) to 35、struggle(s) 28、remain(s) [challenging / unclear / underexplored] 20、overlooked / unexplored 19〕

- `Of the [N] [benchmarks] we reviewed, [k] presuppose [premise] (Table [n]); only [m] [meet requirement].`
- `Prior [evaluations] share [three] shortcomings: (i) [coverage gap], (ii) [method gap], and (iii) [evidence gap].` → 答え：`We address each in turn. First, [remedy for (i)]. Second, [remedy for (ii)]. Third, [remedy for (iii)].`
- `A power analysis indicates that roughly [n] [items] per [unit] are needed to detect [effect] at [α]; earlier studies relied on [m1] and [m2].`
- `To make this concrete, we organize [prior benchmarks] into [K] levels by [dimension]; [level K], which requires [property], is not covered by any of them.`
- `Consider [input in the standard form]. When it is [transformed] into [variant], [system] [specific failure], which suggests that [system] relies on [shallow cue].`
- `We confirm this concern empirically in Figure [n]: [observable effect] once [condition].`（自分の結果の前方参照）

**P3 借りる枠組み・問い**

- `We refer to [phenomenon] as [new term]. It parallels [established concept] in [discipline], but the two are not interchangeable: [key difference].`
- `Following [established taxonomy] \citep{x}, we cover [A], [B], and [C]; we set aside [D] because it bears less directly on [scope].`
- `This leads to a central question: [direct question]? We break it into [k] sub-questions: (RQ1) [...]? (RQ2) [...]?`
- `For [system] to [fulfil its role], it needs to be both [property A] ([operational definition]) and [property B] ([operational definition]).`
- `We hypothesize that [desired outcome] arises when two conditions hold: [condition 1], and [condition 2].`
- `Achieving [goal] requires two things: (1) [R1]: [what it demands]; (2) [R2]: [...]. [Name] meets them with two matching components: (1) [C1] for [R1]; (2) [C2] for [R2].`

**P4–P5 答えと結果の予告**

- `Within the scope of our experiments, we find that (1) [finding 1]; (2) [finding 2]; and (3) [finding 3].`
- `[Model family] scores [x] on [our resource], while [human experts] reach [y], so [capability] is {not yet | largely} solved by [approach].`
- `This pattern implies a prediction for [other domain | human data]: [prediction], which [future experiment type] could test.`

**貢献**〔(Our | The) contributions are 23 本、summarized as follows 13〕

- `Our contributions are as follows:` → 箇条書き 3 項目（最大 4）。項目は名詞句か動詞で始め、節番号を添える。
  - `**[Resource].** [Name], [N] [items] in [N] languages with [property] (Section 3).`
  - `**[Analysis].** We show that [finding], controlling for [confound] (Section 5).`
  - `**[Recommendation].** We derive [N] recommendations for [audience] (Section 7).`
- 分析論文は貢献ではなく発見を番号で：`Our main findings are: (1) …; (2) …; (3) ….`
- 優先性：`To our knowledge, [Name] is the first [type] to [property] under [controlled condition].`（範囲を付ける）

## 3. 関連研究

〔In contrast, 46 本、Unlike 33〕

- run-in の見出し：`**[Axis of our setting 1].**` / `**[Axis 2].**` / `**[Adjacent field].**`（2–4 個。年代順にしない）
- 段落の締め：
  - `In contrast, [ours] [does X], which none of the above [does | supports].`
  - `[Ours] addresses these gaps by [key design].`
  - `What these efforts share is that [common gap].`
  - `Whether [property] holds for [our setting] remains underexplored.`
- 批判の連鎖：`[Prior work 1] [does A], but [limitation]; [prior work 2] [does B], yet [limitation].`
- 受け継ぐ相手：`Our work builds on \citet{x}, but differs in [N] respects: …`
- 資源名を主語にする：`[Benchmark] \citep{x} {introduces | evaluates} [scope]; however, it [missing property].`
- 隣接分野：`Work in [adjacent field] has examined [related question] \citep{a, b}; we bring [its method] to [our setting].`

## 4. 手法・資源の構築

**全体像と設計の理由**〔To (tackle | overcome | mitigate | bridge) 32 本、To address this / these 25、Building on 20、Inspired by 15〕

- `[Method | Pipeline] consists of [N] {components | steps}, outlined in Figure [n]: …`
- `The central design decision in [method] concerns [component]. Where prior work [does A], we instead [do B]; a pilot experiment (Figure [n]) indicates that this [reduces failure X].`
- `Despite its simplicity, [choice] is sufficient for two reasons: (1) [reason]; (2) [reason].`
- `Because [property of the standard choice] makes [goal] difficult, we instead adopt [alternative], which [key property].`
- `We adopt [protocol A] instead of [protocol B]: under [B], [failure mode], which would make [comparison] unfair.`
- `We do not construct [category], since it is underspecified with respect to [target property]; for instance, [one-line illustration].`
- `Guided by the observation that [diagnosed phenomenon], we design [component] to [function].`（診断 → 設計）
- `[Name] departs from [baseline A] and [baseline B] in three ways. First, … Second, … Third, …`

**定義と指標**〔Formally, 19 本〕

- `Throughout this paper, "[term A]" denotes [definition], whereas "[term B]" denotes [definition].`
- `[Metric] quantifies [construct], adapting [theory] from [field]. It ranges from [a] to [b]; [v1] means [interpretation], [v0] means [interpretation], and [vr] corresponds to chance.`
- `Crossing [binary axis 1] with [binary axis 2] yields four cases; misclassifying [cell i] as [cell j] corresponds to [named failure], which we measure as [metric].`

**資源の構築**

- `**Goal.** [one-line aim]. [Procedure], discarding [N] ([x]%) [items] that [criterion]. **Output.** [N] [items] with [property].`（段階ごとに繰り返す）
- `Each [item] is labeled independently by two [experts]; a third resolves disagreements, and [items without consensus] are removed.`
- `Annotators are [native speakers | domain experts with N years of experience], recruited via [platform]; the guidelines were revised over [N] pilot rounds.`
- `We include [language] to cover [region | typological feature]; [language] is excluded because [criterion].`
- `To prevent leakage, we {split by [unit] | keep a hidden test set | fix the version to [date]}, so that [what is measured] is not confounded by [memorization].`
- `We include [model] as [role: a current frontier system | an earlier-generation model to probe [effect] | a representative open-weight model].`

## 5. 実験・分析

**問い・仮説**〔we hypothesize that 15 本〕

- `We test [k] hypotheses: whether [H1], whether [H2], and whether [H3].`
- `Hypothesis [n] ([Label]): [prediction]. This tests whether [claim].` → 結果で `This confirms Hypothesis [n]: [claim restated].`
- `If [hypothesis] holds, we expect [effect]. Conversely, if [alternative] were the cause, [manipulation] should [different outcome].`
- `[Condition] serves as the [control | probe]: it checks whether models can [ability]. Its gold label is [label].`

**結果の段落**〔We find that 34 本、outperform(s) 43、We observe that 22、Interestingly, 18、on par with / comparable to 15〕

- run-in を主張の文に：`**[Subject] [does X] but not [Y].** It is often assumed that [expectation] \citep{x}. Figure [n], however, shows that [contrary observation].`
- `**[Factor] {improves | hurts | does not affect} [outcome].** Table [n] shows [observation with number]. We attribute this to [mechanism], since [reason].`
- `On [easy subset], [models] look competent ([metric] = [x]). On [contrast subset], the same models drop to [y], showing that [interpretation].`
- `Removing [component] lowers [metric] from [x] to [y], which indicates that [task] depends on [component] rather than on [alternative source].`
- `[Intervention] lowers [error A] ([x] → [y]) but raises [error B] ([x'] → [y']); it moves the error rather than removing it.`
- `A higher [aggregate metric] does not imply [desired property]: [model] has the best [aggregate metric] but not the lowest [risk metric].`
- `Comparing lines [1–7] with [8–15] of Table [n], …`（大きな表を案内する）

**解釈・代替説明**

- `A difference between [A] and [B] could also stem from [alternative explanation]. To rule this out, we [control]; in all settings, [result], so [alternative] cannot account for [effect].`
- `By construction, [manipulation] leaves [quantity measured by the baseline] unchanged; any change in [our measure] therefore reflects [property only ours captures].`
- `An account based on [alternative] predicts [pattern]. We find the reverse, which favors [our account].`
- `This outcome is unexpected but consistent with [theory], since [reason]. One plausible explanation is that [property of data or setting].`
- `[Method] trails [baseline] when [setting]. We attribute this mainly to [mechanism]; the benefit is thus [condition]-dependent rather than general.`
- `We do not see [expected effect] for [condition]; one candidate explanation is [reason], which [future test] could check.`
- `Although [result] could be anticipated from [prior theory], our contribution is to [formalize | measure] it and to show that it holds under [conditions].`
- `Our results support [the first condition] and give [modest | partial] support for [the second].`
- `We do not claim that [stronger interpretation]; our results indicate only that [narrower claim].`

**評価器・統計**

- `To validate [automatic judge], we compare its labels with [human annotators] on [n] items ([agreement measure] = [value]); [evaluated models] are excluded from judging to avoid self-preference bias.`
- `We report [LLM-judge metric] only as a secondary check against [failure mode]; our conclusions rest on [primary metric].`
- `[Metric] of [value] corresponds to roughly [intuitive unit, e.g., one flipped judgment per N items].`
- `These differences are statistically significant ([test], [statistic] = [value], p < [α]; [N] [units]).`
- `Although the absolute difference is small, [group] differs significantly from [others] ([test], p < [α]); the trend in [other measure] does not reach significance.`
- `Results are averaged over [N] seeds; shaded regions show 95% bootstrap confidence intervals.`
- `In absolute terms, [method] costs more than [baseline] ([figures]). Spread over [number] usable [outputs], its cost per [output] is [comparable | lower].`

## 6. 結論・Limitations・倫理

**結論**〔We (have) presented / introduced / proposed 23 本、We believe 17、We hope 12〕

- `We {introduced | presented} [contribution] and showed that [main finding]. [One-sentence implication].`
- `For [field A], our results [implication A]; for [field B], they [implication B].`
- `Overall, [model class] seem to [behavior A] rather than [behavior B]; addressing [problem] will likely require [direction], not [current fix] alone.`

**Limitations**（必須。`\section*{Limitations}`）〔Limitations 53 本、future work 40〕

- 向き：`Because we [design choice for control], [quantity] is probably {over | under}estimated relative to [naturalistic setting].`
- lower bound：`Because [our construction] covers only [subset of variation], our numbers should be read as a lower bound: under [more natural condition], [effect] is likely to be larger.`
- 3 段：`First, [concrete limitation]. While [evidence that its impact is small] (Appendix [X]), [residual risk]. Future [versions | work] should [specific remedy].`
- 言語：`All [data | experiments] are in [language(s)]; whether [finding] carries over to [other languages | varieties] is untested, and [reason it might differ].`
- 範囲：`We evaluate only [language | jurisdiction | domain], where [resource condition holds]; for [other settings], [expected difference].`
- 選んだ理由：`We chose [simpler option] deliberately to avoid [confound]; now that [main claim] is established, [joint variant] is a natural next step.`
- 標本：`Our sample is restricted to [population] recruited via [platform] and may not reflect [broader population]. We nevertheless adopt [measure], despite [known bias], because [justification].`
- 評価：`[Upstream measure] captures [property], and its relation to [downstream use] remains uncertain.`
- モデルの範囲：`[Method] needs access to [internal states | weights], so it currently applies only to [model class].`
- 費用：`Building [resource] required approximately [amount] in [API costs | GPU hours]; reproducing the evaluation costs about [amount] per model.`

**倫理の節**（任意。`\section*{Ethical Considerations}`）

- 参加者：`[Number] annotators, recruited through [platform], were informed of [purpose and intended use] and of their right to withdraw, and were paid [rate], above [local wage reference]. The protocol was {approved by | exempted by} [review board].`
- 個人情報：`[Participants] gave informed consent to [recording | release]; we removed [personally identifying information] following [regulation].`
- 公開と用途：`We release [artifact] under [license] and restrict its use to [purpose]; [component] is withheld because [risk].`
- 悪用：`[Resource | method] is intended for [defensive use], but it could also help [misuse]; we therefore [mitigation, e.g., notify developers before release].`
- 誤用の注意：`Our [metrics | data] should not be used to justify [specific harmful action].`
- AI 利用の開示（採択版の Acknowledgements）：`We used [AI assistant] for [writing assistance | coding] in [scope]; all content was reviewed by the authors.`

## 7. 種類ごとの型

**資源・ベンチマーク**

- 比較表の導入：`Table 1 compares [Name] with existing [resources] along [N] dimensions: [list].`
- 人の上限：`[Human experts] reach [x]%, whereas the best model reaches [y]%, leaving a gap of [d] points.`
- 使い方の指示：`[Name] is intended for evaluation only; scores should not be averaged across [subsets], because [reason].`
- 維持：`We plan to update [Name] every [period] to limit contamination.`

**社会的影響**

- 害の読み替え：`False positives on [group]'s text amount to [silencing], whereas false negatives leave [harm] unaddressed.`
- 提言：`We derive [N] recommendations (R1–R[N]) for [developers | policymakers]: …`
- 実務への含意：`These results suggest which [use cases] can rely on [reference-based evaluation] and which require [preference-based evaluation].`

**分析・理論**

- パズル：`Adding [constraint] should, if anything, limit [model]; yet it improves [outcome]. We ask why.`
- 理論と実験の対応：`Each result below corresponds to [Theorem | prediction] [k].`
- 範囲の限定：`We view this as [preliminary | lightweight] evidence for [claim], not as [stronger claim].`

## 8. 接続の言い回し（文頭、論文単位の件数、68 本中）

| 文頭 | 論文数 | 主な役割 |
| --- | --- | --- |
| However, | 68 | 対比・限界 |
| While … / Although … / Despite … | 59 / 46 / 31 | 譲歩してから主張 |
| Furthermore, / Additionally, / Moreover, / In addition, | 50 / 38 / 26 / 18 | 追加 |
| By … / Given … / With … | 48 / 36 / 34 | 手段・前提から入る |
| Finally, / First, / Second, / Third, | 47 / 38 / 30 / 11 | 列挙 |
| In contrast, | 46 | 先行研究・条件との対比 |
| Specifically, | 44 | 具体化（多用しない） |
| For example, / For instance, | 44 / 35 | 例示（ACL では例を本文に書く論文が多い） |
| Recent … | 39 | 文脈（"Recent work has …"） |
| Unlike … | 33 | 差分を先に |
| Therefore, / Consequently, / Thus, / As a result, | 29 / 26 / 21 / 21 | 帰結 |
| Notably, | 28 | 強調（使いすぎない） |
| In this work, / In this paper, | 24 / 19 | 転回 |
| To address … | 24 | 課題 → 手段 |
| Overall, / Instead, / Formally, | 20 / 19 / 19 | まとめ / 退けて言い直す / 定義 |
| Interestingly, / Inspired by … | 18 / 15 | 予想外の観察 / 系譜 |
| Nevertheless, / In particular, / In practice, | 14 / 14 / 14 | 譲歩の後の主張 / 具体化 / 実装上の扱い |
