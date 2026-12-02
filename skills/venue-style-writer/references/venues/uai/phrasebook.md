# UAI フレーズ集：働き（move）ごとの型

精読 40 本から構造だけを抜き出して書き直した型。`[...]` がスロット。原文の文はそのまま写していない。数字は論文の割合（71 本）か、精読の本数。

## 目次

1. 引用と参照の書式
2. 要旨
3. 序論：対象・ギャップ・問い
4. 序論：答えと貢献
5. 準備：定義・仮定・不確実性
6. 定理の前後と証明の概略
7. 否定的な結果・範囲・何が要らないか
8. 実験
9. 結論・限界
10. 接続の言い回し（文頭、論文単位の件数、71 本中）

---

## 1. 引用と参照の書式

- `\citet{smith2020}` → Smith et al. [2020]（主語）、`\citep{smith2020}` → [Smith et al., 2020]（文末）。UAI のテンプレートが角括弧にする。丸括弧を手で書かない。
- 最も近い研究："The closest work to ours is \citet{X}; whereas it focuses on [restricted case], we address [general case]."
- 定理の粒度："… which follows from Theorem 3.1 of \citet{X}."
- 定理の見出し："\begin{theorem}[[One-line takeaway]; proof in Appendix B]"
- 参照：*Section 3*、*Figure 2*、*Table 1*、*Theorem 2*、*Assumption 1*、*Algorithm 1*、*Appendix B*。*Eq. (4)* か *Equation (4)* のどちらかに揃える。

## 2. 要旨

**型（7 文前後、160 語）**：文脈 → ギャップ → 提案 → 仕組み → 保証の名前 → 実験の 1 文。数値は書かない。

- "[Object] has become a standard [tool / model] for [task], largely because it [key property]. Yet [existing analysis] presupposes [assumption], which no longer holds when [setting]."
- "Existing [guarantees / methods] for [setting] are typically [failure A], [failure B], or [failure C]. In this paper, we address all three by [core idea]."
- "We introduce [Name] ([Abbrev.]), a [framework / algorithm] for [task] that does not require [costly prerequisite]."
- "Under [assumption], we prove that [object] is [sound and complete / strictly proper / identifiable]; without it, we show that [negative result]."
- "We show that [problem] is [hardness class] in general, and identify [structure] under which it can be solved in [polynomial / linear] time."
- 締め（実験がある場合）："Experiments on [synthetic and real data] confirm [the predicted behaviour / that the bounds are informative]." 理論だけの場合："Our results [recover … as a special case / open the way to …]."
- 避ける：性能の数値、*novel* の連発、*achieves*、"demonstrate the effectiveness of our approach" だけの締め、記号とレートの詰め込み、要旨の中の引用。

## 3. 序論：対象・ギャップ・問い

**対象（P1）**
- "[Task] under [condition] has a long history in [field A], [field B] and [field C]."
- "[Object] arises in settings ranging from [A] to [B]; handling it well matters both for [understanding] and for [decisions]."
- 要件から："In [application], a [system] should not only [soft desideratum] but also [hard requirement that must hold exactly]."

**系統とギャップ（P2–P3）**
- "Despite this body of work, [aspect] remains [poorly understood / unaddressed]."
- "Two issues remain open: [issue A], and [issue B]."
- "Most work on [area] assumes [a single prespecified model]. Yet this assumption is typically [untestable] in [setting], and conclusions drawn under it inherit this fragility."
- "[Soft approach] only pushes [property] in expectation; nothing prevents [undesired event] from receiving non-zero probability at test time."
- 文献の予想："Several works have suggested, implicitly or explicitly, that [claim] [cites]."

**問い**
- "This raises a basic question: does [object] [achieve property] by design, or only [weaker alternative]?"
- "So far, [concept] has been studied almost exclusively for [setting A]. Can it be carried over to [setting B], and at what cost?"
- 現象の名前："[Short description of the effect], a phenomenon we refer to as [term]."

## 4. 序論：答えと貢献

- "In this paper, we show that [claim] does not hold: [main result in one clause]."
- "We answer this question [affirmatively / negatively] [in full generality / under [condition]] (Theorem [k])."
- "We trace [undesirable behaviour] to [root cause], rather than to [the algorithm / the implementation]."
- "To this end, we introduce [formalism], which [adds / relaxes] [component] while retaining [desired properties]."
- "We first show that [intuitive scheme] can fail even when [favourable condition] holds, then identify [sufficient condition] under which it succeeds, and finally propose [improved scheme] that [weaker requirement]."
- 貢献（2–4 項目、各項目に番号）："Our contributions are as follows: (i) we formulate [object] (Section 3); (ii) we prove that [result] (Theorem 2); (iii) we [validate / illustrate] this on [setting] (Section 6)."
- 困難を目次に："In Section 4, we show that [problem] is [hardness class]. Section 5 shows that [surrogate] upper-bounds [target], which reduces the task to [tractable problem]; Section 6 then gives [algorithm] with [guarantee]."
- 頑健さ："[Procedure] remains valid as long as any one of [the K candidate assumptions] holds; the analyst does not need to know which one."

## 5. 準備：定義・仮定・不確実性

- 案内："In this section, we [recall / fix] [notation and background on …]."
- 記法で分ける："We write P for the distribution held by the learner and Q for the true, unobserved data-generating distribution; data are always drawn from Q, regardless of the learner's uncertainty."
- 定義の言い換え："Informally, [object] lets [agent] [do something]. Formally, …" / "Read informally, [definition] asks that [plain restatement]. A larger [parameter] means a stronger form of [property]; letting [parameter] → [limit] recovers the exact [property], and [parameter] = [value] recovers [existing method]."
- 仮定："Assumption [k] ([short name]). [Statement.] Intuitively, this means [plain reading]; it may fail when [situation], in which case [consequence]."
- 仮定の弁護："Throughout, we assume [A1], [A2] and [A3], which are standard in [literature] [cite]. Assumption [k] restricts [what]; it also implicitly requires [condition], which may fail when [situation]."
- 仮定の強さの比較："Assumption [k] is weaker than [assumption of prior work] because [reason]; in particular, it allows [case] that [prior assumption] rules out."
- 小さな例："Consider [a small instance with k elements]. Under [existing formulation], [outcome]; intuitively, however, one would expect [different outcome]." / "We return to this example in Section [n]."
- 2 つの対象の食い違い："The following examples illustrate the issue: [two objects] agree on [A] yet differ in [B]."
- グラフ："Graphically, [intervention] corresponds to [operation on the graph]."

## 6. 定理の前後と証明の概略

**前**
- "Having defined [objects], we can now state our main result."
- "The next result shows that [quantity] factorizes as [structure]."

**後**
- "In words, Theorem [k] states that [plain consequence] provided that [condition]."
- "Theorem [k] essentially says that [plain claim]. In other words, the larger [quantity] is, the [stronger / weaker] [effect] becomes."
- "The practical consequence of Theorem [k] is that [plain-language implication]."
- "Theorem [k] indicates that, with [parameter choice], [algorithm] reaches [guarantee]. The bound has two terms: [term 1], which vanishes as [condition], and [term 2], which reflects [approximation error]."
- "When [parameter] is [extreme value], [our condition] reduces to [known result] \citep{…}, so our result recovers [known fact]."
- "To see what Theorem [k] buys, suppose [error] grows as O(T^α). Then [quantity] stays constant when α = 0 and degrades to [worst-case rate] when α = 1."
- "This may look at odds with [earlier result]. The tension disappears once one notes that [surrogate] can be a loose bound on [target] when [condition]."
- 強さの書き分け："This result should be read as [weaker interpretation] rather than [stronger interpretation]: [reason]."

**証明の概略**（UAI は本文に証明か概略を求める）
- "Proof sketch. We argue by [induction / contradiction] over [index]. The crucial step is that [property], which guarantees [conclusion]. The full proof is in Appendix [X]."
- "The proof proceeds in three steps. Step 1: … Step 2: … Step 3: …"
- "Proof highlights. We decompose [quantity] into [four] terms and bound each with [tool]."
- "Chaining [property A] (which contributes [factor]), [property B] (which contributes [factor]) and [property C] yields [bound]."

## 7. 否定的な結果・範囲・何が要らないか

- "A natural guess is that [benefit]. Theorem [k] shows that this fails in the worst case. The hard instances, however, require [pathological feature], so we restrict attention to [class]."
- "To see why [naive approach] fails, consider the following simple example, in which [setup]. The first equality follows from [reason], and the last from [reason]."
- "Taken together, these results show that [observed difficulty] is intrinsic to [model] rather than an artifact of [technique]."
- "As a constructive complement to [negative result], we provide [algorithm] whose cost is [linear in the output / matches the lower bound]."
- "Theorem [n] shows that the difficulty comes from two separate sources: [source A] and [source B]. This section deals with [source B]; [source A] is handled in Section [m]."
- 何が要らないか："Importantly, [method] does not require [costly prerequisite]; its only additional requirement is [mild requirement], which is cheap because [reason]."
- 何を保証しないか："Note that [our quantity] is defined on [proxy]; hence we do not claim that it bounds [target]. Rather, it serves as [weaker, supported role]."
- "Our closed-form expressions assume [simplification] for tractability; Appendix [X] indicates that [practical variant] behaves similarly."
- "[Guarantee] can fail to be exact in [k] situations, which we list together with why each is [rare / checkable in advance]."

## 8. 実験

- 目的："Our experiments aim to (i) check whether [prediction of Theorem k] holds on [data], and (ii) assess [practical behaviour]."
- 問い："We ask three questions: (1) does [claim 1] hold (Figure 2)? (2) does [component] recover [structure] (Figure 3)? (3) how much does [component] contribute (Table 1)?" / 各小節を "This answers RQ1 positively." で締める。
- 検証の設計："We chose these models because a reference posterior is available via [long MCMC], which allows a direct evaluation of [the uncertainty estimate]."
- 公平さ："For a fair comparison, every method receives the same budget of [function evaluations], and the hyperparameters of each method are tuned separately on [protocol]."
- ばらつき："Each configuration is repeated [N] times; we report [mean ± 2 standard errors / median and interquartile range]."
- 予測と確認："In line with Corollary [k], [observed trend] on [synthetic and real data], whereas [contrasting model] [contrasting trend]." / "These results match what Lemma [n] predicts: [observation], because [mechanism]."
- 対照："[Variant] is identical to our method except for [single design choice]; the gap between the two therefore isolates the effect of [design choice]."
- 優位の原因："The gain of [method] stems from [assumption the baselines need but the data violate]; when that violation is removed, the baselines perform on par with ours."
- 不利な結果："On [unfavourable regime], [method] underperforms [baseline], which indicates that its advantage depends on [property] rather than being universal." / "We draw two observations: (i) [main positive trend]; and (ii) no single method is best across all settings."
- 費用："Although [method] has lower theoretical complexity than [alternatives], our current implementation is slower in practice (Table [k]). This cost is not inherent to [method]: [reason]."

## 9. 結論・限界

- "In this paper, we [showed / introduced] [main point]. [One sentence on what this changes for the field or for practitioners]."
- "Nevertheless, our approach has [notable] limitations. First, [assumption] rules out [case]. Second, [step] can require [worst-case cost]. Finally, [risk]; we therefore recommend [practice]."
- "Our analysis is limited to [scope]; covering [extension] would require [new ingredient], which we leave to future work."
- "While our guarantees are established under [assumption], [evidence] suggests [broader applicability]; extending them to [setting] is left for future work."
- "Relaxing [condition] comes at the price of [cost] when [situation]."
- **LLM の使い方**（UAI 2026 は執筆を助ける汎用の道具として使ってよい。開示の節の決まりは無い。2027 年は未公開）：notes で、このスキルが下書きを書いたこと、原稿の LLM の関与（証明・実装など）の扱いを 2027 年の規定で確かめること、を著者に伝える。

## 10. 接続の言い回し（文頭、論文単位の件数、71 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 68 | 転回。1 段落に 1 回まで |
| While [X] / Although [X] / Despite [X] | 56 / 31 / 28 | 譲歩（要旨と序論のギャップの文に多い） |
| Given [X] / By [doing] / With [X] | 53 / 45 / 42 | 前提・手段 |
| Finally, / First, / Second, / Third, | 48 / 35 / 24 / 7 | 列挙（欠点と貢献で同じ順に） |
| In particular, / Specifically, / Concretely, | 46 / 41 / 6 | 具体化。定理の帰結を言う |
| Moreover, / Furthermore, / Additionally, / In addition, | 41 / 39 / 33 / 22 | 追加。同じ語を続けない |
| In contrast, / Unlike [X] / Instead, | 39 / 22 / 18 | 対比。関連研究の段落の締めに |
| Therefore, / Thus, / Consequently, / Hence, / As a result, | 37 / 35 / 27 / 21 / 10 | 帰結。推論でない所で *Hence* を使わない |
| In this paper, / In this work, | 32 / 22 | 提案の導入。1 回だけ |
| To address [X] / To this end, | 30 / 16 | 課題 → 対処 |
| Notably, / Interestingly, / Importantly, | 27 / 14 / 10 | 強調。多用しない |
| In practice, | 24 | 理論から実務への翻訳 |
| Intuitively, / Formally, | 19 / 17 | 直観と形式化。対にして使う |
| Overall, / In summary, | 14 / 8 | まとめ |
| Nevertheless, / Nonetheless, | 11 / 3 | 限界を認めた後の切り返し |
