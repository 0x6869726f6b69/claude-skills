# AISTATS フレーズ集：働き（move）ごとの型

精読 40 本から構造だけを抜き出して書き直した型。`[...]` がスロット。原文の文はそのまま写していない。数字は論文の割合（86 本）か、精読の本数。

## 目次

1. 引用と参照の書式
2. 要旨
3. 序論：対象・欠点・問い
4. 序論：提案と貢献
5. 設定・準備（両方の読者へ）
6. 定理の前後
7. 仮定・範囲・比較
8. 実験
9. 結論・限界・AI Use Statement
10. 接続の言い回し（文頭、論文単位の件数、86 本中）

---

## 1. 引用と参照の書式

- 著者・年：`\citet{smith2020}` → Smith et al. (2020) を主語に、`\citep{smith2020}` → (Smith et al., 2020) を文末に。採択版は著者・年が必須。
- 最も近い 1–2 本は主語にする："The work closest to ours is \citet{X}, which [what it does]. It relies on [limitation]; [our method] instead [advantage]."
- まとめて挙げるときは代表 2–3 本と総説："… (see, e.g., \citealp{A, B}, and the survey of \citealp{C})"。
- 定理の番号まで引く："… by Theorem 3.1 of \citet{X}"。
- 参照は略さない：*Section 3*、*Figure 2*、*Table 1*、*Equation (4)*、*Theorem 2*、*Assumption 1*、*Appendix B*。

## 2. 要旨

**型（7 文前後、160 語）**：文脈 → 欠点 → 提案 → 仕組み・結果の種類 → 実験の 1 文。

- "[Object] is a [standard / widely used] tool for [task], yet [its key property] remains poorly understood."
- "Existing approaches either (1) [limitation 1] or (2) [limitation 2]. We propose [method], which (1) [remedy 1] and (2) [remedy 2]."（欠点と対処に同じ番号）
- "In this paper, we analyze [property] of [method] under [structural condition]. Namely, we show that (i) [result 1] whenever [condition 1], and (ii) [result 2] when, in addition, [condition 2]."
- "Prior work attains [rate A] only for [weaker target]; we obtain [rate B] for [stronger target], which is optimal up to [factor]."（理論でレートを書くなら比較の形で）
- "Under mild assumptions, [hard task] turns out to be as statistically easy as [simple task]."
- "Our key technical ingredient is [a reduction from X to Y / a refined linearization]."（証明の要の 1 文。理論の論文）
- 締め："We demonstrate [what] on [simulated and real data / k benchmark tasks]." / "These results [question the assumption that … / give practitioners a rule for …]."
- 避ける：実験の数値の羅列、*novel* の連発、"Theoretical and experimental results demonstrate the effectiveness of our approach." のような中身の無い締め。

## 3. 序論：対象・欠点・問い

**対象と重要さ（P1）**
- "[Object] arises in settings as diverse as [domain A] and [domain B]; handling it well matters both for [understanding] and for [prediction / decisions]."
- "A key challenge in [area] is to [goal] when [complication]."

**欠点（P2）**
- "The standard approach to [task] is to [approach] \citep{…}. This works when [easy regime], but it [degrades / breaks down] when [hard regime] because [mechanism]."
- "Unfortunately, [existing method] suffers from [N] limitations. Firstly, … Secondly, … Finally, …"（受賞の学生論文の型）
- "Moreover, [step] requires [costly operation], which makes [training / sampling] [slow / hard to implement]."
- "Several studies observe that [empirical regularity], while others report cases where [failure]. What is missing is a theory that accounts for both."

**問い（P3）**
- "Whether [resource] can [provably] improve [target] under [complication] has, to our knowledge, not been settled. We ask: [one-line question]?"
- "We organize our study around two questions: (RQ1) When does [component] improve [method]? (RQ2) Can [technique] replace [property]?"
- "Two lines of work address [problem]: [line A], which offers [strength A] but lacks [property], and [line B], which guarantees [property] but cannot exploit [strength A]."
- "Contrary to common practice, we find that [simple method], once [small correction] is applied, performs on par with [strong baselines]."

## 4. 序論：提案と貢献

- "In this work, we relax this assumption by formulating [new setting], in which [the single difference from the existing setting]."
- "We revisit [existing method] \citep{…}, which [one-line property], and show that [one modification] makes it [valid / applicable] for [new object]."
- "We study [problem] from a(n) [axiomatic / learning-theoretic / probabilistic] point of view: instead of [usual object], we work with [alternative object]."
- "Our first main result concerns [quantity 1]: if [condition], then [conclusion] (Theorem 1). Our second main result extends this to [quantity 2] under [condition 2] (Theorem 3)."
- "Without [extra information], no algorithm can beat [baseline] in the worst case (Theorem 1); given [information], [method] achieves [problem-dependent guarantee] (Theorem 2)."（否定と肯定の対）
- 箇条書きにするなら 2–4 項目で、各項目に節・定理："Our contributions are as follows: (i) we formulate [object] (Section 2); (ii) we prove that [main result] (Theorem 2); (iii) we [validate / illustrate] this on [setting] (Section 5)."
- 代償を先に認める："[Method] adds [cost] per iteration; since [reason], this overhead is small in practice (Section 4.2)."
- 範囲："Our scope is complementary: we study [object] in the regime where [condition]. We do not address [neighboring question] here."

## 5. 設定・準備（両方の読者へ）

- "Notation. We write [symbols] for …; [features (or predictors)] are denoted by …"（用語の併記）
- "Informally, [concept] means that [one-sentence meaning]. Formally, we define it as follows."
- "[Definition 1] … In other words, [plain restatement]."（測度論・確率論の定義の直後）
- "From a statistical viewpoint, [quantity] is a [known discrepancy / estimator / test statistic]; from a learning viewpoint, it plays the role of [regularizer / loss]."
- "[ML mechanism] can be read as [statistical concept]: [one-sentence correspondence]."（注意機構＝重みつきの pooling、など）
- "[Term], also known as [term in the other community], …"
- "Throughout, we assume that [data-generating model]; the target of estimation is [estimand]."

## 6. 定理の前後

**前**
- "The next result shows how [method] exploits [structure] of [object]."
- "We make this intuition precise in the following theorem, whose proof is deferred to Appendix [X]; Figure [N] illustrates it for [simple case]."
- "Having defined [objects], we can now state our main result."
- 観察から："Figure 1 suggests that [pattern]. We now formalize this observation."

**後**
- "In words, Theorem [k] states that [plain-language consequence] provided that [condition]."
- "Theorem [k] shows that [complex quantity] is controlled by [simple quantity]. Hence, any [component] with [property] yields [conclusion]."
- "Intuitively, [component] [what it does], which is why [phenomenon] occurs."
- "Notably, this improves the best known [guarantee] for [problem] by a factor of [f]."
- "This is reassuring: when [special condition], [our result] recovers [known result] \citep{…}; the difference lies in [new element]."
- "Unlike [prior result], which holds only as [n] → ∞, our statement is exact for every finite [n]."
- "This result gives a theoretical basis for [practical procedure], which so far rested only on empirical evidence."

**証明の案内**
- "The proof combines [ingredient A] with [ingredient B]; all details are in Appendix [X]."
- "The proof uses a [charging / change-of-measure / contradiction] argument: [one-sentence key step]."
- "The proof proceeds in three steps: (i) …, (ii) …, (iii) …. The crux is to control [three quantities] simultaneously."（証明の地図）

## 7. 仮定・範囲・比較

- "Assumption [k] is mild: it covers [standard examples] and is common in the analysis of [method class] (see, e.g., \citealp{…})."
- "We need [assumption] to invoke [known result]. We expect the conclusion to extend to [broader case], but Theorem [k] does not cover it."
- "A natural guess is that [intuitive benefit]. Theorem [k] shows that this fails in the worst case. The hard instances, however, require [pathological feature], so we restrict attention to [class]."
- "Because we do not assume [strong condition], we cannot expect [stronger guarantee]; we instead establish [weaker guarantee]."
- "[Method / bound] is sound but not [complete / tight] in general: [source of looseness] introduces [degree], which grows with [factor]."
- "One might worry that [failure mode]. In this case, [behavior / remedy], as we show in Appendix [X]."
- "This may appear to contradict \citet{X}, who report [finding]. It does not: [reason]."
- 比較表のキャプション："Comparison with prior work. Columns list the assumptions on [A], [B] and [C] and what can be recovered; our results (last rows) require [weaker condition]."

## 8. 実験

- 位置づけ："Our experiments are not designed as a benchmark; they test the prediction of Section [N] that [expected behavior]."
- "We first use a [synthetic / controlled] setting to isolate [mechanism / baseline failure], and then evaluate on [real data] from [domain]."
- 予測と確認："We expect [prediction]. As expected, … In contrast, …" / "Consistent with Theorem [k], [observed trend]."
- ばらつき："We report the mean and standard error over [K] random seeds; methods whose [interval] overlaps that of the best method are highlighted."
- ベースライン："We compare against [baselines], which cover [families]; we leave out [method] because [concrete reason]."
- 負けた条件："[Baseline] is best on [subset], which we attribute to its [parametric assumption / inductive bias]; [method] makes no such assumption, which costs little on [simple data] and pays off on [complex data]."
- 制御した失敗："We construct an instance in which [baseline mechanism] has no signal for choosing [correct option]; there, [baseline] rarely succeeds, whereas [method] consistently does."
- 理論の外："Our guarantees concern the [worst-case / asymptotic] regime; here we examine how [method] behaves under [realistic conditions] that the analysis does not cover."

## 9. 結論・限界・AI Use Statement

**結論**
- "In this paper, we [showed / proposed] [main point]. [One sentence on what this means for the field or for practice]."
- "In practice, we recommend [method] when [condition]; conceptually, our results question the assumption that [received view]."

**限界・未解決**
- "This work has two limitations. First, [limitation]; [possible remedy]. Second, [limitation]."
- "Our analysis is limited to [scope]; covering [extension] would require [new ingredient], which we leave to future work."
- "Whether [algorithm] is optimal remains open; nonetheless, it already yields [new result] for [important subclass]."
- "These observations are preliminary evidence that [claim], although a complete characterization is left for future work."

**AI Use Statement**（AISTATS 2027 で必須。参考文献の直前、番号なしの節。ページ数に数えない）
```latex
\section*{AI Use Statement}
In this work, we used generative AI tools for [tasks with required disclosure, e.g., assisting in the
writing of the proof of Theorem 2 and implementing the baseline]. We did not use them for [other
tasks with required disclosure], and [remaining tasks] do not apply to this work. We additionally used
them for [tasks with recommended disclosure, e.g., drafting and editing parts of the text]. All
AI-assisted work was reviewed by the authors: [concrete checks, e.g., two authors checked the proof
line by line; the code was verified with unit tests]. We take full responsibility for the content of
this paper, including any text, claims or code produced with the help of these tools.
```
- 生成 AI を使わなかったなら："No generative AI tools were used in this work."
- このスキルが下書きを書いたら、「論文の一部の下書き・推敲」（開示を勧める使い方）として書く。原稿に LLM の関与（証明・実装・実験の設計）があれば、開示が必須の使い方として具体的に書く。

## 10. 接続の言い回し（文頭、論文単位の件数、86 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 81 | 転回。1 段落に 1 回まで |
| While [X] / Although [X] / Despite [X] | 72 / 27 / 23 | 譲歩（要旨と序論の欠点の文に多い） |
| Given [X] / By [doing] / With [X] | 64 / 59 / 54 | 前提・手段 |
| In particular, / Specifically, / Concretely, | 60 / 47 / 9 | 具体化。定理の帰結を言う |
| Finally, / First, / Second, / Third, | 59 / 44 / 27 / 9 | 欠点・貢献・証明の段階の列挙（欠点と貢献で同じ順に） |
| In contrast, / Instead, / Unlike [X] | 48 / 17 / 15 | 対比。関連研究の段落の締めに |
| Thus, / Therefore, / Hence, / Consequently, / As a result, | 47 / 41 / 26 / 29 / 20 | 帰結。推論でない所で *Hence* を使わない |
| Moreover, / Furthermore, / Additionally, / In addition, | 45 / 44 / 35 / 32 | 追加。同じ語を続けない |
| In this paper, / In this work, | 39 / 32 | 提案の導入。1 回だけ |
| In practice, | 26 | 理論から実務への翻訳 |
| Notably, / Importantly, / Interestingly, | 25 / 20 / 16 | 強調。多用しない |
| Formally, / Intuitively, | 20 / 19 | 形式化と直観。対にして使う |
| To address [X] / To this end, | 18 / 16 | 問題 → 対処 |
| Nevertheless, / Nonetheless, | 13 / 9 | 未解決を認めた後の切り返し |
| Overall, / In summary, | 17 / 12 | まとめ |
