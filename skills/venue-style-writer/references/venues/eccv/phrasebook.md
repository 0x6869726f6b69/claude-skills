# ECCV フレーズ集：働き（move）ごとの定型句と型

中身は 2 種類。

- ECCV 2026 の最高評価論文 60 本の本文で数えた定型句（件数つき）。
- 精読した 40 本から、構造だけを抜き出して書き直したテンプレート。

**ここにあるのは、多くの論文に共通する定型句と、特定の論文の文ではない「型」だけ。** 論文の文を写さないこと。ECCV は Springer の規定にもとづいて剽窃（自己剽窃を含む）を iThenticate で検査する。

表記：

- `[...]` は埋めるスロット、`{A | B}` はどちらか。
- 〔N 本〕は、その句を含む論文の数（60 本中。1 本で何度使っても 1 と数える）。
- 引用は番号の `\cite{x}` → [12]。主語にするときは「手法名か著者名 + [n]」にし、裸の "[12] show" を避ける。参照は Fig. / Tab. / Sec. / Eq. の略形。

## 目次

1. 要旨
2. 序論
3. 関連研究
4. 手法
5. 実験
6. 結論・限界
7. 接続の言い回し（頻度表）

---

## 1. 要旨

**S1–S2 文脈・限界**

- `[Model family] achieve strong [capability], yet their ability to [target ability] remains limited, especially when [condition].`
- `[Approach family] performs well on [A] yet falls short on [B], which depends on [capability].`
- `Recent work addresses this by [technique]. However, we observe that [standard practice] leaves [resource] underused, because [models] tend to rely on [shortcut].`
- `Existing [methods] either [cost 1] or [cost 2], which limits [practical use].`

**S3–S4 観察・提案**〔our key insight 11 本、we introduce 54 本、we propose 50 本（1 本あたり 1–2 回）〕

- `Our key observation is that [object] already carries [information] that [current methods] discard.`
- `We reformulate [problem] as [other problem], so that [target quantity] can be read off directly from [output].`
- `Rather than [predicting X], [Name] predicts [Y], which reduces [hard sub-problem] to [easier sub-problem].`
- `We introduce [Name], a {training-free | single-stage | feed-forward} [type] that [core idea] instead of [conventional practice].`
- `Our initial experiments reveal that naively [applying Name to standard data] leads to [failure]; to address this, we introduce [second component].`

**S5–S6 結果・意義**

- `On [N] benchmarks, [Name] {improves [metric] by [X] over | matches} the strongest baseline while running [k]× faster.`
- `These results show that [principle] is key to [goal], and point toward [direction].`
- `Code and data will be released.`（投稿版はリンクを書かない）

## 2. 序論

**P1 タスク・重要性**

- `[Task] is a central problem in [field], with applications in [application 1] and [application 2].`
- `[Concept] is essential to [goal].`（短い命題から入る）
- `[Sensor / model] [general fact]; this makes it attractive for [setting], but [constraint].`

**P2 系統ごとの欠落**〔Despite 38 本、However, 57 本、While 49 本〕

- `Most existing pipelines first [step 1] and then [step 2]. This design is simple, but it incurs [cost 1] and [cost 2].`
- `Existing remedies fall into two camps, each with its own trade-off: [camp A] [achieves X] but [cost]; [camp B] [achieves Y] but [cost].`
- `Despite their diversity, these methods share a common assumption: [assumption].`
- `None of these lines of work uses [resource already available], even though it speaks directly to [difficulty].`
- `In particular, [current methods] break down in three recurring situations where [cue] is unreliable: (i) …, (ii) …, and (iii) … (Fig. 1[x]).`
- `Yet [signal A] is least reliable precisely when [quantity B] matters most: [concrete reason].`

**P3 問い・観察・反論**

- `This approach appears promising, yet a basic question remains open: does [component] actually [help], or is it largely ignored?`
- `Surprisingly, we find that under [common practice], [component] brings little gain and can even hurt [performance] (Fig. 1).`
- `A common concern is that [design choice] is too [costly] for [setting]. In practice, this is not the case: [quantitative fact] (Fig. 1).`
- `This leads to a natural question: can [constrained setting] still [reach goal]? We find that it can, despite [obstacle].`
- `We attribute this [failure] to a phenomenon we call [Name]: [component A] [does X], but [component B] undoes it as [pressure] increases.`

**P4 提案・貢献の種類**〔To address 41 本、In this work 22 本〕

- `To address this, we introduce [Name], which [core mechanism] and requires no [costly ingredient].`
- `Extending [prior paradigm] to [new setting] faces three challenges: (i) …; (ii) …; (iii) …. We address them with [component 1], [component 2], and [component 3], respectively.`
- `Our contribution is not [contribution type A]. Instead, we [contribution type B] and show that [result].`
- `Since learning [X] calls for [supervision] that current datasets rarely provide, we build [resource] from [source] by [procedure].`

**貢献の箇条書き**〔contributions 52 本、In summary 16 本〕

- `In summary, our contributions are threefold:`
  - `We [identify / propose / introduce] [artifact], [one-clause role], enabling [benefit].`
  - `We [design / develop] [component] that [mechanism], and show that it [measured outcome].`
  - `Experiments on [benchmarks] show that [Name] [result], {achieving state-of-the-art [metric] | running [k]× faster than [baseline]}.`（最後の項目は検証にする）

## 3. 関連研究

- `**[Topic].** [Category] methods [3, 7, 12] [what they do]. While these methods [achieve X], they share [limitation Y]. In contrast, our approach [does Z].`
- `These methods [achieve A] but do not [B], which our setting requires.`
- `The work closest to ours is [Method] [n], which [does X] under [restriction]; we lift this restriction by [Y].`
- `Our [design] is closely related to [Method] [n], but differs in that we [key difference], which leads to [consequence].`
- `In contrast to [convergence in neighboring fields], [our field] remains dominated by [specialized designs], which help in [regime A] but may become a limitation in [regime B].`
- `Concurrent work [n] also [shared element]; unlike it, we [difference].`

## 4. 手法

**冒頭・全体図**〔Given 47 本、We first 32 本、Following 21 本〕

- `Given [input], our goal is to [output]. Fig. [k] gives an overview: we first [step] (Sec. [a]), then [step] (Sec. [b]), and finally [step] (Sec. [c]).`
- `Following [Method] [n], we [starting point].`
- `We start from [base model] and modify only [component].`

**設計の理由**

- `A straightforward option is to [simple approach]. When [condition] holds, however, this either [failure 1] or [failure 2] (Fig. [n]), since the error originates in [root]. We therefore [design choice].`
- `One might simply [obvious alternative]. However, [why it fails]. Our formulation instead [constraint that prevents the failure].`
- `We observe that [default component] often fails to [property], especially [condition] (Fig. [n]). To remedy this, we [design], which [mechanism].`
- `[Previous stage] still leaves [defect]; we address it with [component].`（前の段の欠点で次の小節を始める）
- `These considerations suggest that an effective [X] should (i) …, (ii) …, and (iii) ….`
- `The two terms play complementary roles: [A] limits how much [X] changes at each step, whereas [B] limits where [X] can eventually go.`
- `Note that [quantity] is not a measure of [misreading]; rather, it captures [intended meaning].`
- `[Design choice] is read off [diagnostic] rather than tuned, so selecting it is a one-time cost, not a search.`
- `We assume [assumption]; the resulting error is small unless [condition] (Sec. [x] of the supplementary material).`

**問いで次へ渡す**

- `The next question is how to choose [design variable] so that [requirement 1] while [requirement 2]. We answer this in Sec. [k].`
- `**Why [X]?** [One-sentence reason grounded in an observation].`（問いの小見出し）

## 5. 実験

**設定・公平性**〔we evaluate 42 本、we train 23 本、we report 19 本〕

- `**Implementation details.** We train [Name] for [N] iterations on [K] [GPU]s with [optimizer] and a learning rate of [lr]; training takes about [h] hours.`
- `To rule out a data advantage, we retrain [Baseline] on our training set and denote the result [Baseline*].`
- `For a fair comparison, all methods use the same [backbone / memory budget / training data].`
- `[Metric] is fragile for [case] because [reason], so we instead match by [criterion].`

**結果の語り**〔As shown 44 本、These results 29 本、In contrast 48 本〕

- `On [benchmark], [Name] raises [metric] from [a] to [b] relative to the strongest baseline, [Baseline].`
- `[Name] runs at [x] FPS on a single [GPU] at [resolution], [k]× faster than [baseline], while its [quality metric] stays within [Δ] of [reference].`
- `As shown in Fig. [n], [baseline] [fails in region / condition], whereas [Name] [preserves property].`
- `Tab. [n] supports three observations. First, …. Second, …. Third, ….`
- `Overall, these results suggest that [general claim], rather than [alternative explanation].`

**なぜ効くか・アブレーション**

- `Without [bias], [two groups] should perform equally. Instead, [observed gap] (Fig. [n]).`（予測を先に書く）
- `To test whether the gain comes from [hypothesized mechanism] rather than [alternative], we [intervention]. [Observed result] indicates that [mechanism].`
- `If [component A] and [component B] interfered with each other, the combination should fall behind at least one of them in some setting; no such case appears in Tab. [n].`
- `Removing [component] lowers [metric] by [Δ] ([a] → [b]), confirming that [role of the component] is essential.`
- `This supports our hypothesis in Sec. [n].`

**負け・例外**

- `[Name] improves over [baseline] in every setting except [case], which we trace to [factor] that our [assumption] does not model.`
- `[Baseline] scores higher on [metric] because it [solves an easier variant]; our method targets [harder setting], which explains this gap.`
- `We attribute the remaining gap to [inherent trade-off], the price of [capability gained].`
- `Because [easier task] is close to saturation, we read the larger gains on [harder task] as coming from [intended mechanism].`
- `Although this may seem counterintuitive, it agrees with [prior observation] [n].`

## 6. 結論・限界

**結論**〔future work 29 本、We hope / believe 9 本〕

- `We presented [Name], a [type] that [core idea]. [One-sentence mechanism recap]. Experiments on [setting] show [main result], and [real-world validation] confirms [practicality].`
- `We view this work as a step toward [broader goal].`

**限界**（結論の中に run-in で 2–3 文）〔limitation 48 本（語として）〕

- `**Limitations.** [Name] relies on [input / assumption]; errors in [input] can [bias the output]. In addition, [second limitation]. [Extension] is a promising direction.`
- `Under [extreme condition], [Name] can still fail because [cause]; [remedy] [n] could reduce this.`
- `We do not address [setting, e.g., dynamic scenes]; extending [Name] to it is a natural next step.`

**社会的影響**（顔・人物・監視・攻撃・生成の研究で 1–2 文）

- `Because [Name] can [capability], it could be misused for [harm]; we recommend [mitigation / defense], and we will release [artifact] under [terms].`

## 7. 接続の言い回し（文頭、論文単位の件数、60 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 57 | 転回。1 段落に 1 回まで |
| While [X] | 49 | 譲歩・対比 |
| In contrast, | 48 | 対比（関連研究の締めと、結果の比較） |
| Given [X] | 47 | 前提・入力の導入（手法の冒頭） |
| By [doing] | 46 | 手段 → 結果 |
| Specifically, | 45 | 具体化。多用しない（p90 で 1.2 / 1,000 語） |
| Recent [X] | 42 | 系統の導入 |
| To address [X], | 41 | 問題 → 対処（*To this end,* の 15 本より多い） |
| Finally, | 39 | 列挙・手順の締め |
| Despite [X] | 38 | 譲歩（序論の gap） |
| Although | 37 | 譲歩 |
| Notably, | 35 | 強調。1 本に数回まで |
| Unlike [X] | 33 | 差分 |
| First, / Second, / Third, | 32 / 27 / 10 | 列挙 |
| Overall, | 28 | 結果のまとめ |
| Moreover, / Furthermore, / Additionally, | 27 / 26 / 21 | 追加。同じ語を続けない |
| As a result, / Consequently, / Therefore, / Thus, | 26 / 25 / 24 / 17 | 帰結 |
| In particular, | 20 | 特定 |
| Instead, | 15 | 代案（素朴な案の後） |
| In practice, | 14 | 理論・設計から実装へ |
| Formally, / Concretely, | 12 / 11 | 形式化・具体化 |
| Inspired by [X] | 10 | 着想 |
