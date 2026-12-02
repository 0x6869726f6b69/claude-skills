# COLT フレーズ集：働き（move）ごとの型

ここにあるのは、多くの論文に共通する定型句と、精読した論文から **構造だけを抜き出して書き直した** 型。特定の論文の文ではない。`[...]` はスロット。〔N 本〕は 60 本中の論文の数。

## 目次

1. 引用と参照の書式
2. 要旨
3. 序論：既知の結果と問い
4. 序論：主結果の述べ方
5. 技術の概要
6. 定理の前後
7. 仮定・範囲・比較
8. 実験（ある場合）
9. 結論・未解決の問題・LLM の記述
10. 接続の言い回し（頻度表）

---

## 1. 引用と参照の書式

- 括弧の引用：`\citep{a}` → (Smith et al., 2020)。束ねる：`\citep{a,b}` → (Smith et al., 2020; Lee, 2021)〔括弧の著者・年 50 本〕。
- 主語：`\citet{a}` → Smith et al. (2020)〔本文の著者・年 56 本〕。`\citet` と `\citep` を取り違えない。
- 参照：Theorem~\ref{}〔59 本〕、Lemma~\ref{}、Definition~\ref{}〔40 本〕、Section~\ref{}〔52 本〕、Appendix~\ref{}。
- 非形式の定理：`\begin{theorem}[Informal; see Theorem~\ref{thm:main-formal}]`。

## 2. 要旨

- `We study [task] in the [model], where [one-clause description of the interaction or goal].`
- `The best known [algorithm / bound] for [class] achieves [complexity] [(Authors, Year)], and this rate was [believed / known] to be optimal for [restricted family of methods].`
- `We show that [improved bound] is attainable by [technique], improving the previous [complexity].`
- `We complement this with a lower bound of [bound], showing that our [result] is optimal up to [factor].`
- `As a consequence, we obtain [the first separation / guarantee] between [A] and [B] in [setting].`
- 受賞論文の短い型（4–5 文）：既知の結果 → 壁 → 改善 → 帰結。

## 3. 序論：既知の結果と問い

- `Despite the widespread use of [method] in [domain], [basic question about it] remains open.`
- `Prior to this work, the best known upper bound for [problem] was [bound] [(Authors, Year)], whereas lower bounds of [bound] are known only for [restricted model]. This leaves a [polynomial / logarithmic] gap in [parameter].`
- `While [simpler setting] is well understood, much less is known when [harder setting], where [the feature that breaks known methods].`
- `It is not even known whether [smallest open instance] admits [desired guarantee].`
- 問いを独立させる：`This leads to the following question: Can [resource-bounded procedure] achieve [guarantee] for [general class]?`
- `Put differently, must every [class of algorithms] pay a [cost] for not knowing [parameter] in advance?`
- `[Authors] ([year]) asked whether [property]; Theorem [n] answers this in the [affirmative / negative].`
- 尺度を定義する：`Standard notions such as [notion] cannot express this question, because [reason]; we therefore introduce [new notion], which measures [quantity] relative to [benchmark].`

## 4. 序論：主結果の述べ方

- `We answer this question in the [affirmative / negative]: [main claim in one clause].`
- `Our main result is [an algorithm / a lower bound] that [guarantee] whenever [condition].`
- `Theorem 1 (Informal; see Theorem [m]). [One-sentence statement of the guarantee].`
- `Compared with [previous bound], Theorem [n] improves the dependence on [parameter] from [old] to [new], and it matches the lower bound of [ref] up to [factor].`
- `Together with [our / the known] [lower / upper] bound, this shows that [quantity] equals [value] [up to constant factors] when [regime].`
- `Taken together, these results give a nearly complete picture of [problem]; the only remaining gap is [regime or factor].`
- `It is instructive to instantiate Theorem [n] for specific values of [parameter]: [value 1 gives …; value 2 gives …].`
- `When [degenerate case], [our quantity] reduces to [classical notion], and we recover [known result].`
- 比較の表への導入：`Table [n] compares our bounds with prior work.`

## 5. 技術の概要

- `The main obstacle is that [standard technique] relies on [property], which no longer holds when [our setting].`
- `A natural approach is to [naive idea]. Unfortunately, [precise obstruction], so this approach yields at best [weak guarantee]. We therefore [replacement idea] instead.`
- `Our key observation is that [one-sentence insight]; this allows us to [consequence].`
- `Suppose for a moment that [idealization]. Then [conclusion] would follow at once. In reality, [complication]; our main technical step shows that [conclusion] still holds.`
- `The proof proceeds in [k] steps. We first [step 1]. Next, we [step 2]. Finally, we [step k]. Full details are deferred to Appendix [X].`
- `To convey the main idea, we first prove Theorem [n] in the special case [simple case]; the general case requires only [modification] and appears in Appendix [X].`
- `We first make two simplifications without loss of generality: it suffices to consider [special case], and it suffices to [weaker goal], since [standard reduction] upgrades it to [full goal].`
- `Choosing [parameter] to balance the two terms, i.e., [parameter] = [value], gives an overall complexity of [bound].`
- `Although the lower bound is shown for a particular [instance], this suffices for tightness, because our upper bound holds for every [instance] satisfying [assumption].`
- 理論のアブレーション：`To see that [component] is necessary, consider the variant with [extreme choice]: its guarantee degrades to [bound].`

## 6. 定理の前後

- 導入：`Equipped with these definitions, we can now state our main result.`
- 解釈：`In words, Theorem [n] says that [plain-language restatement]; in particular, [consequence].`
- `Informally, when [quantity] exceeds [threshold], [task] is solvable; below it, no [test / algorithm] can succeed.`
- `Theorem [n] shows that [plain-language reading]. In particular, when [regime], it reduces to [simplified bound].`
- 補足の段落：`A few comments on Theorem [n]. First, the assumption that [A] cannot be dropped: [counterexample in one sentence]. Second, [limitation]. Finally, [extension we expect].`
- 見かけの矛盾：`At first sight, [result] seems to contradict [prior result]. It does not: [the subtle difference between the guarantees].`
- `We remark that we did not attempt to optimize [constants / exponents] and chose [presentation] for clarity.`

## 7. 仮定・範囲・比較

- `Assumption [n] holds for [standard examples]; its role is to exclude [pathological case], which would otherwise [dominate the behavior].`
- `The assumption [X] is [mild]: if it fails, then [trivial alternative] already attains [guarantee].`
- `Compared with [closest prior work], our result [relaxes assumption X / improves the dependence on Y]; on the other hand, it incurs [cost Z], which [prior work] avoids.`
- `The [exponential] dependence on [parameter] is likely unavoidable: otherwise, [reduction] would contradict the lower bound of [ref].`
- `We stress that this does not imply [stronger statement]; it only shows that [precise statement].`
- `Our result does not show that [popular method] fails; it only shows that [framework] cannot certify [property] for it.`
- 最も近い研究：`The work closest to ours is [ref], which [what it does]. In contrast, our [approach / result] [difference], which enables [advantage].`
- `Our model sits between [strong model] (where [task] is impossible by Theorem [n]) and [weak model] (where [task] is known to be possible).`

## 8. 実験（ある場合）

- `To illustrate Theorem [n], we simulate [setting] with [parameters] and [k] independent runs.`
- `On a log-log scale, [quantity] grows with slope [value], consistent with the [rate] predicted by Theorem [n].`
- 実験は補助と書く：`These experiments are not meant to be comprehensive; they only confirm the [scaling / phase transition] predicted by our analysis.`

## 9. 結論・未解決の問題・LLM の記述

- `It remains open whether [quantity] can be improved to [target]; we conjecture that [the gap] is [an artifact of our analysis / intrinsic to the problem].`
- `The main obstacle to improving [guarantee] to [ideal guarantee] lies in [specific step], because [reason].`
- `Of the [k] steps above, only Step [j] relies on [model-specific property]; the remaining steps carry over to [broader class].`
- `Any further improvement of [bound] would also improve the long-standing bound for [related problem].`
- `While [our bound] removes [dependence] from the leading term, it can still be large when [condition]; whether [overhead] is inherent remains an interesting open question.`
- LLM の貢献（COLT 2026 の規定が勧める。2027 年の規定を確かめる）：`The idea of [reducing X to Y] in the proof of Theorem [n] arose in discussions with a large language model ([model]); the authors verified and rewrote the argument.`（採択版の謝辞か、規定が求める AI の記述の節に）

## 10. 接続の言い回し（文頭、論文単位の件数、60 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 59 | 転回。1 段落に 1 回まで |
| In particular, / Specifically, / Concretely, | 45 / 37 / 16 | 具体化。定理の帰結を言う |
| Moreover, / Furthermore, / Additionally, / In addition, | 47 / 31 / 16 / 8 | 追加。同じ語を続けない |
| Finally, / First, / Second, | 45 / 39 / 25 | 証明の段階・結果の列挙 |
| By [doing] / Given [X] / With [X] / While [X] | 48 / 43 / 37 / 43 | 手段・前提・譲歩 |
| Thus, / Therefore, / Hence, / Consequently, / As a result, | 38 / 35 / 31 / 22 / 15 | 帰結（証明の中で多い） |
| In this paper, / In this work, | 31 / 24 | 1 回だけ |
| In contrast, / Unlike [X] / Instead, | 25 / 14 / 20 | 対比 |
| Formally, / Intuitively, | 22 / 20 | 形式化 / 直観（対にして使う） |
| Although / Despite [X] / Nevertheless, | 19 / 13 / 12 | 譲歩・留保 |
| Notably, / Importantly, / Interestingly, | 15 / 10 / 11 | 強調。多用しない |
| To this end, / To address [X] | 14 / 10 | 問題 → 対処 |
