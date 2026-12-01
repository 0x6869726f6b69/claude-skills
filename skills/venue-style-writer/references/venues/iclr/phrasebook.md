# ICLR フレーズ集：働き（move）ごとの定型句と型

中身は 2 種類ある。

- ICLR 2025・2026 の最高評価論文 60 本の本文で数えた定型句（件数つき）。
- 精読した 40 本から構造だけを抜き出して、書き直したテンプレート。

**ここにあるのは、多くの論文に共通する定型句と、特定の論文の文ではない「型」だけ。** 論文の文を写さないこと。ICLR は、剽窃や捏造された内容を著者の責任とし、LLM の出力も例外ではない。

表記：

- `[...]` は埋めるスロット、`{A | B}` はどちらか 1 つ。
- 〔N 本〕は、その句を含む論文の数（60 本中。1 本で何度使っても 1 と数える）。
- 引用は natbib の著者・年で書く。`\citet{x}` → Smith et al. (2024) は主語に使い、`\citep{x}` → (Smith et al., 2024) はそれ以外に使う。括弧の引用を名詞にしない。

## 目次

1. 要旨
2. 序論
3. 関連研究
4. 手法・理論
5. 実験・分析
6. 結論・限界・本文の後ろの節
7. 接続の言い回し（頻度表）

---

## 1. 要旨

**S1–S2 文脈・限界・前提**

- `[Object]'s behavior is governed by [factor] that must be fixed at [stage]; when [condition] changes afterwards, adapting it requires [costly procedure].`
- `[Standard method] has become the default for [task], yet its derivation assumes [idealization] that rarely holds in practice.`
- `[Family A] ensures [property 1] but forgoes [property 2], whereas [family B] attains [property 2] at the expense of [property 1].`（両面のジレンマ）
- `Prior work evaluates [task] only in settings where [favorable condition] holds, which makes [subproblem] much easier than in [realistic setting].`
- `We argue that these difficulties stem from [root cause], in which [component] fails to balance [A] and [B].`（診断から入る。理論・診断型）
- `Although [phenomenon] is widely observed, it remains unclear {why | when | how} [it arises].`（分析・理解型）

**S3 転回**〔In this paper 35 本、In this work 28 本、we introduce 47 本、we propose 48 本（1 本あたり 1–2 回）〕

- `In this work, we show that [finding], which explains [observed behavior] and [second consequence].`
- `We introduce [Name], a [type of method] that [core mechanism] without requiring [costly ingredient].`
- `We identify [named failure mode] of [standard method] and prove that it persists even with [infinite data / exact optimization].`
- `We take a different view: [object] can be understood as [new lens], which turns [hard question] into [tractable question].`
- `The key observation is that [reformulation] reduces [hard problem] to [easier problem] that [existing tool] already solves.`

**S4–S6 発見・意義**

- `Our analysis reveals [k] consistent trends: (1) [finding 1]; (2) [finding 2]; and (3) [finding 3].`
- `Across [N] [models / tasks], [Name] {matches | improves on} [strongest baseline] at [k]× lower [cost].`（数値を入れるのは大規模の実証・手法の論文）
- `Surprisingly, [simple ingredient] alone suffices to [goal], provided that [condition].`
- `These results identify [principle] as a key consideration for [goal].`
- `Our findings suggest that [implication], and open a path toward [direction].`（大仰にしない）

## 2. 序論

**P1–P2 文脈と、標準手法の前提**

- `[Task] has become a central step in [pipeline]. Formally, given [inputs], the goal is to obtain [object] that [criterion].`
- `[Standard method] is now the default choice for [task], largely because [practical advantage]. Its derivation, however, relies on [assumption].`
- `Current approaches fall into two camps: [family A] preserves [strength A] at the cost of [weakness A], whereas [family B] attains [strength B] but suffers from [weakness B].`
- `Most [existing approaches] treat [object] as [simplified form], disregarding [structure]. Some works capture [part of the structure] through [technique] \citep{...}, but [full structure] remains underexplored.`
- `[Neighboring model family] is known to [limitation] \citep{...}. Given how closely [our object] mirrors it, a natural question is whether [our object] shares the same limitation.`

**P3 gap と問い**〔序論に疑問文 22 本、To address 28 本〕

- `Real [systems / data] rarely satisfy [assumption]. What happens to [guarantee] when it fails? How far does [method] drift from [ideal solution], and can the drift be corrected?`
- `These shortcomings lead to a single question: can we [desideratum 1] without giving up [desideratum 2]?`
- `The problem is hard for two reasons: [question 1]? and [question 2]? Accordingly, [component 1] must be [property], and [component 2] must tolerate [failure mode].`
- `This gap raises a natural question: {how | can} we [goal]?`
- `In this work, we ask: {how | when | why} [phenomenon], given that [constraint]?`（独立の行か斜体にする）
- `We hypothesize that [mechanism].`（問いの直後に 1 文で置く）

**P4 答え・鍵となる洞察**〔our key insight 6 本、key insight / core idea 10 本〕

- `To address this, we introduce [Name], which [core mechanism].`
- `We take inspiration from [well-understood domain], where [hand-designed operator] became [learnable component]. Analogously, we treat [operator] as the basic building block of [our domain].`
- `The main premise of this work is that [one-sentence claim].`（知見を 1 文の命題として独立に表示する）
- `This may appear [objection]; in fact, [resolution in one clause].`（反論を 1 文で先取りする）
- `We are not the first to [use technique]. What is new is a controlled comparison of [design axes], which yields the findings below.`（新規性を知見に置く）

**P5 結果の予告と貢献**〔contributions 45 本。箇条書きは 3 項目が中心〕

- `In summary, we (1) identify [limitation] of [standard approach] (Section [x]); (2) introduce [method] and prove that it [guarantee] (Section [y]); and (3) find that [main finding] across [range] (Section [z]).`
- `**[Bold noun-phrase label].** [One 20–30-word sentence stating what is now known.]`（貢献の箇条の各項目の型）
- `Our experiments reveal [k] consistent trends: (1) [A] does not by itself guarantee [B]; (2) scaling [X] helps more than upgrading [Y]; and (3) [spending more Z] improves [outcome].`
- `The resulting structure is strikingly simple, and we summarize it in Figure 1.`（価値づけてから図に送る）

## 3. 関連研究

- `**[Topic].** [Group of prior work] \citep{a, b, c} [what they do]. However, [what they leave open]. We instead [distinctive move].`
- `[Line of work] handles [aspect], but leaves [key aspect] unaddressed, which is central to [our goal].`
- `Our work relates broadly to [area] … It is more closely related to [sub-area] … It is most closely related to \citet{...}, which, however, [what it lacks].`（関連の度合いで段をつける）
- `The work closest to ours is \citet{x}, which shows [result] under [restrictive condition]. We establish [stronger statement] under [weaker condition].`
- `Unlike these approaches, which [assumption or limitation], our method [key difference].`
- `Like [related method], we exploit [shared idea]; unlike it, we do not require [extra component].`
- `Our work is complementary to [family]: we focus on [one axis, e.g., prevention], whereas they address [the other axis].`
- `Whereas prior work applies [operation] to achieve [goal A], we apply it to [goal B]; we are not aware of earlier work in this direction.`
- `We do not address [adjacent problem]; instead, we analyze [our object].`
- `A comprehensive review of [area] is given in Appendix [X].`（関連研究を付録に送るとき。最も近い 2–3 本との差は本文に残す）

## 4. 手法・理論

**節の冒頭**〔文頭の In this … 57 本、We first 23 本、Finally, we 34 本〕

- `In this section, we first [step 1], then [step 2], and finally [step 3].`
- `Our high-level strategy is to [plan in one clause].`
- `Due to space limits, we state only the setup needed here and leave the details to Appendix [X].`

**設計の理由**

- `To [goal], we [design].`
- `An obvious remedy is to [naive approach]; however, this [cost / failure]. We instead [design choice], which [benefit] because [reason].`
- `Rather than [obvious alternative], we adopt [choice], since [reason grounded in an observation].`
- `[Standard technique] is effective in [setting A] because [reason]; in [setting B], however, it can [failure mode], because [cause]. We therefore [design decision].`
- `[Naive definition] gives a misleading estimate of [quantity], because [nesting / overlap / confound]; consider the example in Figure [n]. Accordingly, we strengthen the definition as follows.`
- `We adopt [design choice]. This gives [benefit], at the cost of [price], which is acceptable because [reason].`
- `Concretely, [abstract statement] (e.g., [domain example]).`（抽象と具体の二層）

**仮定と直観**〔Intuitively, 16 本、Formally, 11 本〕

- `**Assumption [k] ([name]).** [Statement]. Intuitively, Assumption [k] says that [plain paraphrase].`
- `[Assumption] has been reported empirically by \citet{...}; we treat it as a plausible regime rather than a universal requirement, and our experiments (Figure [n]) show [consistent observation].`
- `To build intuition, consider two regimes. When [condition 1], [error term] is negligible and [simplification] holds; when [condition 2], [error term] dominates and [simplification] breaks down.`
- `Intuitively, if [limit condition], then [simple relation]. We now make this precise by [quantification].`

**定理の後**〔we prove / theorem 26 本、Proposition / Lemma 19 本〕

- `**Theorem [k] ([plain-language claim]).** [Statement].`
- `This theorem states that if [condition], then [plain consequence]; otherwise, [undesirable outcome] would follow.`
- `We defer the proof to Appendix [X] and highlight [k] implications. (1) [Quantity]: since [coefficient] is [sign / size], [behavior]. (2) …`
- `[Theorem k] establishes that [plain conclusion]; somewhat unexpectedly, an additional [term] appears, reflecting [intuition].`
- `When [special case], [our object] collapses to [known object], so our analysis recovers [known result] as a corollary.`〔特殊例として回収 18 本〕
- `For [step] to be reliable, we additionally need [second property]; Theorem [k] provides exactly this.`
- `**Proof sketch.** [2–4 sentences with the core construction]. The full proof is given in Appendix [X].`
- `This ideal rule cannot be applied in practice for two reasons: 1) [reason 1]; 2) [reason 2]. We therefore use [observable proxy] and bound its error in Proposition [k].`
- `Put simply, even a [small discrepancy] in [quantity A] can cause an arbitrarily large error in [quantity B], because [intuition].`

## 5. 実験・分析

**冒頭の問い・予測**〔hypothesis を述べる 24 本、we show that 23 本、we find that 18 本〕

- `Our experiments address two questions: (i) Does [inductive bias] make [model] better at [core capacity]? (ii) Does this advantage carry over to [realistic settings]?`
- `We design the experiments to test three predictions of the theory: (i) …, (ii) …, and (iii) ….`
- `If [observed structure] were an artifact of [confound], we would expect neither [prediction 1] nor [prediction 2]; we test both below.`
- `We organize the analysis around [N] questions, each tied to one claim: ([k]) Does [X] [Y]? (Proposition [n]) — [answer], as shown in [Table / Figure].`
- `[Synthetic task] isolates [capacity] from confounding factors, but has little practical value on its own. We therefore turn to [realistic task], which additionally requires [harder demand].`

**統制と公平性**

- `To isolate the effect of [component], we keep [framework, data, and other modules] fixed and change only [component]; all variants have roughly [N] parameters.`
- `Which of the two factors, [A] or [B], drives the gain? To separate them, we construct [variant] that keeps [A] but removes [B].`
- `As a control, we repeat the analysis after [operation that destroys the structure]; the effect disappears, indicating that [effect] relies on [structure].`
- `Because [method] consumes about [k]× the [resource] of [baseline], we give [baseline] a matched budget by [procedure] and report mean ± std over [n] runs.`
- `Note that [baseline] has access to [extra information], which makes this comparison conservative in favor of [baseline].`

**結果の語り**〔As shown 36 本、These results 22 本、This suggests 17 本、We observe 41 本〕

- `**[Present-tense claim about the result].** [Metric] rises from [a] to [b] when [condition] (Table [n]). This is likely because [mechanism].`（太字の主張文で段落を始める）
- `[Method] improves on the strongest [baseline type] at matched [budget]: [value] versus [baseline value] at [setting 1], and the gap widens to [delta] at [setting 2].`
- `[Variant] reaches [X] versus [Y] for ours on [benchmark], indicating that [interpretation].`
- `This is consistent with {Lemma | Hypothesis} [n], which predicts that [prediction].`
- `This trend matches the regime assumed in [Case / Assumption n], providing empirical support for that part of our analysis.`
- `To put this in perspective, [chance-level or reference comparison].`
- `A value of [upper bound] means [interpretation]; a value of [lower bound] means [interpretation].`

**不利な結果・境界条件**

- `The one exception is [setting], where [method] trails [baseline] by [margin]; we attribute this to [plausible cause], given [supporting fact].`
- `Gains are large on [task type A] and marginal on [task type B]. In [B], performance is limited by [other bottleneck], so [component] is not the deciding factor; it helps most when it is the bottleneck.`
- `Although [baseline] attains higher [secondary metric], it still underperforms on [primary metric], suggesting that [component] alone is insufficient.`
- `On [case], [baseline] scores higher on [metric]; its [diagnostic], however, reveals [problem], so the advantage does not reflect [desired property].`
- `The comparison on [secondary aspect] is less favorable: [honest negative result]. Plausible reasons include [reason 1] and [reason 2].`
- `This outcome is expected, because in [regime] both methods model [object] equally well.`
- `[Metric] improves up to [threshold] and saturates beyond it: too loose a [setting] causes [failure 1], whereas too strict a [setting] causes [failure 2].`
- `We hypothesize that this stems from [mechanism]; a closer examination is left to future work.`

## 6. 結論・限界・本文の後ろの節

**結論**〔We hope / believe 9 本、future work 18 本〕

- `We presented [method / finding], which [one-line result]. Our results show that [principle], and suggest that [implication] for [goal].`
- `Returning to the question posed in Section 1, [answer in one sentence].`
- `Several directions remain open: [direction 1], and [direction 2].`

**限界**（結論の中に run-in で 2–4 文）

- `**Limitations.** First, [method] captures [aspect] but not yet [missing aspect]; incorporating it could [benefit]. Second, [method] is limited to [case]; extending it to [case'] would widen its applicability.`
- `Our analysis relies on [asymptotic / idealized assumptions] and does not describe [full regime]; we view it as a starting point rather than a complete account.`
- `Our approach covers [included checks] but not [excluded checks], which usually require [manual or domain input]; our conclusions therefore apply only to [scope].`
- `We could not evaluate [scale / setting] because of [constraint]; whether [finding] carries over remains an open question.`

**Reproducibility Statement**（索引型。30–100 語）

- `The assumptions and proofs of all theoretical results are given in Section [x] and Appendix [A]. Experimental details, including hyperparameters and compute, are in Appendix [B]. [Datasets] are publicly available, and code is provided {in the supplementary material | at an anonymous link | upon acceptance}.`

**Ethics Statement**（必要なとき。50–60 語）

- `This work studies [property / method] and does not involve [human subjects / personal data]. We do not foresee direct negative societal impact; however, downstream use of [application] in [safety-critical domain] would require attention to [robustness / fairness].`

**LLM 利用の開示**（2026 年から、大きく関わった場合。付録でよい）

- `We used [LLM] to [draft / polish the text / check notation] {for Sections [x] | throughout}. All technical content, results and references were verified by the authors, who take full responsibility for the paper.`

## 7. 接続の言い回し（文頭、論文単位の件数、60 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 56 | 転回。1 段落に 1 回まで |
| Finally, | 45 | 列挙の締め |
| By [doing] | 44 | 手段 → 結果 |
| Specifically, | 40 | 具体化。多用しない（p90 で 0.9 / 1,000 語） |
| Given [X] | 39 | 前提の導入 |
| While [X] | 38 | 譲歩 |
| Additionally, / Furthermore, / Moreover, | 32 / 30 / 30 | 追加。同じ語を続けない |
| In contrast, | 30 | 対比（関連研究の締めに多い） |
| Despite [X] | 29 | 譲歩 |
| To address [X], | 28 | 問題 → 対処（*To this end,* の 8 本より多い） |
| First, / Second, / Third, | 27 / 20 / 6 | 列挙 |
| Notably, / In particular, | 25 / 25 | 強調・特定 |
| Although | 24 | 譲歩 |
| Thus, / Therefore, / Consequently, / Hence, | 23 / 22 / 17 / 9 | 帰結 |
| Unlike [X] | 22 | 差分 |
| Intuitively, | 16 | 定理の前の直観 |
| In practice, | 16 | 理論から実装へ |
| Nevertheless, | 15 | 譲歩の後の主張 |
| Overall, / As a result, | 14 / 14 | まとめ |
| Inspired by [X] | 11 | 類推による洞察 |
| Formally, | 11 | 直観 → 形式化 |
| Importantly, / Interestingly, / Surprisingly, | 9 / 8 / 5 | 強調。1 本に 1–2 回まで |
| Concretely, | 7 | 抽象 → 具体 |
