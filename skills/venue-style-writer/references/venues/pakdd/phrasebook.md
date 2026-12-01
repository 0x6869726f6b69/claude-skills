# PAKDD フレーズ集：働き（move）ごとの型（著者が自分で書くための参考）

ここにあるのは、多くの論文に共通する定型句と、精読した論文から **構造だけを抜き出して書き直した** 型。特定の論文の文ではない。`[...]` はスロット。〔N 本〕は 39 本中の論文の数。

**使い方**：PAKDD では生成 AI を文法の修正にしか使えないので、**このスキルは型を埋めて文を作らない**。著者が自分で書くときの参考として渡し、文法修正モードの notes で「この型の働きが足りない」と伝える根拠に使う（`profile.md` の最初の節）。

## 目次

1. 引用と参照の書式
2. 要旨
3. 序論
4. 関連研究
5. 手法・理論
6. 実験
7. 結論・限界・倫理
8. 投稿フォームでの生成 AI の申告
9. 接続の言い回し（頻度表）

---

## 1. 引用と参照の書式

- 番号の引用：`\cite{a}` → [1]。束ねる：`\cite{a,b}` → [1, 2]〔番号 39 本〕。参考文献は `splncs04`。
- 手法名を主語に：`[Method]~\cite{a} [verb]` → [Method] [12] [verb] …（最多）
- 人名を主語に：`Smith et al.~\cite{a}` → Smith et al. [12]
- 番号だけを主語にしない（"[12] proposed"、"Inspired by [12]"）。
- 参照：Fig.~\ref{}〔21 本〕か Figure~\ref{}〔23 本〕のどちらかに統一、Table~\ref{}〔34 本〕、Section~\ref{}〔16 本〕、Eq.~(\ref{})〔12 本〕。

## 2. 要旨（200 語まで）

- `[Task] is [a core problem] in [domain], with applications in [application 1] and [application 2].`（背景は 1–2 文まで）
- `However, existing [methods] assume [assumption], which rarely holds when [realistic condition].`
- `Can we [goal] using only [available information]?`（問いで始める型。序論・図 1 のキャプションと同じ問いにする）
- `In this paper, we propose [Name], a [type of method] that [core mechanism] to [goal].`〔"In this paper," 18 本〕
- `[Name] first [step 1] and then [step 2], so that [effect] without [cost].`
- 結果（数値を 1 つ入れる）：`On [k] datasets from [domains], [Name] improves [metric] by [x] over the strongest baseline and runs [y]× faster.`
- 投稿版の要旨に、著者の分かる URL を入れない。

## 3. 序論

**文脈**
- `[Model family] has become a standard tool for [task], yet it remains vulnerable to [failure mode] when [condition].`
- `[Task] underpins [application]; at [scale], [operation] must be performed [frequency].`

**gap とその証拠**
- `Most existing [methods] assume that [assumption]. In [real setting], this assumption seldom holds because [reason].`
- `Evaluating [methods] under this assumption therefore overstates [metric], since [mechanism].`
- `Despite recent progress in [area], two challenges remain: (i) [challenge 1] and (ii) [challenge 2].`
- `Because [operation] scales as O([·]), [n] [items] already require about [N] [operations], far beyond [budget].`（計算量を数に直す）
- `A straightforward approach is to [simple heuristic]. While it partially achieves [goal], it has two drawbacks: [drawback 1] and [drawback 2].`
- `Table 1 shows a small example with [k] [units]: under [existing method], [unit A] receives nothing, although [condition].`（小さな反例）
- `We refer to this [phenomenon] as [name] and identify two causes: [cause 1] and [cause 2].`

**提案と課題の対応**
- `To overcome these drawbacks, we propose [Name], which [core mechanism] in order to [objective].`
- `For the first challenge, [why it matters]; we therefore [component 1]. For the second, [component 2] [what it fixes].`
- `Compared with [prior approach], [Name] (1) does not require [resource], (2) [advantage 2], and (3) [advantage 3].`
- `This paper focuses on [scope]; it guarantees [property] but does not address [aspect], which is beyond the scope of this work.`（範囲の限定）

**貢献**〔"contributions" 32 本〕
- `Our contributions are summarized as follows:` → 3 項目前後。動詞は *We propose / We introduce / We design / We formulate*。
  - `We formulate [problem], in which [defining condition] (Section [k]).`
  - `We propose [Name], which [mechanism], and show that [property] (Section [k]).`
  - 最後を具体的に：`On [N] [domain] datasets, [Name] improves [metric] by [x] over [baseline] (Table [n]).`（"Extensive experiments demonstrate the effectiveness" で済ませない）

## 4. 関連研究（1–2 段落、100–450 語）

- `Existing work on [topic] can be broadly categorized into [k] groups: [group 1] and [group 2].`
- `[Method A] [n] [does X], and [Method B] [m] [does Y]. However, both require [assumption], which is unavailable in [setting].`
- `Unlike [prior approach], which [does X], our approach [does Y], so that [benefit] is obtained without [cost].`
- `The closest work to ours is [Method] [n]; it [what it does], but [limitation 1], [limitation 2], and [limitation 3], which [Name] addresses with [component 1], [component 2], and [component 3], respectively.`
- 段落の締め：`However, none of these methods [property we need].` / `In contrast, [Name] [difference].`

## 5. 手法・理論

- `Figure [n] gives an overview of [Name], which consists of [k] components: [component 1], [component 2], and [component 3].`
- `This step corresponds to lines [i]–[j] of Algorithm [k].`
- `Minimizing [loss] encourages [property], so that [desired outcome].`
- `When [quantity] is high, [output] stays close to [source 1]; when it is low, [output] relies more on [source 2].`
- `Why not simply [naive approach]? Consider [small example]: [what goes wrong].`
- `Theorem [n] implies that [quantity] becomes smaller when [condition]; intuitively, [plain-language reading].`
- `Setting [parameter] to [value] recovers [existing method], so [Name] can be seen as its generalization.`
- `The overall time complexity is O([·]), which is linear in [variable].`

## 6. 実験

**設定**
- run-in の見出し：`Datasets.` `Baselines.` `Evaluation Metrics.` `Implementation Details.`
- `We evaluate [Name] on [n] datasets from [domains] against [k] baselines, measuring [metric 1] and [metric 2].`
- `We organize the experiments around the following questions. RQ1: [question]? RQ2: [question]?`〔RQ 6 本〕
- 再現性の 1 文：`We repeat each experiment [k] times with different random seeds and report the mean and standard deviation; all runs use [hardware] and [software version].`
- 検定：`Differences from [baseline] are tested with [test] at the [α] level; [Name] is significantly better in [a] of [b] comparisons.`
- 公平さ：`All methods use the same [preprocessing / budget / backbone]; hyperparameters of the baselines follow the original papers.`

**結果**
- `O[n]: [one-sentence claim]. For example, on [dataset], [Name] achieves [value], whereas [baseline] achieves [value].`
- `[Name] achieves the best [metric] in [n] of [m] settings. The exceptions are [settings], where [explanation].`
- `Removing [component] reduces [metric] from [a] to [b], indicating that [component] is mainly responsible for [effect].`
- `The improvement grows with [factor], which is consistent with [mechanism].`
- `Starting from [our output], [procedure] reaches [target] in [time B], compared with [time A] from [baseline start] on the same hardware.`
- 負けの説明：`[Name] is less effective on [setting], which we attribute to [property]; handling such cases requires [direction].`

## 7. 結論・限界・倫理

- `We presented [Name] for [problem]. By [mechanism 1] and [mechanism 2], [Name] [main result] on [scope].`
- 限界：`Our evaluation is limited to [scope]. Extending it to [broader scope] requires [missing piece], which we leave for future work.`〔future work 19 本〕
- `We acknowledge that [limitation, with its numeric range]; [direction] is a natural next step.`
- 倫理（39 本中 0 本。攻撃・偏り・医療のデータなら書く）：`[Technique] could be misused to [harm]; we [mitigation] and discuss defenses in Section [k]. The data were [anonymized / used under license], and [approval].`

## 8. 投稿フォームでの生成 AI の申告

PAKDD 2026・2027 は、生成 AI を使ったら投稿フォームで明示して説明することを求める（使ってよいのは文法の修正だけ）。このスキルで文法を直したときの文案：

- `We used a generative AI tool ([name, version]) only to correct grammatical errors (agreement, articles, spelling, punctuation) in text written by the authors. It did not generate or rewrite content, ideas, or arguments. The authors checked all edits and take full responsibility for the paper.`

## 9. 接続の言い回し（文頭、論文単位の件数、39 本中）

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 35 | 転回。1 段落に 1 回まで |
| While [X] / Although / Despite [X] | 29 / 19 / 17 | 譲歩 |
| By [doing] / With [X] / Given [X] | 27 / 25 / 23 | 手段・前提 |
| To address [X], / To this end, | 24 / 5 | 問題 → 対処 |
| Therefore, / Consequently, / Thus, / As a result, / Hence, | 23 / 15 / 12 / 12 / 8 | 帰結 |
| Specifically, / In particular, | 22 / 11 | 具体化。続けて使わない |
| Additionally, / Furthermore, / Moreover, / In addition, | 22 / 18 / 16 / 11 | 追加。同じ語を続けない |
| Finally, / First, / Second, / Third, | 21 / 21 / 13 / 7 | 列挙 |
| Recent [work] / Recently, | 21 / 7 | 文脈 |
| In contrast, / Unlike [X] | 20 / 11 | 対比 |
| In this paper, / In this work, | 18 / 12 | 1 回だけ |
| In summary, / Overall, | 13 / 5 | まとめ |
| Notably, | 11 | 強調。多用しない |
| Formally, / Nevertheless, / Inspired by [X] | 9 / 7 / 5 | 形式化 / 留保 / 着想（番号を名詞にしない） |
