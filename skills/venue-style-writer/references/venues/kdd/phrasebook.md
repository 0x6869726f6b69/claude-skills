# KDD フレーズ集：働き（move）ごとの型

ここにあるのは、多くの論文に共通する定型句と、精読した論文から **構造だけを抜き出して書き直した** 型。特定の論文の文ではない。`[...]` はスロット。〔N 本〕は 60 本中の論文の数。

## 目次

1. 引用と参照の書式
2. 要旨
3. 序論
4. 関連研究
5. 問題の定式化・手法・理論
6. 実験
7. 実運用（ADS）
8. 結論・限界・倫理
9. 付録への送り・AI の申告
10. 接続の言い回し（頻度表）

---

## 1. 引用と参照の書式

- 番号の引用：`\cite{a}` → [1]。束ねる：`\cite{a,b}` → [1, 2]〔番号 60 本〕。
- 手法名を主語に：`[Method]~\cite{a} [verb]` → [Method] [12] [verb] …（主流）
- 人名を主語に：`Smith et al.~\cite{a}` または `\citet{a}` → Smith et al. [12]〔17 本〕
- 番号だけを主語にしない（"[12] proposed"、"In [12]"）。
- 参照：Figure~\ref{}〔49 本〕、Table~\ref{}〔56 本〕、Section~\ref{}〔43 本〕、Eq.~(\ref{})〔20 本〕・Equation~(\ref{})〔17 本〕、Theorem~\ref{}〔16 本〕、Appendix~\ref{}。

## 2. 要旨

順序は「文脈 → However で gap → 提案 → 仕組み → 結果 →（匿名のコードの URL）」（精読 40/40）。

- `[Task] underpins [application A], [application B], and [application C], where [data property] is common rather than rare.`
- `However, existing [methods] [assume / handle] [aspect A] and [aspect B] separately, which [consequence] when [realistic condition].`
- `Moreover, [cost / error] grows with [scale variable], so that [method family] becomes impractical at [scale].`
- `To address these issues, we propose [Name], a [type of model] that [core mechanism] instead of [conventional mechanism].`
- `Specifically, [Name] [step 1], then [step 2]; [component] further [what it fixes].`
- （理論の保証を 1 文）`We prove that [Name] [guarantee] under [condition].`
- 結果（精度の手法は数値なしが多い。効率・データセット・ADS は数値を 1–2 個）：
  - `Experiments on [k] datasets, the largest with [scale], show that [Name] [effect], by up to [x]% over the strongest baseline.`
  - `[Name] reduces [cost metric] by up to [x]× without degrading [quality metric].`
- （ADS の締め）`[Name] has been deployed in [system] since [date], where a [duration] online A/B test showed [metric] [change].`
- （データセットの締め）`[Resource] is publicly available, together with [tools / leaderboard].`
- 投稿版では URL は匿名のリポジトリだけ：`Code is available at [anonymous URL].`

## 3. 序論

**文脈（P1）**
- `[Task] has become a standard component of [application], and [organization type] apply it to [scale] every [period].`
- `[Object] sits at the center of [pipeline], yet there is little principled guidance on how to [evaluate / choose] it.`

**既存の欠点と課題の数え方（P2）**〔"rely (heavily) on" 43 本、"fail(s) to" 39 本〕
- `Existing approaches fall into [k] families: [family 1], which [weakness 1]; [family 2], which [weakness 2]; and [family 3], which [weakness 3].`
- `[Method A] presumes [assumption 1] and [Method B] presumes [assumption 2]; neither holds when [real-world condition].`
- `Despite steady progress, two aspects remain largely unaddressed: (i) [aspect 1]; and (ii) [aspect 2].`
- `Existing [approaches] face two issues. The first is [issue 1]: [one-sentence mechanism]. The second is [issue 2]: [one-sentence mechanism].`

**gap の証拠（P3）**
- `In [our logs / dataset], [count] of [units] [behavior A], whereas [count] [behavior B], suggesting that [uniform assumption] does not hold.`
- `Our preliminary analysis on [dataset] shows that [x]% of [failure cases] stem from [component] (Figure 1).`
- `For instance, running [standard configuration] on [N rows / nodes] would cost about [amount], which [consequence].`
- `Because [operation] scales as [O(·)] in [size variable], prior work has been limited to [small setting], far below the [size] seen in practice.`
- `Surprisingly, replacing [component] with a stronger one [hurts] [metric] (Table 1). We trace this to [mechanism], which we call [name].`
- `This raises a central question: can we [goal] while preserving [property]?`（疑問文は採択論文に多い。受賞は平叙文で断定する）

**枠を変える（受賞論文の型）**
- `Unlike prior work that [assumption], we view [problem] as [new framing], in which [key property].`
- `We show that [new problem] can be cast as [well-known problem]; the latter is well studied, but its [online / dynamic / large-scale] variant is not.`
- `[Stronger notion] implies [weaker notion], but not conversely; [weaker notion] thus targets only [the inputs that arise in practice].`
- `[Notion] complements rather than replaces [existing practice]: it catches [what the practice misses].`
- `We move the objective from [old objective] alone to [old objective] and [new objective] jointly.`

**提案と課題の対応（P4）**〔"To address (this|these)" 43 本〕
- `To address these issues, we propose [Name], a [type] that [core idea], thereby [benefit 1] while [benefit 2].`
- `To address [challenge 1], [Name] [design 1]; to handle [challenge 2], it further [design 2].`
- `The core of [Name] is a simple principle: [expensive step] is done [offline / once], so that [online step] needs only [cheap operation].`
- `Our key observation is that [quantity A] is usually much smaller than [quantity B]; approximating [A] therefore loses less [information] than approximating [B].`

**貢献（P5）**〔"(Our|The) contributions are" 24 本、"summarized as follows" 12 本〕
- `Our contributions are summarized as follows:` → 箇条書き 3–4 項目。
  - `We formulate [problem], which [what it captures] (Section [k]).`
  - `We propose [Name], which [key property], and prove that [guarantee] (Section [k]).`
  - `We release [resource], covering [scope] with [scale] (Section [k]).`
  - 最後を実験で：`Experiments on [k] datasets with up to [scale] show that [Name] [effect with a number] (Section [k]).`（"Extensive experiments demonstrate the effectiveness" で済ませない）
- 貢献に節番号を添えると、査読者が検証の場所をすぐ見つけられる。

## 4. 関連研究

- `[Method family] [refs] [mechanism], which [advantage]; however, they assume [assumption] and therefore fail when [condition].`
- `[Method] [n] [does X]; in contrast, [Name] [difference].`〔"In contrast," 43 本〕
- `Unlike [prior line of work], which [limitation], our [component] [capability].`〔"Unlike" 37 本〕
- `The work closest to ours is [Method] [n], which [what it does]. [Name] differs from it in [k] respects: (1) [...]; (2) [...]; (3) [...].`
- `Since [methods] require [expensive procedure], we leave them outside the scope of this paper.`
- 関連研究を問題設定の一部にする（受賞の型）：`Limitations. Existing methods have two limitations. First, [...]. Second, [...]. These limitations motivate [Name].`

## 5. 問題の定式化・手法・理論

**定式化**〔Definition 20 本〕
- `Problem 1 ([Name of problem]). Given [input A], [input B], and [constraint], the task is to find [decision] that minimizes [cost] subject to [constraint].`
- `Table [n] summarizes the notation used throughout the paper.`

**手法**
- `Figure [n] gives an overview of [Name], which consists of [k] components: [component 1] (Section [x]), [component 2] (Section [y]), and [component 3] (Section [z]).`
- `Why is this task non-trivial? A natural approach is to [naive approach]; however, it recovers only [partial quantity] and ignores [missing dependence]. We include it as a baseline.`
- `A naive choice, [option A], causes [problem A]; the opposite, [option B], risks [problem B]. We therefore [middle-ground design].`
- `Our method has the following properties. (a) [Property]: [one-line reason]. (b) [Property]: [one-line reason]. (c) [Property]: [one-line reason].`
- `Following [prior studies] [n], we restrict attention to [condition], for two reasons: conceptually, [reason]; technically, [reason].`

**理論と計算量**〔"we prove / theorem" 29 本〕
- `Theorem [n] shows that [plain reading]. In practice, it implies that [practical guideline], without requiring [unrealistic condition].`（定理の直後に実務の含意を 1–2 文）
- `Interpretation. [Constant / parameter] can be set to [value] whenever [observable condition] holds, so the assumption is [mild / checkable].`
- `Theorems [i] and [j] show that [A] and [B] can distinguish different [structures], which justifies combining them in [Name].`
- `The overall time complexity is O([...]), dominated by [term], and it does not grow with [variable]. The preprocessing costs O([...]) and is performed once.`
- `Proofs are deferred to Appendix [X].`〔証明を付録へ 13 本〕

## 6. 実験

**問いと設定**〔RQ 14 本〕
- `We design experiments to answer the following questions. Q1 ([aspect]): [question]? Q2 ([aspect]): [question]? Q3 ([aspect]): [question]?`
- run-in の見出し：`Datasets.` `Baselines.` `Evaluation metrics.` `Implementation details.`
- `We compare against [k] baselines in [m] families: [family 1] ([methods]), [family 2] ([methods]), and [family 3] ([methods]).`
- 公平さ：`For a fair comparison, we use the official configurations of all baselines and change only [setting]; their numbers may therefore differ slightly from those originally reported.`
- `We keep [setting] fixed for all models, since varying it would confound [the effect being measured].`
- 再現性：`Each experiment is repeated [n] times with different random seeds, and we report the mean and standard deviation. All experiments run on [GPU/CPU model] with [memory].`
- 検定：`The improvement is statistically significant (two-sided t-test, p < [value]).`

**結果**〔"outperform(s)" 54 本〕
- `From Table [n], we make [k] observations: (i) [observation], suggesting [implication]; (ii) [observation], which indicates [implication].`
- `[Name] outperforms the strongest baseline, [baseline], on [k] of [m] datasets, by [x] on average.`
- `Removing [component] causes the largest drop in [metric] ([a] → [b]), identifying it as the main source of the gain.`
- `Performance first rises and then falls as [hyperparameter] grows, peaking at [value]: too small a value [effect], whereas too large a value [effect].`
- 直接の測定：`To verify that [claimed property] actually holds, we measure [diagnostic quantity] directly; [Name] reduces it from [a] to [b].`
- 交絡を外す：`To rule out that the gain merely comes from [confound], we [control experiment]; [Name] still outperforms [baselines], indicating that [actual cause].`
- 帰属：`A plausible explanation is [mechanism]. To test it, we measure [auxiliary statistic] and find that [result].`
- 言える範囲：`This does not necessarily mean that [stronger claim]; it does, however, suggest that [weaker claim].`

**負け・弱点**
- `On [dataset], [Name] trails [baseline], which benefits from [property of the data]; note that [baseline] relies on [extra resource].`
- `In a few cases (e.g., [instances]), [baseline] runs faster because [reason]; nevertheless, [Name] is faster on [count] of [total] instances.`
- `[Component] costs about [k]× more than [baseline]'s, yet the end-to-end [time] of [Name] is only [p]% of [baseline]'s.`
- `On [dataset], [component] brings no gain, which we attribute to [data property] being weak there.`

**効率**
- `Table [n] reports training time, inference time, and peak memory on [hardware]. [Name] [result] while [baseline] runs out of memory on [dataset].`
- `Although [phase A] is costly, it is amortized over [phase B], and the advantage grows with [quantity].`

## 7. 実運用（ADS）

- `[System] serves [scale: users / requests / devices] per [period]; [current model] has been in production since [date].`
- `We keep [existing component] and add [new component] to it, so that [benefit] without changing [serving path].`
- `We deployed [Name] in [scenario] and ran an online A/B test for [duration] on [p]% of traffic. Compared with the production model, [metric 1] improved by [x]% (p < [value]) and [metric 2] by [y]%.`
- 検定していない指標は数値だけ：`[Metric 3] decreased by [z]% (not tested for significance).`
- `The p99 latency per request increased from [a] ms to [b] ms, which is within the [budget] budget of [system].`
- 層別：`The gains hold across [segments: new and existing users / cities / platforms], ranging from [x]% to [y]%.`
- `Since [date], [Name] has been fully deployed in [system].`
- オフラインとオンラインの対応：`Offline [metric] is a reliable proxy for [upstream online metric], indicates the right direction for [mid-funnel metric], and should be read as a trend for [downstream metric].`
- 運用の選択：`We use [variant A] in production because [operational reason]; [variant B] is kept as a diagnostic tool, since [its weakness].`
- 機密：`For confidentiality, we report relative changes with respect to the production baseline.`

## 8. 結論・限界・倫理

- `We presented [Name] for [problem], which [defining condition]. By [mechanism 1] and [mechanism 2], [Name] [main result] on [scope].`〔"In this paper, we" は結論に 25 本〕
- 限界（受賞論文は本文に書く）：`This work has [k] limitations. First, [...]. Second, [...]. Finally, [...].`
- `Our analysis assumes [assumption]; it may fail when [condition], which we monitor by [practical procedure].`
- `The current [dataset] covers [scope] but not [missing scope]; we plan to extend it to [extension] to study [generalization].`
- `[Name] currently supports only [scope]; extending it to [broader scope] is left for future work.`〔future work 20 本〕
- 倫理とデータの使用（KDD が勧める。60 本中 0 本だったので、人・位置・医療のデータなら置く）：
  - `Ethical considerations. [Data] were collected under [terms of service / consent] and processed by [anonymization / aggregation], so that no individual can be identified. The study was approved by [internal review board / IRB]. [Who could be affected] and [how misuse is limited].`

## 9. 付録への送り・AI の申告

- `Due to space limits, [details] are deferred to Appendix [X].`
- `(see Appendix [X] for the full hyperparameter search space)`
- 投稿版のコード：`Code and data are available at [anonymous repository URL].`（著者が分かる URL は書かない。締め切りの後は足せない）
- 採択版の Acknowledgments（ACM の方針。文・図・コードを生成 AI に作らせたとき）：`We used [tool name and version] to [draft / edit] [which parts of the text]; all content was reviewed and revised by the authors, who take full responsibility for it.`

## 10. 接続の言い回し（文頭、論文単位の件数、60 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 60 | 転回。1 段落に 1 回まで |
| Specifically, / In particular, / Concretely, | 53 / 27 / 8 | 具体化。続けて使わない |
| By [doing] / Given [X] / With [X] | 48 / 47 / 39 | 手段・前提 |
| Moreover, / Additionally, / Furthermore, / In addition, | 45 / 41 / 40 / 27 | 追加。同じ語を続けない |
| Finally, / First, / Second, / Third, | 45 / 37 / 25 / 7 | 列挙 |
| While [X] / Although / Despite [X] | 45 / 38 / 37 | 譲歩 |
| Therefore, / Consequently, / Thus, / As a result, / Hence, | 44 / 31 / 29 / 24 / 16 | 帰結 |
| To address [X], / To this end, | 44 / 18 | 問題 → 対処 |
| In contrast, / Unlike [X] | 43 / 37 | 対比 |
| Recent [work] / Recently, | 39 / 21 | 文脈 |
| In this paper, / In this work, | 36 / 21 | 1 回だけ |
| Notably, | 27 | 強調。多用しない |
| Formally, / Intuitively, | 22 / 18 | 形式化 / 直観 |
| Overall, / In summary, | 21 / 14 | まとめ |
| Inspired by [X] | 19 | 着想（番号を名詞にしない："Inspired by [Method] [n], …"） |
| Meanwhile, / Nevertheless, / Instead, / In practice, | 15 / 12 / 10 / 8 | 並行 / 留保 / 代案 / 実務 |
