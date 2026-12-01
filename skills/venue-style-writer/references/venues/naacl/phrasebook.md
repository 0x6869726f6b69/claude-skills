# NAACL フレーズ集：働き（move）ごとの定型句と型

中身は 2 種類。

- NAACL 2024・2025 の受賞論文 35 本の本文で数えた定型句（件数つき）。
- 精読した 35 本から、構造だけを抜き出して書き直したテンプレート。

**ここにあるのは、多くの論文に共通する定型句と、特定の論文の文ではない「型」だけ。** 論文の文を写さないこと。ACL の出版倫理の規定では、他の論文との文章の再利用は全体の 10% までで、剽窃は不採択・取り消しの対象になる。

表記：

- `[...]` は埋めるスロット、`{A | B}` はどちらか。
- 〔N 本〕は、その句を含む論文の数（35 本中。1 本で何度使っても 1 と数える）。
- 引用は natbib の著者・年。主語にするときは `\citet{x}`、括弧は `\citep{x}`、括弧の中に並べるときは `\citealp{x}`。参照は Figure / Table / Section（略さない）。

## 目次

1. 要旨
2. 序論
3. 関連研究
4. 手法・データ・人の参加
5. 実験・分析
6. 結論・Limitations・倫理
7. 接続の言い回し（頻度表）

---

## 1. 要旨

**S1–S2 文脈・gap**

- `[Capability or property] is essential for [goal], yet current evaluations of it mostly examine [narrow criterion].`
- `[Task] is inherently subjective and depends on [contextual factor]. Yet existing [resources] rarely account for [dimension of diversity].`
- `Despite [the broad adoption / strong performance] of [system class], [it] still [fails at X], which [creates risk Y].`
- `[Subfield] has remained peripheral to [mainstream field], despite [earlier calls].`

**S3 問い**（疑問文を 2–3 文目に置き、次の文で受ける）

- `However, evaluating [object] should also consider [overlooked factor]: [the plain question a user would ask]?`
- `How well do current [model class] handle [nuance]? To find out, we build [resource] with [property A] and [property B].`

**S4–S6 提案・作り方**〔we present 23 本、we introduce 18 本、we propose 16 本〕

- `We introduce [Name], a [resource / measure] that [does X] at the level of [unit], complementing [existing evaluation].`
- `Drawing on [findings from another field] that highlight [principle], we introduce [Name], which [operationalizes it as …].`
- `Through [N] [studies / experiments] with [N participants / models] across [N languages], we investigate [K] factors that shape [outcome].`

**S7–S8 発見・含意**〔These findings 12 本、Our findings 11 本〕

- `We find that [intervention] does improve [outcome]; the gain is limited, however, to [condition].`（肯定を条件で縛る）
- `[Models] still struggle with [X], {leaving much room for improvement | particularly when [condition]}.`
- `Our findings indicate that [standard metric] by itself cannot tell us [goal], highlighting the need to account for [overlooked factor].`
- `These results underscore the importance of [practice] when [deploying / evaluating] [systems] for [population].`
- `We will release [resource] under [license].`（投稿版はリンクを書かない）

最高評価の要旨で少ない形（`style.md` 1.1）：*novel*、*we propose*、*enhance*、*strategy*、*extensive experiments*、*framework*、*utilize*、文頭の *Specifically,*、検定の無い *significantly*。

## 2. 序論

**P1 課題・現象**

- `[Task] refers to [definition], where [key requirement] is essential.`
- `[Task] has become central to [application A] and [application B] [\citep]. Yet [process] still takes [concrete cost] for [typical setting].`
- `[Technique], or [plain-language gloss], has been used for [application 1], [application 2], and [application 3] \citep{…}.`

**P2 既存の限界・gap の列挙**〔However, 35 本、While 30 本、Furthermore, 25 本、Despite 16 本〕

- `However, existing [resources / evaluations] [limitation 1]. Furthermore, [limitation 2]. Consequently, [consequence].`
- `We identify [k] gaps in existing work on [topic]: (1) [gap]; (2) [gap]; (3) [gap]. [Gap 2] is concerning because [consequence for people].`
- `Existing [frameworks] tend to be [too coarse] \citep{…}, [merge several aspects into one] \citep{…}, or [incomplete] \citep{…}.`
- `Most [resources] treat [unit] as [assumption] (e.g., one language as one culture). This assumption breaks down when [counter-case].`
- `[Prior work] \citep{…} took a first step by [contribution]. It nonetheless leaves two gaps: (1) [scope limit]; (2) [scope limit].`

**P3 自前の証拠**

- `To examine this issue, we surveyed [N] [items] from [sources] and found that only [p%] [satisfy property]; among those that do, [q%] [exhibit problem].`
- `In a preliminary study of [N] [items], we find that [P%] [show the failure].`
- `Following [prior work], we ran a pilot study on [task] (Figure 1) and, surprisingly, found that [simple baseline] outperforms [prior method].`
- `Consider three [items]: one that is [ambiguous], one that is [hard but well-formed], and one that is [easy]. [Naive measure] cannot separate the first two, whereas [our measure] can, because [reason].`

**P4 問い・提案**〔In this paper, 16 本、In this work, 14 本、To address 14 本〕

- `[Motivating clause: Given that / As / If …], how does [manipulated factor] affect [outcome] (RQ1)?`
- `This [relationship] raises three questions: (i) [Q1]? (ii) [Q2]? (iii) [Q3]?`
- `[Field] has begun to answer these questions for [humans]; for [models], they remain open \citep{…}.`
- `Broadly, prior work explains [phenomenon] in one of two ways: [hypothesis 1] or [hypothesis 2]. We instead argue that [phenomenon] lies on a continuum between the two, and that [factors] shift where it falls.`
- `In this paper, we take a first step toward [long-term goal] by [first stage]; [later stages] are left for future work.`
- `Following prior work \citep{…}, we use [observable proxy] as a stand-in for [construct]. We recognize that this proxy cannot capture [complexity]; it nonetheless provides a tractable starting point for [goal].`（代理変数の先回りの譲歩）

**P5 発見の予告・貢献**〔contributions 22 本、In summary, 4 本〕

- `In Section [n], we find that [finding]. Section [m] shows that [finding], and Section [k] [finding].`（道しるべに発見を埋め込む）
- `Our main contributions are as follows. (1) We introduce and release [resource]. (2) [Finding as a noun phrase]: [one-sentence evidence with a number]. (3) [Finding].`
- `We summarize our findings and recommendations for [audience] below. **[Factor] (Section [n]).** [Finding]. [Audience] should [recommendation].`

## 3. 関連研究

- `**[Topic].** [Category] studies \citep{…} have [done X]. [Method A] \citep{…} [does Y], whereas [Method B] \citep{…} [does Z]. None of them, however, [addresses the issue].`
- `Closest to our work, \citet{x} [did Y]. Our work differs in that it [Z].`
- `Despite recent efforts to [incorporate X], there is no [shared / unified Y]. For example, \citet{a} evaluate [a] and [b], whereas \citet{b} focus on [c].`
- `[Resource] \citep{x} [does X]. Unlike our setting, it [differs in Y]; in contrast, [ours] [Z].`
- `In concurrent work, \citet{x} also examine [related idea]; their approach differs from ours in that [difference].`
- `While valuable, these [resources] lack [property], which limits [use].`
- `This dimension corresponds to [term A] in \citet{a} and to [term B] in \citet{b}.`（分類を先行研究の用語に対応させる）

## 4. 手法・データ・人の参加

**他分野の枠組みの操作化**

- `[Principle] \citep{…}: [the agent] should [behavior]. In [our task], this is realized when [observable criterion].`
- `To capture [construct], we adopt [framework] from [field], which models [interaction between A and B] and reveals [information] that [naive measure] cannot.`
- `Ideally, a [property]-aware model should [behavior] for every [group]; a gap across [groups] would instead indicate [bias].`（規範の物差しを先に）

**データ・選考**

- `Our selection criteria were: (a) required: [...]; (b) required: [...]; (c) preferred: [...], to [preserve property].`
- `Collecting [data type] is difficult because it requires [scarce expertise], and naturally occurring [items] are hard to obtain.`
- `We chose [task / testbed] for [three] reasons. First, [...]. Second, [...]. Finally, [...].`

**人の参加**（本文：人数・属性・手順・一致度）

- `We recruited [N] [native speakers of X / experts] from [pool], each with [qualification]. Each [item] was rated by [k] annotators.`
- `Inter-annotator agreement was [Krippendorff's α / Cohen's κ] = [value] for [dimension], comparable to that reported for [related task] \citep{…}.`
- `[Annotator A] labeled all [items]; [annotator B] independently labeled a random subset of [N], yielding [statistic] = [value].`

**手法の部品**

- `Through [theoretical analysis] and [empirical investigation], we identify [N] factors behind [failure]: (1) [...], (2) [...], and (3) [...].`
- `[Component] addresses [Factor k] by [mechanism].`
- `Fixing [issue 1] alone, however, exposes a second problem: [issue 2].`
- `Throughout, we use [construct] to mean only [operationalization], following prior work \citep{…}.`（脚注で用語の範囲を定義）

## 5. 実験・分析

**判定役の検証**

- `To validate [automatic judge], [N] [annotators] labeled a random sample of [N] [items], stratified by [condition]. [Judge] agreed most with humans ([statistic] = [value]), whereas [baselines] did not. We therefore rely only on [judge] in what follows.`
- `We use [judge model] as an evaluator because (i) it was trained for evaluation, (ii) it correlates with human judgments in prior work, and (iii) it is not from any model family under evaluation.`
- `For [language], however, [judge] correlates only weakly with human ratings ([statistic] = [value] vs. [value] for [other language]); our conclusions for [language] therefore rest on human judgments alone.`

**発見の見出しと語り**〔we observe 28 本、we find（文頭）17 本、This suggests 12 本〕

- `**[Subject] [does / does not] [effect] [qualifier].** [Table / Figure] shows that [number-backed observation]. This suggests that [interpretation].`
- `RQ[k]: Does [method] [improve on baseline]? [One-sentence answer], [number] vs. [number].`
- `[Finding stated as a full sentence]. [Specific number]. [One-clause caveat.]`
- `In [M] of [N] combinations of [factors], [pattern] holds, and the gap is statistically significant in [K] of them ([test], p < [value]).`
- `These scores may look low, but [human reference / qualitative inspection] shows [adequate quality]; most mismatches come from [sources], for example [concrete case].`

**代わりの説明・予測・仮説**

- `To rule out that [observed difference] arises from [alternative cause], we [build a control: random groups / matched baseline / restricted subset] and compare [statistic] against it.`
- `If [variant A] outperforms [baseline], we can infer that [effect arises at stage X]; if [variant B] performs on par, [the effect arises at stage Y].`
- `To separate [factor A] from [factor B], we hold [A] fixed while varying [B], and vice versa.`
- `We hypothesized that [prediction]. Contrary to this expectation, [observation].`
- `One possible explanation is that [mechanism]. To test this, we [follow-up experiment], and find that [result].`（ヘッジから検証へ）
- `We conjecture that [explanation], since [supporting property of the data].`
- `[Pattern] likely reflects either [cause A] or [cause B]. While isolating the exact cause is difficult, [our measure] still quantifies [what matters].`

**まとめ**

- `Summary: [finding 1]. [finding 2]. Relying on [method] alone may lead to [wrong conclusion].`
- `This mirrors [field] findings that [human phenomenon] \citep{…}; unlike humans, however, [models] [deviate].`

## 6. 結論・Limitations・倫理

**結論**〔We hope 9 本〕

- `We presented [Name], [one-line description], and found that [main finding]. [Implication for practice].`
- `As [systems / their uses] evolve, our evaluation of [property] has to evolve with them.`
- `While prior work offers two routes to [goal], [A] or [B], our results point to a third: [C].`

**Limitations**（結論の後・参考文献の前に `\section*{Limitations}`。150–250 語、新しい結果なし）

- `Our study covers only [one language variety / English / N languages]. Although we expect [finding] to extend to [broader set] because [reason], [exception type] may require separate testing.`
- `**[Limitation heading].** [Resource] covers only [scope] because [reason]. To partly offset this, we release [additional artifact]; how [models] behave beyond [scope] remains open.`
- `In terms of [axis], [limitation]; as a result, [what the study cannot show], and our estimates may [overstate / understate] [quantity].`（影響の向き）
- `We assume that [improvement] would [effect], but we did not test this; doing so would require [experiment].`
- `This experiment is exploratory; we do not treat [proxy] as ground truth.`

**倫理**（`\section*{Ethical Considerations}`。人のデータ・文化・社会的な属性を扱うなら置く）

- `[Participants] were recruited via [platform] under [eligibility criteria] and paid [rate] per hour, above [reference wage]. The protocol was approved by [ethics board], and all participants gave informed consent{ after a content warning}.`
- `[Contributors] consented to [use and release] of [data], which we distribute under [license] for research use only.`
- `Because releasing [sensitive data] carries a risk of [misuse], we [anonymize / set terms of use].`
- `We used [AI assistant] to [polish the wording of / draft parts of] this paper; all content was checked by the authors.`（採択版の Acknowledgements にも詳細を書く）

## 7. 接続の言い回し（文頭、論文単位の件数、35 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 35 | 転回。1 段落に 1 回まで |
| While [X] | 30 | 譲歩・対比 |
| Finally, | 26 | 列挙の締め |
| Furthermore, / Moreover, / Additionally, / In addition, | 25 / 19 / 18 / 11 | 追加。gap を重ねる。同じ語を続けない |
| Specifically, | 22 | 具体化。多用しない（p90 で 0.9 / 1,000 語） |
| Given [X] / With [X] | 18 / 19 | 前提の導入 |
| First, / Second, / Third, | 18 / 12 / 4 | 列挙 |
| Although / Despite [X] | 17 / 16 | 譲歩（序論の gap） |
| Therefore, / Thus, / Consequently, / As a result, / Hence, | 16 / 12 / 10 / 9 / 9 | 帰結 |
| In this paper, / In this work, | 16 / 14 | 提案の導入。1 回だけ |
| In contrast, | 14 | 対比（関連研究の締め、結果の比較） |
| To address [X], | 14 | 問題 → 対処（*To this end,* の 6 本より多い） |
| Notably, | 12 | 強調。1 本に数回まで |
| Instead, | 10 | 代案 |
| Overall, | 9 | 結果のまとめ |
| Surprisingly, / Interestingly, | 7 / 6 | 予想外の結果に 1 回 |
| Unlike [X] | 7 | 差分 |
| Inspired by [X] | 5 | 着想 |
