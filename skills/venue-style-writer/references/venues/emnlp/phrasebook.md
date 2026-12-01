# EMNLP フレーズ集：働き（move）ごとの定型句と型

このフレーズ集には 2 種類の材料が入っている。

- EMNLP 2025・2026 の受賞論文 60 本の本文で数えた定型句（件数つき）。
- 精読した 40 本から、構造だけを抜き出して書き直したテンプレート。

ACL と共通の型は `../acl/phrasebook.md` にもある。

**ここにあるのは、多くの論文で共通に使われる定型句と、特定の論文の文ではない「型」だけ。** 論文の文を写さないこと。ARR は 10% を超える文章の再利用を認めない。

表記：

- `[...]` は埋めるスロット、`{A | B}` はどちらか 1 つ。
- 〔N 本〕は、その句を含む論文の数（60 本中。1 本で何度使っても 1 と数える）。
- 引用は natbib の著者・年で書く。`\citet{x}` → Smith et al. (2024) は主語に、`\citep{x}` → (Smith et al., 2024) はそれ以外に使う。括弧の中に並べるときは `\citealp{x}`。

## 目次

1. 要旨
2. 序論
3. 関連研究
4. 手法・データ
5. 実験・分析
6. 結論・Limitations・倫理
7. 接続の言い回し（頻度表）

---

## 1. 要旨

**S1–S2 文脈・前提**

- `In [task], [system] must [do X] while [condition]. Current [strong systems] still [fail in way Y].`
- `Existing approaches model [object] as [simplifying assumption]; this hides [property] that matters in practice.`
- `[Prior studies] establish [A], but leave open whether [B].`
- `[Method family] reduces [cost] by [mechanism], but it still falls behind [reference] on [task family], exactly where [capability] matters most.`

**S3 研究の設計**〔we introduce 45 本、we propose 34 本〕

- `We introduce [artifact / protocol], which [what it makes possible].`
- `We replace the question "[old question]?" with "[new question]?", and [what this reframing enables].`
- `Using [controlled design], we test whether [effect] {persists | is due to [factor]}.`

**S4–S6 発見・意義**

- `We find that [finding], {but only | especially} when [condition].`
- `Surprisingly, [counterintuitive finding].`（受賞で多い。1 回まで）
- `Taken together, our results explain [prior result] and reveal that [usually desirable behavior] can work against [target ability].`
- `These findings suggest that [implication for practice / evaluation].`

## 2. 序論

**P1–P2 文脈・前提**

- `Prior work on [problem] follows two main lines, yet neither exploits [component].`
- `Prior remedies operate on [component A] via [m1], [m2], or [m3]; [component B] is left untouched, so [mechanistic consequence].`
- `[Evaluation practice] measures [A] but not [B], although [B] is what [users / downstream systems] depend on.`

**P3 問い・仮説**〔序論に疑問文 22 本、RQ を明示 12 本〕

- `[Concrete example] illustrates the issue and leads to our central question: [yes/no question]?`
- `In this paper, we ask three questions about [phenomenon]: (1) …? (2) Is [observation] a limit of [capability], or a confusion between [task A] and [task B]? (3) …?`
- `We hypothesize that [representation] separates [signal] from [confound] more cleanly. To test this, we [preliminary study] (Figure 1).`
- `We argue that the remaining gap concerns not only [well-studied factor] but also [overlooked factor].`

**P4 設計・洞察**

- `To support [claim], a comparison needs to [requirement 1], [requirement 2], and [requirement 3]. Our design meets these requirements by [design].`
- `Our key insight is that [elements] are interchangeable with respect to [criterion], so [process] needs to consider only one [representative] per [class].`
- `We trace this behavior to what we call [new name]: [one-clause definition].`
- `We identify [element] as a separate, largely unexplored lever for [goal], complementary to [the direction that dominates prior work].`

**列挙**〔contributions 39 本〕

- `Our contributions are threefold. First, we introduce [artifact] (§[n]). Second, we characterize [property] (§[n]). Third, we evaluate [scope] against [baselines] (§[n]).`
- `[Dimension]: [research question]? We find that [answer], showing that [implication].`（Q→A の列挙）
- `Our main findings are: (i) …; (ii) …; and (iii) ….`（分析の論文）

## 3. 関連研究

- `**[Topic].** [Family]: \citet{a} [change X]; \citet{b} [change Y]. These methods change [aspect], but [our component] stays the same.`（同じ型の締めを繰り返して、節全体で gap を示す）
- `Closest to our setting, \citet{x} [did X]. Our work differs in (i) [aspect 1], (ii) [aspect 2], and (iii) [aspect 3].`
- `Concurrently, \citet{y} report [X]. We complement their study by [Y].`
- `This behavior is related to, but different from, [concept 1] and [concept 2]: [concept 1] means [X], whereas in our setting the model [Y].`
- `Our work is complementary to [line]: we focus on [axis A], whereas they address [axis B].`

## 4. 手法・データ

**用語・データ**

- `We adopt [term] as a deliberately neutral label covering [range], and reserve [term 2] for [definition].`
- `[N] native speakers of [variety] {rewrote | annotated} [items] ([k] each), paid [rate] per hour; the study was approved by [institution]'s ethics board (\TODO{approval number}).`
- `Three validators judged whether each pair preserves meaning; we keep only pairs with unanimous agreement ([n] of [N]; Fleiss' $\kappa$ = [x]).`
- `We use [model] ([version / date]) with temperature [t]; each item is scored [k] times and averaged. Prompts are given in Appendix [X].`

**手法・理論**

- `Why [chosen design] rather than [simpler alternative]? A simpler alternative would [do X]; it would, however, lose [Y] because [reason]. Section [n] tests this alternative directly.`
- `Intuitively, [A] and [B] are [related] when [plain condition]; we formalize this as follows.`
- `The correspondence holds exactly at [point]; using it at [general case] is a heuristic extension, and we check the underlying assumption directly in Section [n].`
- `In plain terms, the bound says that the more [quantity] varies across [groups], the larger the error of [simple model].`

## 5. 実験・分析

**統制・代わりの説明**〔significance test を書く 22 本、人手評価 25 本〕

- `**Is [effect] due to [factor]?** If [factor] were responsible, then [manipulation] should bring the gap down to [reference level]. [Observed result]; [factor] alone therefore cannot account for [effect].`
- `We consider three candidate explanations: (i) …, (ii) …, and (iii) …. Although each property is present, none of them accounts for [observation].`
- `To rule out [simple alternative], we also evaluate on [control task], where [alternative] would predict the opposite outcome.`
- `The link between [A] and [B] observed so far is correlational; we next manipulate [A] directly by [intervention].`
- `Since [reason], we would expect [metric] to correlate [positively / negatively] with [performance]. Instead, we observe [result], which we attribute to [linguistic / mechanistic explanation].`

**結果の語り**〔we observe 40 本、for each 49 本〕

- `**[Finding as a sentence].** [Evidence with numbers] (Table [n]).`（見出しを発見の文にする）
- `Takeaway [N]. [One-sentence claim, including its scope].`
- `Implications: [what researchers or practitioners should do].`
- `The gap is significant for [judges A–C] (permutation test, $p < [x]$) but not for [judge D] ($p = [y]$).`（検定した差だけに significant を使う）
- `[Intervention] restores [metric] only in part and only for [subset], which leaves [direction] to future work.`
- `[LLM judge] agrees with human ratings at [κ / α / r] = [x] on [n] items, which we take as sufficient for [use], though not for [stronger use].`

## 6. 結論・Limitations・倫理

**結論**〔future work 46 本（多くは Limitations の中）〕

- `[Agreement / success on A] does not imply [agreement / success on B].`（1 文目で結果の読み方を言い切る）
- `More broadly, these results recast [problem] as [paradigm B] rather than [paradigm A].`

**Limitations**（`\section*{Limitations}`、必須、新しい結果なし）〔limitation 46 本〕

- `We restrict our study to [single setting] in order to [enable control]; consequently, our results do not show that [generalization].`
- `All [data] are in [English / the varieties studied]; the findings may not transfer to other languages or varieties.`
- `[Method] relies on the assumption that [premise]. When [condition that breaks it], as can happen for [case], it may [failure].`
- `Differences between [condition A] and [condition B] may partly reflect factors other than [variable of interest], such as [confound]. We reduce this risk by [mitigation]; a cleaner test would use [stricter control].`
- `Our results concern [model versions] as of [date]; newer versions may behave differently.`
- `These numbers should be read as [X], not as [Y].`（主張の範囲を切る）

**倫理**（`\section*{Ethical Considerations}`）

- `Differences we observe for [group variable] should not be read as attributes of [group] itself. The [instruments] serve as reference points for comparing [systems]; they do not rank [people or groups].`
- `The results should not be used to [misuse 1] or [misuse 2].`
- `The same [technique] could also be used to [dual use]; we mitigate this by [measure].`
- `All participants were paid [rate], above [reference wage], and the study was approved by [board].`

**AI の利用（checklist と採択版の謝辞）**

- `We used [AI assistant] to [draft / revise] parts of the text and [code]; all content, citations and results were checked by the authors, who take full responsibility.`

## 7. 接続の言い回し（文頭、論文単位の件数、60 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 54 | 転回。1 段落に 1 回まで |
| While [X] | 46 | 譲歩・対比 |
| Given [X] | 39 | 前提の導入 |
| Recent [X] | 38 | 文脈の導入 |
| Finally, | 37 | 列挙の締め |
| First, / Second, / Third, | 36 / 33 / 17 | 列挙（発見・貢献） |
| Although | 31 | 譲歩 |
| By [doing] | 31 | 手段 → 結果 |
| Specifically, / In contrast, / To address [X], | 28 / 28 / 28 | 具体化・対比・対処 |
| Despite [X] | 27 | 譲歩 |
| Overall, | 24 | 結果のまとめ |
| As a result, / Unlike [X] | 23 / 23 | 帰結・差分 |
| Moreover, / Notably, / Furthermore, | 22 / 22 / 21 | 追加・強調 |
| Thus, / Therefore, / Consequently, | 20 / 17 / 15 | 帰結 |
| In this paper, / In this work, | 18 / 17 | 提案の宣言（1 回まで） |
| In particular, / Instead, / In addition, | 14 / 12 / 12 | 特定・代案・追加 |
| To this end, | 11 | 少なめ |
| Intuitively, / Inspired by [X] | 8 / 8 | 直観・着想 |
