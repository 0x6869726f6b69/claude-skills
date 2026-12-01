# CVPR フレーズ集：働き（move）ごとの定型句と型

中身は 2 種類。

- CVPR 2025・2026 の最高評価論文 60 本の本文で数えた定型句（件数つき）。
- 精読した 40 本から、構造だけを抜き出して書き直したテンプレート。

**ここにあるのは、多くの論文に共通する定型句と、特定の論文の文ではない「型」だけ。** 論文の文を写さないこと。CVPR は IEEE の規定で剽窃を扱う。

表記：

- `[...]` は埋めるスロット、`{A | B}` はどちらか。
- 〔N 本〕は、その句を含む論文の数（60 本中。1 本で何度使っても 1 と数える）。
- 引用は番号の `\cite{x}` → [12]。主語にするときは「手法名か著者名 + [n]」にし、裸の "[12] show" を避ける。参照は `\cref` の Fig. / Tab. / Sec. / Eq.。

## 目次

1. 要旨
2. 序論
3. 関連研究
4. 手法
5. 実験
6. 結論・限界
7. 接続の言い回し（頻度表）
8. 図表の参照

---

## 1. 要旨

**S1–S2 文脈・限界**

- `[Approach] has advanced [task] by [mechanism]. Despite its success, it struggles with [specific condition], where [phenomenon A] and [phenomenon B] coexist.`
- `[Task] aims to [goal]; yet it remains unclear whether [model family] can [capability] under [realistic condition].`
- `Existing [methods] either [fail at property A] or achieve [A] only at the cost of [resource B].`
- `[Methods] face a fundamental trade-off: [option A] is [efficient] but [flawed], while [option B] is [accurate] at the cost of [resource].`

**S3–S4 洞察・提案**〔we introduce 55 本、we propose 50 本、we present 40 本、our key insight 10 本〕

- `We present [Name], a [type] that reformulates [task] as [new process].`
- `Rather than [conventional one-step operation], [Name] [does X] through [Y], which enables [benefit] while keeping [property].`
- `We show that [nuisance factor] strongly affects [quantity], and that this cannot be remedied by [obvious fix].`
- `To address this, we introduce [Name], a {training-free | single-stage | feed-forward} [type] that [core operation] without requiring [costly ingredient].`

**S5–S6 仕組み・結果・意義**

- `At its core is [component], which [function]; [second component] then [function].`（部品は 1–2 個、働きで）
- `On [N] benchmarks spanning [domains], [Name] [improves metric] over the strongest baseline while [cost claim].`
- `Concretely, [Name] allows a [smaller / cheaper] [model] to surpass a [k]× larger [counterpart] on [benchmark].`
- `Code will be released.`（投稿版はリンクを書かない）

最高評価の要旨で少ない形（`style.md` 1.1）："we propose"、"enhance"、"achieves"、文頭の "However,"、"Extensive experiments demonstrate the effectiveness/superiority"、コードの URL。

## 2. 序論

**P1 タスク・重要性**〔"in recent years" で始める序論は 58 本中 4 本〕

- `[Task] has become central to [application A], [application B], and [application C] [refs]. Yet [process] still takes [concrete cost] for [typical setting].`
- `[Task] refers to [definition], where [key requirement] is essential.`
- `[Systems] are increasingly expected to [capability], typically by [mechanism] [refs].`

**P2 系統と限界・課題の予告**〔However, 59 本、While 44 本、Despite 30 本〕

- `[Field] methods can be broadly grouped into [N] families: [family A] [refs], [family B] [refs], and [family C] [refs].`
- `Most existing approaches [do X] [refs], which rests on the assumption that [assumption]. In [our setting], however, this assumption fails because [mechanism].`
- `However, existing [methods] suffer from two key problems. First, [named problem 1]: [one-clause mechanism]. Second, [named problem 2]: [one-clause mechanism].`
- `Compared with [related task], [our task] is harder because [property]. Two challenges follow: (i) [challenge 1]; and (ii) [challenge 2].`
- `Methods based on [family 1] [strength] but [weakness], whereas [family 2] [strength] but [weakness]. A method that is [P], [Q], and [R] at the same time is still missing.`
- `However, a high [headline metric] can conceal [failure mode]: [symptom 1], or [symptom 2].`

**P3 gap の証拠・問い**

- `As Fig. [k] shows, [intermediate output of prior methods] remains [defect], and under [hard condition] it [fails completely].`
- `To see why [regime] matters, Fig. [n] plots [quantity] for [existing methods]: [observation].`
- `On [dataset], [x]% of [items] [exhibit bias / overlap], so [evaluation / training] built on them cannot [goal].`
- `To understand why this happens, we examine [quantity] during [phase] (Fig. [k]). We find that [regularity], which suggests that [cause].`
- `We call this quantity [term], defined as [definition]. Existing remedies such as [A] or [B] change [surface quantity] but leave [term] unchanged.`
- `A straightforward remedy is to [naive approach]. However, [reason], so [consequence].`
- `These observations raise a natural question: can [we] [achieve goal] without [costly component]?`
- `In this work, we ask: rather than [direct approach], can we [reformulated approach]?`
- `We identify a specific failure mode, [named phenomenon], in which [model family] [wrong behavior] (Fig. [n]). We argue that it arises from two limitations. First, [limitation A]. Second, [limitation B].`

**P4 洞察・提案**〔To address 43 本、In this paper, 27 本、In this work, 26 本、To this end, 11 本〕

- `Our key insight is that [structural property of the problem]. As a result, [standard practice] wastes [resource], especially when [condition].`
- `Our approach rests on a simple observation: although [resource A] is scarce, [resource B] is plentiful, so [B] can [role].`
- `To answer this question, we propose [Name], a [category] that [core mechanism] and thus [benefit].`
- `The key idea, illustrated in Fig. 1, is to [core operation] such that [desired property] is preserved.`
- `For the former, [component 1] [action]; for the latter, [component 2] [action].`（課題と部品を対応させる）
- `However, even with [component 1], [second difficulty] remains: [cause]. We therefore introduce [component 2], which [action].`

**貢献の箇条書き**〔contributions 51 本、In summary, 16 本〕

- `In summary, our contributions are as follows:`
  - `We {identify | define} [problem] and {build | collect} [resource] of [size].`
  - `We propose [component], which [function] via [mechanism], enabling [benefit].`
  - `Experiments on [benchmarks] show that [Name] [specific effect], while [cost / efficiency claim].`（最後の項目は検証にする）
- 「SOTA を達成した」だけの項目にしない。各項目に「何が新しいか」と「何をもたらすか」を入れる。

## 3. 関連研究

- `**[Topic].** [Category] methods [3, 7, 12] [what they do]. While these methods [achieve X], they remain limited to [narrow case]. In contrast, our approach [does Z] without requiring [Y].`
- `[Method A] [n] [does X]; [Method B] [m] [does Y]; and [Method C] [k] [does Z]. None of them, however, [addresses specific issue].`
- `Our approach is closest to [Method] [n]; the difference is that, rather than [their choice], we [our choice], which [benefit].`
- `[Our component] can be viewed as a [new-setting] variant of [known strategy] [n] commonly used in [area].`
- `In contrast to these works, which aim to [goal X], [Name] is designed to [goal Y].`
- `[Line of work] motivates our [design choice]: [one-clause reason].`（関連研究で設計の理由を兼ねる）

## 4. 手法

**冒頭・全体図**〔"in this section, we" 9 本、Given 40 本〕

- `Given [inputs], our goal is to [output]. We split this into two subproblems, [A] (Sec. [x]) and [B] (Sec. [y]). Fig. [k] gives an overview.`
- `The analysis above identifies [component] as the main bottleneck. Our key idea is to [remove / mitigate it] by [mechanism] (Fig. [n]).`

**設計の理由**〔Unlike 31 本、Instead, 15 本、Intuitively, 7 本〕

- `Ideally, one would [simple design]. In practice, this causes [problem]. We therefore [alternative], which also [side benefit].`
- `A natural alternative would be to [naive alternative]. This, however, would require either [cost A] or [cost B], both of which [undesirable consequence].`
- `The standard [pipeline] uses a single [parameter] for both [role A] and [role B]. This is reasonable for [easy case], but fails for [hard case], where the two roles conflict.`
- `Unlike previous methods [n] that [act on X], our approach [acts on Y], which gives a more [direct / stable] way to [effect].`
- `We use [design choice] because [property of data or model]; with [alternative], [failure mode] would occur.`
- `To prevent [failure mode], we add [term / module], which [mechanism of effect].`
- `In simple terms, [one-sentence plain restatement of the mechanism].`

**位置づけ・条件**

- `Note that setting [hyperparameter] to [extreme 1] recovers [known method 1], while [extreme 2] recovers [known method 2]; [hyperparameter] thus controls the trade-off between [A] and [B].`
- `[Prior method] is a special case of [Name] when [parameter] = [value]; hence [Name] can be initialized from its pre-trained weights.`
- `**Remark.** Provided that [assumption] holds, [formulation] returns [optimal solution]; the proof is in Sec. [x] of the supplementary material.`
- `While [borrowed technique] is not the main contribution of our work, it provides [benefit] in [setting] (Fig. [n]).`

## 5. 実験

**設定・公平性**〔we evaluate 33 本、we compare 27 本、we use 31 本〕

- `**Implementation details.** We train [Name] for [N] iterations on [K] [GPU]s with [optimizer] and a learning rate of [lr]; training takes about [h] hours. Further details are in the supplementary material.`
- `For a fair comparison, all methods use the same [backbone / resource / protocol]. We leave out [family], because [it requires X / does not report Y].`
- `Since few methods target [task] directly, we also compare with representative approaches from [k] related lines: [line 1], [line 2], and [line 3].`
- `We report [metric A] rather than [metric B], because [B] rewards [property], which is not the goal of [our task].`
- `We design experiments to answer three questions: (1) Does [Name] [main claim]? (Sec. [x]) (2) Does it generalize to [setting]? (Sec. [y]) (3) Does [component] behave as intended? (Sec. [z])`
- `Due to the cost of [evaluation], we use [reduced protocol]. To verify its fidelity, we compare it with [full protocol] in Fig. [n] and observe [consistent trend].`

**結果の語り**〔as shown 42 本、In contrast, 42 本〕

- `As shown in Tab. [n], [Name] raises [metric] from [value] ([best baseline]) to [value] on [dataset], indicating that [mechanism] matters most when [condition].`
- `Compared with [strongest baseline], [Name] lowers [metric 1] and [metric 2] by [a]% and [b]% and runs [c]× faster ([hardware]).`
- `The gap widens on the hardest cases: on [difficult subset], [Name] improves by [x]%, against [y]% on the full set.`
- `In [row / region], [baseline] [failure], whereas [Name] [correct behavior].`（定性比較は、どの手法がどこでどう失敗するかを言う）
- `Key observations are as follows. First, [observation]. Second, [observation]. Finally, [our result and why].`
- `**[Finding stated as a claim].** As shown in Tab. [n], [evidence]. This suggests that [interpretation].`（発見を見出しにする）

**反論への先回り・なぜ効くか**

- `To ensure that the gains are not due to [confounder], we give [baseline] the same [tuning / treatment]. This raises it to [value], which still falls short of ours ([value]).`
- `Because [our method relies on property P], one could suspect that [alternative explanation]. We test this by [targeted experiment]; [result] shows that the gain comes from [our mechanism].`
- `**Does [gain] come only from [external resource]?** Three observations suggest otherwise. First, … Second, … Third, …`
- `Since [operation] already suppresses [effect], we expect [metric] to stay on par with [baseline] unless our change introduces side effects; the results confirm that it does not.`（予想を先に書く）
- `Comparing [variant] with [full model] isolates the source of the gain: with [oracle input], the two perform similarly, whereas without it, [component] raises [metric] from [a] to [b].`
- `Starting from [baseline] ([value]), adding [component 1] gives [+Δ] and adding [component 2] a further [+Δ], so the components are complementary.`
- `We hypothesize that this stems from [cause]. This hypothesis is supported by [independent observation].`

**負け・トレードオフ**

- `[Baseline] is slightly better in [metric] ([a] vs. [b]); we attribute this to [reason], since [metric] mainly reflects [property].`
- `We observe a slight drop in [metric] compared with [method], but at a [k]× speedup; against its [matched-cost variant], we improve by [margin].`
- `[Competitor] attains lower [cost] when [setting], because it [reason]. In comparison, our method [advantage 1], [advantage 2], and [advantage 3].`

## 6. 結論・限界

**結論**〔"in this paper, we" 16 本（結論の冒頭）、future work 27 本、We hope 9 本、We believe 7 本〕

- `We presented [Name], [one-line description]. [Mechanism in one sentence]. [Main result in one sentence].`
- `More broadly, our results suggest that [general lesson].`
- 新しい結果・新しい数値を結論で初めて出さない。2 文だけの結論や、"useful to the entire community" のような空疎な締めにしない。

**限界**（結論の中の `\paragraph{Limitations.}` で 2–3 文。2026 年は推奨され、査読者がプラスに評価する）

- `**Limitations.** [Name] assumes [condition], which may not hold in [domain]. [Workaround] partly addresses this; [extension] is left for future work.`
- `A limitation of [Name] is that it targets [scope] and does not model [phenomenon]; extending it to [broader case] is a natural next step.`
- `This limitation stems from [external constraint, e.g., current hardware] rather than from the approach itself.`
- 手法の節で置いた前提を、限界でもう一度挙げる（前提と限界を対応させる）。中身の無い限界（"We currently provide one implementation"）は書かない。

**社会的影響**（人・顔・監視・生成の研究で 1–2 文。60 本中 0 本だが、規定は大きな害がありうる研究に議論を求める）

- `Because [Name] can [capability], it could be misused for [harm]; we [mitigation].`

## 7. 接続の言い回し（文頭、論文単位の件数、60 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 59 | 転回。1 段落に 1 回まで |
| Specifically, | 48 | 具体化。多用しない（p90 で 1.4 / 1,000 語） |
| Recent [X] | 46 | 系統の導入 |
| While [X] / By [doing] | 44 / 44 | 譲歩・対比 / 手段 → 結果 |
| To address [X], | 43 | 問題 → 対処（*To this end,* の 11 本より多い） |
| In contrast, | 42 | 対比（関連研究の締めと、結果の比較） |
| Given [X] | 40 | 前提・入力の導入（手法の冒頭） |
| Although | 36 | 譲歩 |
| Finally, | 35 | 列挙・手順の締め |
| Therefore, / Consequently, / Thus, / As a result, | 33 / 20 / 20 / 13 | 帰結 |
| Unlike [X] | 31 | 差分 |
| Additionally, / Furthermore, / Moreover, / In addition, | 31 / 27 / 25 / 23 | 追加。同じ語を続けない |
| Despite [X] | 30 | 譲歩（序論の gap） |
| First, / Second, / Third, | 28 / 23 / 9 | 列挙 |
| Notably, | 25 | 強調。1 本に数回まで |
| In summary, | 16 | 貢献の導入 |
| Instead, | 15 | 代案（素朴な案の後） |
| Overall, / In particular, | 15 / 15 | まとめ / 特定 |
| Formally, / Concretely, | 14 / 11 | 形式化・具体化 |
| Inspired by [X] | 12 | 着想 |
| In practice, | 10 | 理論・設計から実装へ |
| Intuitively, | 7 | 式の後の言い直し |
| Interestingly, / Surprisingly, | 4 / 2 | 少ない。発見に 1 回まで |

## 8. 図表の参照（論文単位の件数、60 本中）

| 形 | 本数 |
| --- | --- |
| Fig. / Figure | 41 / 26 |
| Tab. / Table | 25 / 39 |
| Sec. / Section | 23 / 16 |
| Eq. / Equation | 24 / 1 |
| as shown in … | 42 |

- `\cref{fig:x}` → Fig. 3、文頭の `\Cref{fig:x}` → Figure 3。表は `\cref` で Tab.、文頭で Table。1 本の中で、この規則のまま統一する。
- 補足資料は "Sec. [x] of the supplementary material" と節まで指す。"Please refer to the supplementary material for more details." だけで済ませない。
