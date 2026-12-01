# AAAI フレーズ集：働き（move）ごとの型

ここにあるのは、多くの論文に共通する定型句と、精読した論文から **構造だけを抜き出して書き直した** 型。特定の論文の文ではない。`[...]` はスロット。〔N 本〕は 60 本中の論文の数。

## 目次

1. 引用と参照の書式
2. 要旨
3. 序論
4. 関連研究
5. 手法・理論
6. 実験
7. 結論・限界・倫理
8. 補足資料への送り
9. 接続の言い回し（頻度表）

---

## 1. 引用と参照の書式

- 括弧の引用：`\cite{a}` → (Smith et al. 2020)。束ねる：`\cite{a,b}` → (Smith et al. 2020; Lee 2021)〔著者・年 59 本〕。
- 主語：`\citet{a}` → Smith et al. (2020)〔13 本〕。または `\citeauthor{a} (\citeyear{a})`。
- 手法名を主語に：`[Method]~\cite{a} [verb]` → [Method] (Smith et al. 2020) [verb] …
- 年だけ：`\shortcite{a}` → (2020)。"as shown by Smith et al. \shortcite{a}" のように名前を本文に書いたとき。
- 参照：Figure~\ref{}〔44 本〕、Table~\ref{}〔51 本〕、Eq.~(\ref{})〔20 本〕。節は番号が無いのが既定なので "in the [Experiments] section"。

## 2. 要旨

- `[Task] is central to [application], yet existing [methods] [limitation] because they [assumption].`
- `However, [assumption] rarely holds in [setting], where [concrete condition].`
- `We observe that [measured pattern]; motivated by this, we propose [Name], which [core mechanism].`
- `[Name] [mechanism 1] and [mechanism 2], so that [effect] without [cost].`
- `Experiments on [k] [benchmarks / domains] show that [Name] [result in words]` ＋（数値を入れるなら 1 つだけ）`, [improving X by Y]`.
- （受賞論文の型：数値なし）`We formulate [problem], show that [key property], and demonstrate [what it enables] on [scope].`
- 要旨に引用・リンクを入れない（規定）。

## 3. 序論

**文脈と前提**
- `[Task] aims to [goal], and it underpins [application or capability].`
- `Most existing methods rely on [assumption]; this assumption breaks down when [condition].`〔"rely (heavily) on" 33 本〕
- `Despite steady progress on [setting A], existing work remains largely confined to [narrower setting], leaving [setting B] unexplored.`
- `[Paradigm A] [does X well] but cannot [guarantee Y]; [Paradigm B] [guarantees Y] but [breaks down when Z].`

**gap の証拠と問い**
- `For example, [concrete instance] [behaves differently] in [context 1] and [context 2], yet [existing methods] treat it identically.`
- `As Figure 1 illustrates, a naive [approach] is neither [property 1] nor [property 2]: [what goes wrong in the example].`
- `However, as [quantity] grows, this design exposes two limitations: (1) [limitation with cost or complexity]; (2) [limitation with a concrete example].`
- `These observations raise a central question: how can we [goal] while [constraint]?`
- `The fundamental question we ask is whether [property] can be [achieved / decided] for [class].`
- `One might simply [obvious alternative]. However, [reason it fails, with a number if available].`（反論に先に答える）

**提案と課題の対応**
- `To this end, we propose [Name], a [type of method] that [core mechanism] to [effect].`
- `Our key insight is that [phenomenon] should be [modeled as] [view], rather than [common view].`
- `Just as [earlier change in field X] showed that [component] suffices once [condition] holds, we hypothesize that [our ingredient] removes the need for [costly module].`（類推）
- `To handle the first challenge, [Name] [mechanism 1]; to handle the second, it [mechanism 2].`
- `We state [k] requirements: (R1) [...]; (R2) [...]; (R3) [...]. [Family A] meets (R1) but not (R2), because [reason].`

**貢献**〔"contributions" 53 本〕
- `In summary, our contributions are as follows:` → 3 項目。動詞は *We formulate / We propose / We introduce / We show / We release*。最後の項目を `Experiments on [scope] show that [finding].` で閉じる。
- （散文の型）`We make three contributions. First, [...]. Second, [...]. Third, [...].`

## 4. 関連研究

- `[Method] (Author Year) [does X]; however, it [limitation], which prevents [use case].`
- `[Closest work] also [shared idea], but it [uses it for A], whereas we [use it for B].`
- `We build on this line of work and extend it in [k] ways: [gerund 1], [gerund 2], and [gerund 3].`
- `As summarized in Table [n], prior work has moved from [stage 1] to [stage 2]; none of these, however, [missing property].`
- 段落の締め：`In contrast, our [method] [difference].` / `However, none of these [methods] [property we need].`
- 最も近い研究との関係を言い分ける：`[A] is the closest to ours; [B] is orthogonal and could be combined with [Name]; [C] targets a different setting and is not directly comparable.`

## 5. 手法・理論

- run-in の見出し（太字、主張の文）：`\paragraph{[Name] supports [property].}` → `This lets [Name] [benefit], for example [case].`
- `Although [alternatives] could serve here, we use [choice] because [property that matters for this task].`
- `This step does not strictly guarantee [property]; in practice, however, it [observed behavior], as Table [n] shows.`
- `However, [signal] alone is unreliable when [condition], since [reason]. We therefore add [second step], which [what it fixes].`
- `Intuitively, [quantity] is 0 when [condition A] and approaches 1 when [condition B].`
- `Consider [two agents] observing [the same object], one of whom [has an unknown defect]. A [standard rule] would [wrong behavior], whereas the desired behavior is to [correct behavior].`（思考実験）
- `Example [n] (continued). [What changes]: [formal statement], that is, [plain reading].`（走る例）
- `Theorem [n] shows that [plain reading]. Note that it holds only under [assumption]; in practice, [mechanism] keeps this assumption from [restricting performance].`
- `Formal proofs are deferred to the Technical Appendix; intuitively, [one-sentence reason].`
- `Implication. Together, Theorem [n] and Proposition [m] suggest choosing [parameter] as [rule], which we follow in our experiments.`
- `[Positive result] holds for [class A], whereas [negative result] holds already for [class B]; the boundary is therefore tight.`

## 6. 実験

**問いと設定**
- `We address the following questions. RQ1: Does [Name] [main claim]? RQ2: How much does each component contribute? RQ3: How sensitive is it to [hyperparameter]?` → 各小節を `To answer RQ[n], we [experiment].` で始める〔RQ 7 本〕。
- `We compare against [k] baselines: (1) [...], (2) [...], (3) [...]. All methods use the same [data / budget / backbone].`
- 再現性の 1 文：`Each configuration is run [n] times with seeds [list]; we report the mean and standard deviation. All experiments use [GPU/CPU model] with [memory].`
- 検定：`The difference is statistically significant (Wilcoxon signed-rank test, p < [value]).`

**結果**
- `[Name] outperforms the strongest baseline, [baseline], by [x] on [metric] (Table [n]).`
- `We make [k] observations. (1) [Finding], which indicates [interpretation]. (2) [Finding]; this suggests [interpretation].`
- `This suggests an answer to RQ[n]: [Name] [claim scoped to the experiment].`
- `Removing [component] lowers [metric] from [a] to [b], indicating that it is responsible for [function].`
- `To isolate the effect of [factor], we [construct pairs / fix condition] so that [other factor] stays constant.`

**負け・予想外**
- `On [dataset], [Name] trails [baseline], whose [mechanism] benefits from [property of the dataset]. Note, however, that [baseline] relies on [extra resource].`
- `Even with this advantage, [baseline] [is slower / solves fewer instances] than [Name].`
- `A counterintuitive pattern emerges: [observation]. We attribute this to [cause], which also suggests [implication].`
- `Although trained only with [weak signal], [Name] captures [finer variation], suggesting that it does not merely [trivial strategy].`
- `[Factor] Takeaways: [finding] (Table [n]); practitioners should therefore [action].`（社会的影響の論文）

## 7. 結論・限界・倫理

- `We introduced [Name] for [problem], in which [defining condition]. By [mechanism 1] and [mechanism 2], it [main result] on [scope].`
- `While [Name] [achieves X], it does not yet [capability]; extending it to [setting] is a natural next step.`
- `Our results hold for [class / setting]; whether [extension] holds remains open.`
- Ethical Statement（番号なし、`\section*{Ethical Statement}`、本文 7 ページに含む）：`[Data / system] may [risk]. We [mitigation]. [Who could be affected] and [how we limit misuse].`（2–4 文）

## 8. 補足資料への送り

- `Further details are provided in the Technical Appendix.`
- `Due to space limits, [details] are reported in Appendix [X].`
- `(see Appendix [X] for the full list of hyperparameters)`
- `Code and data are included in the supplementary material.`（投稿版。リンクは書かない。「採択後に公開」だけにしない）
- 採択版だけ：要旨と本文の間の `links` 環境に `\link{Code}{[URL]}`。

## 9. 接続の言い回し（文頭、論文単位の件数、60 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 59 | 転回。1 段落に 1 回まで |
| Given [X] / By [doing] / With [X] | 51 / 44 / 31 | 前提・手段 |
| Recent [work] / Recently, | 44 / 13 | 文脈 |
| Specifically, | 43 | 具体化。続けて使わない |
| While [X] / Although / Despite [X] | 42 / 26 / 29 | 譲歩 |
| To address [X], / To this end, | 41 / 9 | 問題 → 対処 |
| Additionally, / Furthermore, / Moreover, / In addition, | 40 / 33 / 30 / 22 | 追加。同じ語を続けない |
| Therefore, / Consequently, / Thus, / As a result, / Hence, | 37 / 24 / 23 / 20 / 10 | 帰結 |
| Finally, / First, / Second, | 36 / 29 / 16 | 列挙 |
| In contrast, / Unlike [X] | 36 / 22 | 対比 |
| Notably, | 31 | 強調。多用しない |
| In this paper, / In this work, | 30 / 25 | 1 回だけ |
| Formally, / Intuitively, | 20 / 9 | 形式化 / 直観（理論の論文） |
| Inspired by [X] | 18 | 着想（括弧の引用を名詞にしない："Inspired by \citet{a}, …"） |
| Nevertheless, / Overall, / In summary, | 15 / 14 / 13 | 留保 / まとめ |
