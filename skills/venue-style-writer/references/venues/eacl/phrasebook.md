# EACL フレーズ集：働き（move）ごとの型

ここにあるのは、多くの論文に共通する定型句と、精読した論文から **構造だけを抜き出して書き直した** 型。特定の論文の文ではない。`[...]` はスロット。〔N 本〕は 29 本中の論文の数。ARR に共通の型（Limitations、倫理、注釈）は `../acl/phrasebook.md` も使える。

## 目次

1. 引用と参照
2. 要旨
3. 序論
4. 関連研究
5. データ・注釈・手法
6. 実験と分析
7. 結論・Limitations・倫理
8. 接続の言い回し（頻度表）

---

## 1. 引用と参照

- 括弧：`\citep{a,b}` → (Smith et al., 2020; Lee, 2021)〔29 本〕。主語：`\citet{a}` → Smith et al. (2020)〔24 本〕。括弧の中の補足：`\citealp{}`（"see, e.g., \citealp{a}"）。
- 参照：Figure~\ref{}〔26 本〕、Table~\ref{}〔27 本〕、Section~\ref{}〔17 本〕。

## 2. 要旨

- `[Capacity / task] is central to [ability]; [model class] appear to [show X], yet whether they do so [robustly / in setting Y] remains open.`
- `In this work, we [probe / measure] [property] by [building resource / designing setup], in which [key design].`
- `We find that [main finding], and that [second finding].`（発見は要旨に入れる）
- `Our results suggest that [implication]; we release [resource] to support [research direction].`
- （呼びかけで締める）`We hope that [resource / finding] will help [community] [goal].`

## 3. 序論

**文脈と gap**
- `[Language] has [N] speakers across [regions], yet [few / no] public resources exist for [task].`
- `Although [field] has advanced considerably, [bottleneck] still largely determines [outcome], particularly for [underserved setting].`
- `While [established practice] remains the standard for [goal], little work addresses [difficulty] that arises in [harder setting].`
- `Through an audit of [N] [papers / datasets], we find that [k] ([p]%) [do not do X], and that the remaining ones [deviate from Y].`
- `Previous assessments of [object] were based on [procedure]; this tacitly assumes that [property] is uniform across [object].`
- `However, prior work disagrees on whether [technique] helps: [Study A] reports [benefit], whereas [Study B] points to [risk].`
- `Many approaches to [task] are motivated by how humans [behave]; yet how humans actually perform [task] under [conditions] has not been measured systematically.`

**問いと設計**
- `This raises the question: [wh-question about the mechanism]?`
- `We compare two accounts of [process]: on [account A], it relies primarily on [X]; on [account B], on [Y]. If [pattern P] precedes [pattern Q], this would support [A].`
- `To separate [factor of interest] from [confound], we study [problem], whose [confound] stays constant while [factor] varies.`
- `This design rules out the explanation that [models] succeed merely by [superficial cue].`

**貢献**〔"contributions" 24 本〕
- `In this paper: (1) we [analyze] [X] and derive [desiderata] (Section [n]); (2) we [present] [resource] (Section [n]); (3) we [evaluate] [methods] on it (Section [n]).`
- （物語で）`Our analysis yields [k] findings: [finding 1], [finding 2], and [finding 3].`

## 4. 関連研究

- `Work on [topic] falls into two lines: one built on [A], and one built on [B]. Only the latter isolates [property], so we build on it.`
- `The closest work to ours is \citet{x}, which finds that [result]. Its evaluation is limited in three respects: first, [...]; second, [...]; third, [...].`
- 段落の締め：`In this work, we [instead] [difference].` / `Unlike [these approaches], we [difference].`

## 5. データ・注釈・手法

- `We build on [regional high-resource language] rather than [English], so that [topics / entities] stay relevant to the [target communities].`
- `[N] native speakers of [variety] ([k] per [variety]) translated [items]; they were paid [rate] per hour.`
- `Agreement was high for [objective dimension] ([metric]) but lower for [subjective dimension] ([metric]).`
- `To check the attentiveness of [QC step], we deliberately corrupted [x]% of [items] and verified that [annotators] repaired them.`
- `To validate [automatic step], we compared its output against [who]'s manual labels on [n] [items] ([agreement]).`
- `We call this [new term] and argue that it differs from [known phenomenon] in two respects: (1) [...]; (2) [...].`
- `The intuition is simple: [one-sentence analogy].` / `Put differently, [formal statement] means that [plain consequence].`

## 6. 実験と分析

**結果**
- 発見の文を段落見出しに：`\paragraph{[Factor] does not improve [outcome].}` → `Table [n] shows that [...].`
- `On [aggregate metric], [A] and [B] are on par. Broken down into [components], however, [A] favours [x] while [B] favours [y].`
- `[Table / Figure n] supports [k] observations. (1) [Claim], e.g., [number]. (2) [Claim].`
- `When [condition], [models] err mainly in one direction: they [label A as B] far more often than the reverse.`

**代替説明と統制**
- `One might ask whether [observation] simply reflects [benign explanation]. Several observations make this unlikely. First, [...]. Second, [...]. Finally, a controlled comparison in which [factor] is removed shows that [...].`
- `If [model] could solve [task] without [information], it would also succeed in the [no-information] condition; it stays near chance there, which indicates that [task] has no shortcut.`
- `Because choosing [setting] on [held-out data] is itself a form of [supervision], we also report a variant with [default settings].`

**見積もりと提言**
- `Our figures should be read as a lower bound, because (a) we only count [...], (b) we ignore [...], and (c) [...].`
- `Finding [n]: [claim].` → `Recommendation: [practitioners] should [action], since [evidence]. However, [caveat].`
- `We caution against reading too much into this ranking: [reason].`
- `Although [costly intervention] improves over [baseline], the gain is small relative to [cost], so we do not recommend it for [setting].`

## 7. 結論・Limitations・倫理

- `Although limited to [scope], these results support the hypothesis that [...]; we see this as a first step toward [broader goal].`
- `We hope that releasing [resource] will help [community] compare [methods] under shared conditions.`
- Limitations（`\section*{Limitations}`。太字の主張文で項目を立てる）：
  - `\textbf{[Assumption] does not hold universally.} While [prior work] links [A] to [B], [other factors] also play a role. We did not [extend], because [reason].`
  - `[Resource / step] relies on [source], which [known bias]. As a result, [measured quantity] is likely [over / under]-estimated, so the reported effect should be read as a [lower / upper] bound.`
  - `Our study covers only [scope], because [resource or availability reason]; consequently, [claim] may not carry over to [other setting].`
- 倫理（`\section*{Ethical Considerations}`）：`The study was approved by [board] (number withheld for review). Participants gave written consent and were paid [rate]. We release [data] under [license] with the agreement of [community]. [System] should not be used [misuse condition].`

## 8. 接続の言い回し（文頭、論文単位の件数、29 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 28 | 転回 |
| While [X] / Although / Despite [X] | 26 / 19 / 15 | 譲歩 |
| Finally, / First, / Second, | 19 / 16 / 10 | 列挙 |
| In contrast, / Unlike [X] / Instead, | 17 / 8 / 8 | 対比 |
| Moreover, / Additionally, / Furthermore, | 16 / 13 / 13 | 追加 |
| In this work, / In this paper, | 15 / 9 | 1 回だけ |
| Overall, | 14 | まとめ |
| With [X] / Given [X] / By [doing] | 16 / 14 / 13 | 前提・手段 |
| Specifically, / In particular, | 13 / 10 | 具体化 |
| Notably, / Interestingly, | 12 / 11 | 強調。結果の要約で続けない |
| Thus, / Therefore, / Hence, | 12 / 9 / 8 | 帰結 |
| To address [X], / To this end, | 8 / 7 | 問題 → 対処 |
| Nevertheless, | 7 | 留保 |
