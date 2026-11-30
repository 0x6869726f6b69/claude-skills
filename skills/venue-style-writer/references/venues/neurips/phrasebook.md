# NeurIPS フレーズ集：働き（move）ごとの定型句と型

中身は 2 種類。

- NeurIPS 2025 の最高評価論文 60 本の本文で数えた定型句（件数つき）。
- 精読した 40 本から構造だけを抜き出して書き直したテンプレート。

**ここにあるのは、多くの論文で共通に使われる定型句と、特定の論文の文ではない「型」だけ。** 論文の文を写さないこと（NeurIPS は剽窃・自己剽窃のない独自の内容を著者の責任とする）。

表記：

- `[...]` は埋めるスロット、`{A | B}` はどちらか。
- 〔N 本〕は、その句を含む論文の数（60 本中。1 本で何度使っても 1）。
- 引用は番号なら `\cite{x}` → [12]、著者・年なら `\citet{x}` → Smith et al. (2024)、`\citep{x}` → (Smith et al., 2024)。番号の引用を主語にするときは「著者名か手法名 + [n]」。

## 目次

1. 要旨
2. 序論
3. 関連研究
4. 手法・理論
5. 実験・分析
6. 結論・限界
7. D&B と Position
8. 接続の言い回し（頻度表）

---

## 1. 要旨

**S1–S2 文脈・限界・問い**

- `[Technique] has become a standard tool for [task], yet [specific limitation] still prevents [desired use].`（1 文目で文脈と限界を同居させる）
- `[Method family] is now standard for [task], yet whether [property] genuinely requires [component] has rarely been examined.`
- `A common assumption in [field] is that [X] is necessary for [Y]. We test this assumption directly.`
- `Both [family A] and [family B] have clear strengths, yet each falls short: [A] [limitation], whereas [B] [limitation].`
- `We study whether and how [phenomenon] [occurs / helps] in [setting].`（問いから入る）
- `Prior work established [bound / result], leaving a [size] gap between [known lower] and [known upper].`（理論）

**S3 転回**〔In this work, we 27 本、In this paper, we 22、We introduce 19、We propose 18、Here, we 15〕

- `In this work, we show that [finding], contrary to [prevailing view].`
- `We introduce [Name], a [type] that [core action] without requiring [costly ingredient].`
- `We answer this question affirmatively by [approach].`
- `The core idea is to model [new quantity] instead of [standard quantity]; from its definition alone, we derive [relation] that serves as [training target].`
- `Our main result closes this gap: [informal statement of the theorem].`（理論）
- `Our analysis reveals [finding 1] and [finding 2], and explains why [observed behavior].`

**S4–S6 結果・範囲・意義**

- `[Name] [reduces / improves] [metric] by up to [x]× while [keeping cost], and matches [stronger baseline] with [fraction] of [resource].`
- `We find that [simple ingredient] alone suffices to [goal], with one caveat: [the useful signal] appears only [where / when].`
- `These results suggest that [implication], and point to [direction].`
- `For [audience A], our results suggest [implication A]; for [audience B], they indicate [implication B].`
- `We release [code / data / models] to support [use].`（投稿版では匿名のリンクか「公開予定」とだけ）

## 2. 序論

**P1–P2 文脈と既存の系統**

- `[Task] has progressed rapidly, largely because of [driver]; however, [specific requirement] remains [costly / unresolved].`
- `For the past [period], [component] has served as the default building block for [applications]; the prevailing practice is to [adapt] it for each [downstream use].`
- `[Task] inherently consists of two coupled problems, [A] and [B]; yet existing work optimizes only [A].`
- `Despite encouraging results, [prior approach] constrains [the model's behavior] rather than [the underlying target]; as a result, [practical symptom].`

**P3 gap と問い**〔rely (heavily) on 39 本、fail(s) to 30、remain(s) [challenging / unclear / underexplored] 21、struggle(s) 20、overlooked / unexplored 14〕

- `Existing [approaches] assume [assumption]; this assumption fails when [condition 1], [condition 2], or [condition 3].`
- `In [n], [observation 1]. In [m], [observation 2]. [...] A common thread runs through these reports: each can be read as a consequence of [single underlying cause].`
- `This view rests largely on evidence from [restricted regime]; we show that it does not carry over to [realistic regime].`
- `At first glance, [phenomenon] seems [expected / unexpected], since [reason]. This reasoning, however, presumes [hidden premise].`
- `These observations lead to a single question: [question]?`（独立した行・斜体に）
- `This contrast raises a natural question: can a single method [property of A] while also [property of B]?`
- `We organize our study around [k] questions: (Q1) [...]? (Q2) [...]? (Q3) [...]?`
- `No existing [approach] simultaneously offers [property A], [property B], and [property C].`
- `As Figure 1 shows, holding [component] fixed and changing only [factor] alters [outcome] substantially, which suggests [insight].`

**P4 答え・洞察**〔To address this / these 28 本、To this end, 15、Inspired by 16〕

- `To address these challenges, we introduce [Name], which [core mechanism].`
- `Our key insight is that [condition in problem A] takes the same form as [condition in problem B], so [problem A] can be handled with the tools developed for [problem B].`
- `Guided by [principle from another field], in which [one-clause definition], we [design].`
- `Our analysis of [workload / data] shows that [pattern 1] and that [pattern 2]. These findings lead to two design challenges: (1) [...]; and (2) [...]. To address the first, we [technique 1]; to address the second, we [technique 2].`

**P5 結果の予告と主定理**

- `Theorem 1.1 (informal; see Theorem [m] for the formal statement). Under [assumptions], [algorithm] guarantees [property].`
- `In this work, we find that [result], which [contrasts with / extends] [prior report].`
- `The observation that [phenomenon] is new: [prior work] in fact reports the opposite, namely that [contrary claim].`

**貢献**（任意。箇条書き 40%）〔(Our | The) contributions are 10 本、summarized as follows 8〕

- `Our contributions are as follows:` → 3–4 項目。
  - `We [prove / show] that [result] (Section [n], Theorem [k]).`
  - `We introduce [Name], [what it does] (Section [n]).`
  - `[Name] [achieves result] on [benchmarks], [with resource advantage] (Section [n]).`
- 箇条書きの代わり：`**Problem [k]: [Short name].** [Evidence that the field relies on an implicit assumption]. **Solution [k]: [Short name].** We [artifact / procedure] (Section [x]).`

## 3. 関連研究

〔In contrast, 38 本、Unlike 29〕

- run-in の見出し：`**[Axis 1].**` / `**[Axis 2].**`（2–4 個。本文は短く、詳しくは付録へ）
- 段落の締め：
  - `In contrast, we [difference], which [benefit].`
  - `Unlike [prior line of work], which [assumption / limitation], our approach [difference] and can be combined with [orthogonal methods].`
  - `In this work, we [what we do differently].`
- 最も近い研究：`The closest prior work, [Name] [n], also [shared element]; unlike [Name], we [difference], because [reason].`
- 特殊例：`[Method X] and [Method Y] are both instances of [objective] with [setting X] and [setting Y], respectively. We instead [remove / replace what], which [consequence].`
- 付録へ：`For a comprehensive review, see Appendix [X].`

## 4. 手法・理論

**手法**〔Instead, 18 本、Building on 14〕

- `[Method] consists of [N] components, outlined in Figure [n]: …`
- `Challenges (i) and (ii) are addressed in Section [a], and (iii) in Section [b].`
- `A natural first attempt is to [naive approach]. This fails because [reason], so any solution must [requirement].`
- `A naive approach would [alternative]; however, this incurs [cost]. Instead, we [chosen design], which [benefit].`
- `**[Component].** [Observed problem], as shown in Figure [n]. To address this, we [design], which [mechanism]. As a result, [effect].`
- `Rather than [adding a new component], we focus on [component already present in every pipeline], which [practical advantage].`
- `So far, [the formulation] does not depend on [parameterization]. We now introduce [model] to approximate it.`
- `**Relation to prior work.** When [variable] is restricted to [special case], [extra term] vanishes and our objective reduces exactly to [known method].`

**理論**〔Formally, 14 本、Intuitively, 11、Note that 22〕

- `Our analysis rests on the following assumptions: (A1) [name]: [statement]; (A2) [name]: [statement].`
- `Assumption [m] is mild: it holds, for instance, for [common model class].`
- `For intuition, consider [toy example]. [One-paragraph calculation]. We will return to this example in Section [n].`
- `The calculation below is only a heuristic meant to build intuition; the rigorous argument is given in Appendix [X].`
- `Theorem [n] ([plain-language claim]). Under Assumption [m], …`
- `In words, as long as [condition], [consequence].`
- `In this regime, [quantity] scales as [rate]; in plain terms, [interpretation].`
- `On its own, this result implies [A], but it does not yet characterize [B].`
- `This result does not imply [stronger claim]; rather, it explains why [observed behavior].`
- `[Lemma / Theorem k] has two practical consequences: (i) [...]; and (ii) [...].`
- `Setting [parameter] to [value] recovers [known result], so our analysis strictly generalizes [ref].`
- `The proof proceeds in three steps, each addressing one obstacle: [obstacle 1] (Section [a]), [obstacle 2] (Section [b]), and [obstacle 3] (Section [c]).`
- `All proofs are deferred to Appendix [X].`

## 5. 実験・分析

**問いと設定**

- `We organize our experiments around [k] questions: (RQ1) [...]? (RQ2) [...]? (RQ3) [...]?` → 各節の冒頭 `To address RQ[n], we …`
- `[Theorem / Analysis] further predicts that [quantity] should [direction] as [factor] changes. We test this by [controlled manipulation].`
- `**Set up of Figure [n].** To produce Figure [n], we [protocol].` → `**Comments on Figure [n].** As [variable] grows, [observation], indicating that [interpretation].`
- `**Hypothesis.** [Observation from Section x] suggests that [change] should [effect]. **Evaluation.** [Method] outperforms [baseline] on [k] of [n] [tasks] and underperforms on only [m].`

**結果の段落**〔outperform(s) 34 本、We show that 21、We observe that 20、We find that 16、Interestingly, 16、on par with / comparable to 14、consistently 15〕

- 主張の見出し：`**[Component] [verb] [comparison] in [setting].**` / `[k]. [Finding stated as a full sentence].`
- `Compared with [baseline], [method] reduces [metric] from [a] to [b], which suggests that [interpretation].`
- `With only [smaller resource], [method] matches [baseline] trained with [larger resource], i.e., a [x]% reduction in [resource].`
- `[Stronger closed systems] still lead, but the gap is narrowing: [ours] reaches [number] compared with [number].`（譲歩から入る結果の見出し）
- `Three observations stand out in Table [k]: (1) [...]; (2) [...]; (3) [...]. We discuss each in turn.`
- `The gain is largest on [subset], which is exactly where [mechanism] should matter most.`
- `For reference, a [trivial baseline] attains [value] on this metric, whereas [system] attains [value].`

**交絡・解釈・境界条件**

- `To isolate [factor], we [hold X fixed] and vary only [Y]; any remaining difference in [metric] must therefore come from [cause].`
- `Varying [knob] changes both [factor A] and [factor B]; to separate them, we [intervention] while keeping [B] fixed.`
- `To rule out that [gain] merely reflects [confound], we [check]; the fact that [observation] indicates [conclusion].`
- `In Table [x], we deliberately [break / remove] [component]; meaningful results appear only when [component] is correct.`
- `One hypothesis is that [H]. To test it, we [manipulation]; [result] is consistent with this explanation.`
- `[Result] appears to conflict with [expectation]: if [A], why does [B]? A closer look at [evidence] reveals that [explanation].`
- `Although these results may seem surprising, we verify in Appendix [X] that our implementation reproduces [reference results] under [original settings]; instead, the results indicate [alternative explanation].`
- `While [method] matches or improves [metric] in most settings, [condition] remains a case where [alternative] is preferable, because [mechanism].`
- `Unexpectedly, [observation]; we do not yet have an explanation and leave it for future investigation.`
- `Combining [A] and [B] gives no clear advantage over [B] alone, likely because [cause].`
- `This behavior matches the theoretical separation between Theorem [a] and Theorem [b].`

**ばらつき・資源**

- `Results are averaged over [N] seeds; error bars show ±1 standard deviation.`
- `All experiments run on [N] [GPU type]; a full training run takes about [time]. Further details are provided in Appendix [X].`
- `Increasing [factor] yields modest but consistent gains; beyond [value], results were indistinguishable, so we omit them.`

## 6. 結論・限界

**結論**〔We believe 19 本、We (have) presented / introduced / proposed 18、We hope 9〕

- `We {introduced | showed} [contribution]. By [key idea], [main result].`
- `We conclude by revisiting the questions raised in Section 1. Q1: [one-line answer]. Q2: [one-line answer].`
- `Overall, [model class] [behavior A] rather than [behavior B]; addressing [problem] will likely require [direction].`
- 展望：`We hope that [finding] will [encourage / enable] [future direction].`

**限界**（本文に置く。結論の中の run-in か独立の節）〔One limitation / A limitation 5 本、future work 36〕

- `**Limitations.** Our evaluation covers only [scope]; extending it to [case] would require [what].`
- `Although [method] [main achievement], it has limitations: first, [limitation]; second, because of [resource constraint], [scope we did not reach].`
- `[Method] incurs [cost] because [reason] (Appendix [x]). A natural remedy is to [direction].`
- `Our analysis assumes [assumption], which does not hold when [case]; relaxing it is an important direction.`
- `Since the training data of [evaluated systems] are not disclosed, overlap with [our data] cannot be excluded; the reported scores are best read as an upper bound on [capability].`
- 否定的な影響：`Like other [technology], [method] could be misused for [misuse]; [mitigation, e.g., gated release, providing defenses alongside attacks].`

## 7. D&B と Position

**D&B**

- `Existing [resources] either [deficit 1], [deficit 2], or [deficit 3]; [ours] provides [property A] together with [property B].`（比較表 Table 1 とセットで）
- `[Predecessor] made [capability] possible for the first time, but it [limitation] — a gap that now limits [downstream use].`
- `Each [item] was annotated independently by two [experts]; disagreements ([k]%) were resolved by [senior expert], and the residual error rate after [check] is below [x]%.`
- `[Resource] is released under [license] on [hosting site] for [research use]; for assets we may not redistribute, we provide [links / acquisition instructions].`
- `Substituting [model-generated input] with [reference input] raises [metric] by [amount], which isolates a [first gap]; the remaining distance to [expert level] reflects a [second gap].`
- `In [deployment setting], [error type] would translate into [concrete harm], which is why we report [metric] separately.`
- `We deliberately [design choice that looks like a limitation], because [reason]; [non-goal] is outside the scope of this benchmark.`

**Position**

- タイトル：`[Actor] Should [Action]` / `Position: [Claim stated as a sentence]` / `Stop [Practice]` / `[Claim]? [Subtitle]`
- 立場：`This position paper argues that [claim], and that [community / actor] should [concrete action].`（要旨と序論。序論では 1 文だけの段落にする型もある）
- 範囲：`Our aim is not to [plausible misreading]. We acknowledge that [legitimate need]. Rather, we argue that [precise claim].`
- 基準：`We assess [actors / options] against two criteria: [criterion A], [definition], and [criterion B], [definition].`
- 証拠：`Of the [N] [items] meeting [criterion], [quantifier] ([k]) [observed behavior], while only [m] [desired behavior].`
- 反対意見（Alternative Views）：`**[Opposing view stated as the opponents would put it].** [Fair statement in two sentences]. We agree that [concession]; however, [counterargument]. We respond with three points: first, …; second, …; finally, ….`
- 提言：`We call on [actor 1] to [concrete action], and on [actor 2] to [concrete action].`
- 締め：`[Group 1] should not claim — and [Group 2] should not assume — that [technique] alone achieves [broad goal].`

## 8. 接続の言い回し（文頭、論文単位の件数、60 本中）

| 文頭 | 論文数 | 主な役割 |
| --- | --- | --- |
| However, | 59 | 限界・対比 |
| While … / Although … / Despite … | 50 / 34 / 33 | 譲歩してから主張 |
| By … / Given … / With … | 46 / 38 / 36 | 手段・前提から入る |
| Specifically, | 45 | 具体化（多用しない） |
| Finally, / First, / Second, / Third, | 41 / 33 / 21 / 11 | 列挙 |
| In contrast, | 38 | 先行研究・条件との対比 |
| Furthermore, / Moreover, / Additionally, / In addition, | 37 / 34 / 33 / 15 | 追加 |
| For example, / For instance, | 37 / 28 | 例示 |
| Recent … | 34 | 文脈 |
| To address … | 31 | 課題 → 手段 |
| Therefore, / Thus, / Consequently, / As a result, / Hence, | 30 / 26 / 26 / 26 / 12 | 帰結 |
| Unlike … | 27 | 差分を先に |
| In this work, / In this paper, | 24 / 23 | 転回 |
| Notably, | 22 | 強調（使いすぎない） |
| Note that | 20 | 但し書き |
| Instead, / In particular, / Interestingly, / Inspired by | 18 / 17 / 16 / 16 | 退けて言い直す / 具体化 / 予想外の観察 / 系譜 |
| To this end, / Formally, / In practice, / Nevertheless, | 15 / 14 / 13 / 15 | 目的 → 手段 / 定義 / 実装上の扱い / 譲歩の後の主張 |
| Intuitively, / Concretely, | 7 / 7 | 直観 / 具体化 |
