# ICML フレーズ集：働き（move）ごとの定型句と型

ICML 2025・2026 の最高評価論文 80 本の本文で数えた定型句と、精読した 40 本から構造だけを抜き出して書き直したテンプレート。

**ここにあるのは、多くの論文で共通に使われる定型句（件数つき）と、特定の論文の文ではない「型」だけ。** 論文の文を写さないこと（生成 AI の使用は認められているが、剽窃とみなされうる内容の責任は著者にある）。

表記：`[...]` は埋めるスロット、`{A | B}` はどちらか。〔N 本〕は、その句を含む論文の数（80 本中。1 本で何度使っても 1）。引用は `\citep` → (Author et al., 2024)、`\citet` → Author et al. (2024)。

## 目次

1. 要旨
2. 序論
3. 関連研究
4. 手法・理論
5. 実験
6. 結論・限界・Impact Statement
7. Position 論文
8. 接続の言い回し（頻度表）

---

## 1. 要旨

**S1–S2 文脈と gap**

- `[Approach family] is widely used for [goal], but [specific obstacle] makes [desired property] hard to obtain in [setting].`
- `[Technique] has become central to [task], yet it remains unclear {how | when | why} [missing understanding].`（理論・分析の論文の gap）〔it is unclear whether / how 5 本〕
- `Prior work on [problem] has followed one of two directions: [A] or [B]. However, [shared blind spot], which may limit [outcome].`
- `Yet existing [analyses | methods] either [restrictive assumption A] or [restrictive setting B].`

**S3 転回**

- `In this work, we {show | prove | analyze} [claim / goal] without [assumption or overhead that prior work requires].`〔In this work, we 30 本、In this paper, we 30 本〕
- `We trace this failure to [N] causes: [cause 1], which [effect 1], and [cause 2], which [effect 2].`
- `Rather than adding [kind of complexity], we show that [minimal change] alone is enough to [outcome].`
- `On the [A] side, we {prove | show} that [finding]. On the [B] side, we show that [remedy] [improves outcome], [scope condition].`
- `We first [characterize object 1], showing that [property]. Building on this, we [derive object 2]. Finally, we introduce [Name], a practical [algorithm] that [targets goal] while retaining [guarantee].`

**S4–S6 結果・範囲・意義**

- `Experiments on [settings] show that [Name] [improves metric] over [baselines], particularly when [condition under which the gain is expected].`
- `[Name] approaches — and in some regimes surpasses — [strongest reference], while preserving [property].`
- `[Name] reduces [cost] by up to [x]× without [loss in quality] in [setting].`
- `{These findings highlight | Overall, our results clarify} [general lesson].`
- 避けたい形：`We propose a novel [two-stage] strategy that achieves state-of-the-art performance. Code is available at https://….`（`style.md` 1.1）

## 2. 序論

**P1 文脈**

- `[X] has emerged as [a central tool / the dominant approach] for [task] ([cite]; [cite]).`〔"has emerged as" は序論の冒頭の句で 6 本〕
- `[Method family] has become a standard tool for [task], with uses ranging from [application A] to [application B].`
- `A common way to understand [phenomenon] is through [perspective]. While this view offers intuition, it does not provide [formal property].`

**P2–P3 前提と gap**

- `These approaches differ in [implementation detail] but rest on a shared premise: [premise]. This premise does not hold for [case of interest].`
- `Existing [methods] assume [assumption], an assumption that rarely holds when [condition]; as a result, [consequence].`〔rely (heavily) on 47 本、fail(s) to 35 本〕
- `Two lines of work address this issue. One keeps [X] and changes [Y]; the other replaces [X] with [Z]. [Representative] was built for [purpose], at the cost of [trade-off].`
- `Despite its success in [field A], [paradigm] has received little attention in [field B]. We identify two reasons. (i) [reason 1]. (ii) [reason 2].`
- `What sets [our setting] apart from [standard setting] is that [key ingredient] is unavailable; we only have access to [weaker signal].`
- `To give a sense of scale: if [concrete scenario], then roughly [x]% of [resource] is [wasted / idle].`
- `In [neighboring setting], [property] reliably improves [metric]; in [our setting], however, the same [property] [fails / reverses].`
- `This leads to the central question of this paper: *Can [minimal intervention] [achieve goal] without [known failure]?*`
- `However, key questions remain open: Can [model] [capability] when [condition]? Which factors determine [outcome]?`

**P4 答え**

- `In this work, we {extend [framework] to [new setting] | show that …}, a problem we refer to as [name].`
- `Our key insight is that [property] lets [system] [avoid / exploit] [difficulty].`〔key insight / idea / observation 10 本〕
- `We argue that progress in [field] requires not [stronger single component], but [reframed goal].`〔we argue that 13 本〕
- `While [result so far] may look discouraging for [approach], we show that [lightweight change] suffices to [positive outcome].`
- `As a result, [Name] avoids both [limitation 1] and [limitation 2], thereby addressing the two obstacles identified above.`
- `We resolve this for [restricted class]: [one-clause statement of the result].`（直後に 6–10 語の短い文で性質を 1 つ足す）

**貢献**〔(Our|The) (main) contributions are 21 本、summarized as follows 13 本、In summary 9 本、threefold 5 本〕

- `Our main contributions are as follows:` / `Our contributions are threefold:`
- 太字ラベルの段落：`**[Noun phrase naming the contribution].** We {formulate | derive | prove} [content] (Theorem [k] / Section [k]), showing that [consequence].`
- 種類のラベル：`**Theoretical:** We prove … **Algorithmic:** We propose … **Empirical:** We show …`
- 項目：`We identify [missing requirement] as the main obstacle to [goal].` / `We formalize [protocol / criterion] so that [comparisons] reflect [comparable conditions].` / `Experiments on [N] benchmarks show that [Name] [scoped claim].`
- 分析型：`Our study departs from prior work in [N] ways: (1) …; (2) …; (3) ….` / `Key findings include: (1) …; (2) …; (3) ….`

## 3. 関連研究

- `We group prior work by [axis that defines our setting]: [category 1], [category 2], and [category 3].`
- `[Category] methods [mechanism] (e.g., [Name] ([Author], [year])). These methods still [shared limitation].`
- `These [methods] [share property P]. None of them addresses [Q], which is the focus of this work.`
- `[Closest work] and ours both [shared idea], but differ in [n] respects: [difference 1]; [difference 2]; and [difference 3].`〔In contrast, 63 本、Unlike 34 本〕
- `Our setting differs in that [key structural difference], which lets us [characterize what prior settings could not].`
- `These techniques are orthogonal to ours and could be combined with [Name] to further [benefit].`
- `Outside the scope of this paper are [adjacent line of work], which [how its setup differs].`
- `We defer an extended discussion of related work to Appendix A.`

## 4. 手法・理論

**冒頭・設計**

- `In this section, we [first …, then …] (Section [k.1]–[k.3]).`〔手法の節の冒頭の句で最多。"in this section, we" 17 本〕
- `We begin from [k] requirements that any [system] for [goal] should meet: • [Requirement 1], so that …. • [Requirement 2], so that …. The first points to [design 1]; the second rules out [alternative] and points to [design 2].`
- `To expose this gap, we first train a naive variant, [Name], that [does the obvious thing]. As Table [n] shows, [metric A] improves ([a] → [b]), but [metric B] degrades because [mechanism].`
- `Although [component] is [benefit], it still incurs [cost]. We therefore add [second component], which [removes the cost].`
- `The rationale for [design step] is to [goal]; because [mechanism], [component] can [benefit] without [cost].`
- `The idea is simple: just as [familiar object] has [property], [new object] has [analogous property].`

**理論**

- 直観：`For intuition, consider [concrete instance]. [Why it looks hard / easy]. We now make this precise.` / `Informally, [plain-language claim]. Theorem [k] makes this precise under Assumptions [names].`〔Intuitively, 18 本、Formally, 20 本〕
- 仮定：`Our key assumptions, stated formally and justified in Section [k], are [A], [B], and [C]; notably, none of them requires [stronger assumption used before].` / `[Assumption] may appear restrictive. However, [reason 1]; moreover, [reason 2].`
- 主張：`We now state our main result.` → `In words, Theorem [k] says that [plain reading]; in particular, [practical consequence].`
- 範囲：`Theorem [k] guarantees [property] but not [stronger property]; [what would be needed] is discussed in Remark [m].` / `We stress that it gives sufficient conditions only; it does not characterize [what remains open].`
- 証明：`All proofs are deferred to Appendix [X]. The argument follows [prior strategy], except that [new ingredient] is required because [reason].` / `(proof in Appendix [A.2])`
- 回収：`Setting [parameter] to [value 1] recovers [prior method A], and setting it to [value 2] recovers [prior method B]; values in between give [new estimator].`
- 新規性の説明：`Results of this kind were not pursued in [prior setting] because [missing ingredient], whereas in [our setting] [that ingredient is available].`
- 最小の反例：`Without [design element], [guarantee] already fails in the simplest case, [minimal counterexample]; we therefore include [design element].`
- 理想化のずれ：`We adopt [idealized assumption] only to obtain a closed form for [object]. In practice, we pair [policy] with [weaker, realistic condition], and Section [k] shows that the benefit persists.`
- 役割の限定：`Because [estimation caveat] with finite data, we view this result as a motivation rather than a guarantee.`
- 実際とのずれ：`In practice, [quantity] stays away from [extreme predicted by theory] for [N] reasons: …. Even so, [observed trends] agree qualitatively with Theorem [k].`

## 5. 実験

**枠組み**

- `We design the experiments to answer [N] questions. (RQ1) [Does X improve Y under Z?] (RQ2) [How does X behave when W shifts?] (RQ3) [Which component accounts for the gain?]`
- `We first check [method] in a setting where the answer is known: [ground truth]. As expected, [method] recovers [expected structure].`
- 太字の run-in：`**Experimental setup.**` `**Baselines.**`〔11 本〕`**Results.**`〔8 本〕`**Datasets.**` `**Evaluation.**`
- `For a fair comparison, all methods share [backbone / settings] and are run with [n] seeds; we reuse the settings of [prior work] without modification.`

**結果の語り**

- `**[Baseline family] [helps only on / fails on] [condition].** [Metric change with number]. We attribute this to [mechanism].`（主張を見出しの文にする）
- `[Name] is strongest when [regime A], whereas its advantage narrows when [regime B]; we attribute this to [cause].`
- `Under [mild regime], [method] and [baseline] behave almost identically, which is expected because [reason]. The picture changes under [harsh regime]: ….`
- `No baseline stays within the top [k] on every one of the [m] metrics; [ours] does. [Competitor] leads on [metric] because it [side effect].`
- `Note that [baseline B] is considerably stronger than [baseline A], because it receives [extra information]. [Ours] nevertheless [matches / outperforms] it.`
- `[Ours] adds [x]% [training time / memory] over [baseline] ([a] vs. [b]), because [reason].`
- `This behavior is consistent with the analysis in Section [k]: [one-sentence mechanism].`
- `Our best result uses [protocol with stronger information] and should be read as [scoped claim], not as [broader claim].`

**仮説と交絡**

- `To test the hypothesis that [mechanism], we [freeze / permute / remove] [component]. If the hypothesis were false, [expected outcome]; instead, [observed outcome].`〔we hypothesize that 7 本〕
- `**Q[k]: Is [effect] simply a consequence of [confound]?** After controlling for [confound] with [procedure], [effect] remains [statistic].`
- `One might worry that [potential artifact] affects [result]. We therefore [targeted check] and find [no clear effect / effect of size X].`
- `Since [existing intervention] is known to restore [property], we use it as a probe: it should help [model] only if [property] is still the bottleneck.`
- `**Finding [n]:** [Factor] [improves / limits] [outcome]. However, [qualifier].`
- ばらつき：`Results are averaged over [n] seeds; error bars show ±1 standard deviation.`

## 6. 結論・限界・Impact Statement

- `In this {paper | work}, we {introduced | showed} [contribution]. By [key idea], [main result].`〔We (have) presented / introduced / proposed 30 本〕
- 理論から実務へ：`In practice, use [A] when [condition] and [B] when [other condition].`
- 限界：`[Method] has [N] limitations. First, it requires [manual choice], which [consequence]. Second, [guarantee] holds only when [condition].`
- 限界の種類分け：`A second limitation, distinct from [first], concerns [issue]. It stems from [property of the data or setting] rather than from our method: any [class of methods] faces the same issue.`
- 展望：`We hope that [finding] will [encourage / enable] [future direction].`〔We hope 16 本、We believe 17 本〕
- Impact Statement（基礎研究、既定の 2 文）：`This paper presents work whose goal is to advance the field of Machine Learning. There are many potential societal consequences of our work, none which we feel must be specifically highlighted here.`（ICML のスタイルファイルが示す文。80 本中 35 本がそのまま使う）
- Impact Statement（応用・データ・悪用されうる手法）：`[Benefit and who gains]. At the same time, [method] could be misused for [misuse]; we [mitigation such as data licensing or withheld weights], and we note that [comparison with what existing tools already allow].`

## 7. Position 論文

- タイトル：`Position: [Community / Practice] {Must | Should} [Action]` / `Position: [Claim stated as a sentence]`
- 主張の宣言：`This position paper argues that [community / practice] [does X], which [consequence]. We [analyze evidence] and close by calling on [audience] to [actions].` / 序論の終わりで `We advocate for the following position: [same claim].`
- 範囲の限定：`We do not argue for [extreme reading]; rather, we contend that [narrow, defensible claim].`
- 反対意見（Alternative Views）：`**[Opposing claim stated as a full sentence].** [Strongest version of the argument, with evidence]. However, this view [conflates / overlooks] [distinction], because [mechanism].`
- 譲歩：`We acknowledge that [concession about uncertain payoff]. Even so, [reason to act now].`
- 原則のラベル：`We distill [N] principles (P1–P[N]) …` → 事例の各手順に `(P1, P2)` と付ける。

## 8. 接続の言い回し（文頭、論文単位の件数、80 本中）

| 文頭 | 論文数 | 主な役割 |
| --- | --- | --- |
| However, | 79 | 限界・対比 |
| By … / Given … / With … | 69 / 54 / 46 | 手段・前提から入る |
| While … / Although … / Despite … | 64 / 44 / 42 | 譲歩してから主張 |
| In contrast, | 63 | 先行研究・基準手法との対比 |
| Finally, / First, / Second, | 56 / 42 / 28 | 列挙 |
| Specifically, | 53 | 具体化（多用しない） |
| Moreover, / Furthermore, / Additionally, | 46 / 46 / 36 | 追加 |
| Therefore, / Thus, / Consequently, / As a result, | 41 / 38 / 36 / 27 | 帰結 |
| Notably, | 39 | 強調（使いすぎない） |
| To address … | 32 | 課題 → 手段 |
| Unlike … | 32 | 差分を先に |
| In particular, / In practice, | 31 / 25 | 具体化 / 実装上の扱い |
| Overall, / Instead, / Importantly, | 24 / 23 / 20 | まとめ / 退けて言い直す / 要点 |
| To this end, / Formally, / Intuitively, | 20 / 19 / 16 | 目的 → 手段 / 定義 / 直観 |
