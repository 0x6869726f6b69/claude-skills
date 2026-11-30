# ICCV フレーズ集：働き（move）ごとの定型句と型

ICCV 2025 の最高評価論文 127 本の本文（Oral 64 + Highlight 63）で数えた、働きごとの定型句と、精読した 40 本から構造だけを抜き出して書き直したテンプレート。

**ここにあるのは、多くの論文で共通に使われる定型句（件数つき）と、特定の論文の文ではない「型」だけ。** 論文の文を写さないこと（ICCV は剽窃を IEEE の規定で扱う）。

表記：`[...]` は埋めるスロット、`{A | B}` はどちらか。〔N 本・x%〕は、その句を含む論文の数と割合（127 本中。1 本で何度使っても 1）。〔序 / 手 / 実〕は主に使われる節（序論 / 手法 / 実験）。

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

順序は S1 文脈 → S2 gap（原因まで）→ S3 洞察 → S4 提案 → S5–6 仕組み → S7 結果 → S8 公開（`structure.md` 2）。

**S1–S2 文脈と gap**

- `[Model family] has [advanced / become the default for] [task], yet [component] still [failure mode], which [observable symptom].`（文脈と gap を 1 文に）
- `Although [recent methods] have [made progress on aspect], they [rely heavily on / remain limited by] [weakness], which [consequence].`〔rely on 90 本・71%〕
- `Existing approaches either [strategy A] or [strategy B]. However, the former [failure of A], whereas the latter [failure of B].`
- `Prior work has studied [X] mainly under [obvious condition]. We instead examine [overlooked factor].`（分析型）
- `[Benchmark results] have [plateaued], which suggests that [problem] is close to solved. We argue that [stricter criterion] is required.`
- `[Task] remains {challenging | an open problem} because [concrete cause].`〔remain(s) challenging / open / unexplored 36 本・28%〕

**S3 洞察・見方**

- `We show that [finding], and that [consequence].`〔要旨の *we show*：最高評価 7.6% / それ以外 3.8%〕
- `We identify two factors that govern [outcome]: [factor A], which determines [aspect], and [factor B], which bounds [aspect].`
- `At the core of [Name] is [a formulation of quantity] that [is cheap to compute / follows directly from …].`
- `We find that [factor] is the main cause of [failure]. Accordingly, we propose [Name], which [acts on the factor directly].`（発見 → 手法）
- `Our key insight is that [property] — [easy-to-obtain signal] can stand in for [hard-to-obtain signal] when [condition].`

**S4 提案**

- `We present [Name], a [method / representation / dataset] that [core capability] without [cost of prior work].`〔要旨の *we present*：18% / 12.5%〕
- `To address {this | these limitations}, we {propose | introduce} [Name], [appositive: what it is].`〔To address (this|these) 85 本・67%〕
- `[Name] rests on two ideas. First, [idea 1]. Second, [idea 2].`（gap の数と考えの数をそろえる）

**S7 結果**

- `Experiments on [A], [B], and [C] show that [Name] [reduces error by x% / improves metric by Δ] over [the strongest baseline], while [being k× faster / requiring no training].`
- `[Name] [matches / outperforms] [strongest family] while [cost or requirement advantage].`
- 避けたい形：`Extensive experiments demonstrate the effectiveness and superiority of our method.`（何で何が示されたかが無い。`style.md` 1.1）

**S8 公開**：`Code {and data} will be made publicly available.`（投稿版では身元の分かる URL を書かない）

## 2. 序論

**P1 課題と重要性**

- `[Task] is a fundamental problem in [field], underpinning applications such as [A], [B], and [C].`〔序論の第 1 文で "is a fundamental / long-standing / core [task|problem]" 8 本〕
- `Given [input], [task] aims to [output].`〔第 1 文が "Given a/an" 4 本、"aims to" は序論のどこかで 18 本〕
- `[Task] matters for two reasons. Scientifically, [what it tells us]. Practically, [what it enables].`
- 具体的な数値から入る：`[Phenomenon] affects [N] [units] / [x]% of [population], yet [current tools] [shortfall].`
- 避ける：`In recent years, [field] has attracted increasing attention.`（序論の第 1 文で 124 本中 3 本）

**P2 既存の系統と限界（代替案の階段）**

- `A straightforward remedy is to [alternative 1], but this incurs [cost 1]. Another line of work [alternative 2], which in turn requires [cost 2]. More recently, [closest methods] [do Y]; yet they still fall short of [goal], as Fig. 1 shows.`
- `Most existing methods [assume / require] [assumption], which [harmful consequence] when [condition].`
- `These methods implicitly assume that [assumption], which no longer holds when [new setting]: [concrete consequence].`
- `[Promising alternative] avoids [problem of the mainstream]. However, it introduces a different bottleneck: [issue] when [condition].`
- `Although [problem] has been studied extensively in [setting S1], [the same problem in S2] has received little attention.`〔overlooked / unexplored 30 本・24%〕
- `While [components A and B] have been extensively ablated, [component C] has largely been taken for granted.`（部品を「引く」論文の正当化）
- `[Technique] has proven effective for [task A] and [task B], yet how to exploit it for [our task] remains an open question.`

**P3 gap の証拠**

- 測定：`To quantify this issue, we [measure / profile] [representative method] on [setting] and find that [x]% of [units] [exhibit failure]; [oracle fix] raises [metric] from [a] to [b].`
- 期待と観察のずれ：`Ideally, [entity] should [expected behavior]. However, as shown in Fig. 1([panel]), [observed behavior].`
- 資源の不足：`Existing [datasets] cover only [narrow scope] (Tab. 1): even the largest, [B], contains [M] [units], far short of [what the task requires].`
- 原因の診断：`We trace this to two [assumptions]: (1) [A], which discards [information I]; and (2) [B], which discards [information J].`（それぞれを手法の部品に対応させる）
- 競合する説明を消す：`A common explanation for [failure] is [cause A]. However, [failure] persists even when [cause A is removed], which points to [cause B].`

**P4 洞察と提案**

- `Our key {insight | observation | idea} is that [property].`〔key insight / idea / observation のどれか 26 本・20%〕
- `Rather than treating [problem] as [conventional framing], we cast it as [new framing], so that [benefit follows].`
- `To address these limitations, we present [Name], a [category] that [capability]. The key design of [Name] is [component], which matters for two reasons: (1) [reason 1], and (2) [reason 2].`
- `Motivated by this observation, we introduce [Name], which [core mechanism] so that [goal].`〔Inspired by 50 本、Motivated by 18 本、Building on 34 本〕
- `A key insight is that [prevailing design choice] is [unnecessary / wasteful] for [goal].`（慣行に反する主張は印を付けて言い、後で数値で裏づける）

**P5 結果の予告（任意）**：`On [benchmarks], [Name] improves [metric] by [Δ] over [strongest baseline] while [cost].`

**貢献の導入**〔In summary, (our|we) 36 本・28%、(Our|The) (main) contributions are 32 本・25%、summarized as follows 22 本・17%、threefold 10 本・8%〕

- `In summary, our contributions are as follows:` / `Our main contributions are threefold:`

**貢献の箇条書き**（項目は 3 個が標準。最後は実験）

- `We {identify | show} that [finding], [evidence in one clause].`
- `We propose [Name], which [mechanism] and thereby [effect].`
- `We introduce [dataset / benchmark] with [scale and property], enabling [new evaluation].`
- `Experiments on [N] benchmarks show that [Name] [specific claim with scope], [and efficiency claim].`

**分析型の序論**

- `Our study departs from prior work in [N] ways: (1) beyond [X], we also examine [Y]; (2) rather than [severe condition], we consider [subtle condition]; (3) [prior assumption] is replaced by [our assumption].`
- `Concretely, we ask: [How does X affect the representation]? And [does it change downstream predictions]?`
- `Key findings include: (1) [finding]; (2) [stronger finding]; (3) [finding with its likely cause].`

## 3. 関連研究

- `[Category] methods [main idea] [refs]. While effective for [regime], they struggle with [case relevant to us].`〔"however, these methods" 23 本〕
- `Unlike these methods, [Name] requires neither [requirement 1] nor [requirement 2], which makes it [benefit].`
- `These methods assume [assumption]; in contrast, we address the setting where [assumption fails].`〔"in contrast, our" 20 本、"in contrast, we" 13 本〕
- `Another line of work [does Z] [refs].`〔another line of 8 本〕
- `Most related to ours is [X], which [does]. Different from [X], we [difference at the level of procedure].`
- `Our work falls into this category, but differs in [aspect].`
- `We attribute this limitation to [design property], which suffices for [easy setting] but breaks down for [hard setting].`（ここで立てた仮説を実験の節で回収する）
- `To our knowledge, no prior [method / dataset] targets [setting]; we fill this gap with [contribution].`（文献の確認ができたときだけ。要旨では使わない）

## 4. 手法

**冒頭**

- `Given [input with notation], our goal is to [produce output] that [constraint 1] and [constraint 2]. Fig. [k] gives an overview: we first [step] (Sec. 3.1), then [step] (Sec. 3.2), and finally [step] (Sec. 3.3).`〔手法の節の冒頭の句で "in this section, we" 12 本、"our goal is to" 8 本、"given a" 9 本〕
- `We first review [background] (Sec. 3.1) and then describe [Name] (Sec. 3.2).`
- `Before presenting [Name], we show that [baseline] can be rewritten as [alternative form]. This view motivates our approach.`

**設計の理由**

- `To [goal], we [design].`（目的節を設計の直前に）
- `A natural choice would be to [straightforward option]. In our setting, however, [property differs], so we instead [our choice].`
- `Unlike [prior], which [requires costly step], [our component] [does alternative], which [benefit].`〔Unlike 69 本・54%〕
- `Because [structural / physical fact], [design choice] makes [desired behavior] possible.`
- `[Step 1] alone is not enough: [problem] not only causes [effect A] but also [effect B]. We therefore add [module] to [recover B].`
- `A suitable [component] should satisfy two requirements: [r1] and [r2]. Existing choices such as [options] violate [which one]; [our choice] satisfies both (Prop. 1).`
- `We choose [option A] over [option B] since it [benefit] at the cost of only [small overhead].`
- `However, [quantity needed at training time] is unavailable at inference. This calls for [design element], which [bridges the gap].`
- `Motivation: to exploit [observed prior], we [design choice] (Sec. [x]).`（観察の段落の締め）

**定義・直観・限定**

- `Formally, [definition].` 〔Formally, 24 本〕 → `Intuitively, [term A] pulls [quantity] toward [target], while [term B] pushes it away from [undesired region].`〔Intuitively, 16 本〕
- `Note that for [limiting case], Eq. (k) reduces to [simple known case].`〔Note that 52 本・41%〕
- `In practice, we [implementation choice].`〔In practice, 24 本〕
- `Viewed as [statistical / geometric object], [output] is [interpretation]. This view gives [useful quantity] at no extra cost.`
- `Assumptions. We assume that [condition 1] and [condition 2]. Applicability. These assumptions hold in [scenario].`
- `We empirically found [simpler variant] to be suboptimal; we verify this choice in Sec. [k].`（前方参照）

## 5. 実験

**設定**：太字の run-in で `Datasets.` `Baselines.` `Implementation details.` `Evaluation metrics.`

- `To assess [property], we evaluate on [task], which requires [what the task demands].`
- `Since no [dataset / metric / baseline] exists for [new task], we [construct / extend] [X] by [procedure].`
- `For a fair comparison, we keep [training data / backbone / schedule] fixed and replace only [component].`〔"a fair comparison" 22 本〕
- `All methods [share the same initialization / are trained for the same number of iterations on the same hardware / are evaluated on data unseen during training].`

**主比較**

- `As shown in Tab. [k], [Name] surpasses the strongest baseline, [B], by [Δ] on [metric], except for [case], where it trails [C] slightly.`〔as shown in Tab. 76 本・60%〕
- `On [dataset], [Name] achieves [value] [metric], compared with [value] for [method]. This is because [baseline family] [specific weakness].`
- `The larger gain on [B] is expected, since [B] contains more [relevant property].`
- `[Dataset] mainly stresses [capability], where [method family] usually performs best. Even against the strongest of them, [Name] improves [metric] by [Δ].`
- `[Name] surpasses methods under the same setting by [Δ1], and even outperforms methods that additionally rely on [extra resource] by [Δ2].`
- `[Name] performs best on [metric A] and remains competitive on [metric B], while being [k]× faster.`〔on par with / comparable to 31 本〕

**負け・トレードオフを書く**

- `Although [alternative] is slightly more accurate on [metric] ([a] vs. [b]), which is expected given [reason], [Name] [advantage on another axis], as Fig. [k] shows.`
- `[Name] is best on [n] of [N] [tasks]; it is weakest on [D1], where it falls behind [baseline] by [Δ]. We examine this case in Sec. [x].`
- `Note that [setting] leaves little room for improvement because [reason]; even so, [Name] improves [metric] by [Δ] and, unlike [competitors], never falls below [reference].`

**アブレーション**（見出し：`Effect of [X].` / `Impact of [X].` / 部品名）

- `Starting from [plain baseline], we add one component at a time (Tab. [k]). [Component 1] improves [metric] by [Δ]; [component 2] further [effect].`
- `To isolate the effect of [component], we compare [k] variants: (i) …, (ii) …, and (iii) …. [Variant] performs best, indicating that [conclusion].`
- `Separating [component 1] alone improves [metric A] but degrades [metric B]. Adding [component 2] recovers [B], yet [side effect], which [component 3] removes.`（連鎖型）
- `We transform [previous best model] into [Name] one step at a time; each row in Tab. [k] changes a single design choice.`（SOTA からの段階的な変換）
- `Replacing [our component] with [alternative] [drops metric by Δ], confirming that [claim].`
- `We hypothesize that [limitation] stems from [cause]. To test this, we vary [variable]; [metric] improves steadily with [variable], which supports the hypothesis.`〔we hypothesize that 12 本〕

**なぜ効くか・定性**

- `To understand why [Name] works, we visualize [intermediate quantity] in Fig. [k]: [observation that matches the motivation in Sec. x].`
- `[Name] is the only method that both [effect 1] and [effect 2] (row [n]). [A] achieves [effect 1] but breaks [effect 2], whereas [B] keeps [effect 2] but fails at [effect 1].`
- `[Metric A] alone can be trivially satisfied: [degenerate output] always [meets A]. We therefore also report [metric B].`
- `Interestingly, [unexpected result], which suggests [interpretation].`〔Interestingly, 15 本〕

## 6. 結論・限界

- `In this {paper | work}, we {presented | introduced} [Name], [one-line description]. By [key idea], [Name] [main result].`〔結論の冒頭："in this paper, we" 29 本、"in this work, we" 22 本〕
- `Limitations. [Name] does not handle [case], since [cause in data or assumption]. In addition, [component] may [failure mode] because [reason]. Extending [Name] to [broader setting] is a natural next step.`
- `Our approach relies on [assumption / input]; when [condition], [failure]. A more principled solution would be to [future direction].`
- `Our analysis establishes [phenomenon] but not its [root cause]: isolating it would require [costly step].`
- `The same [property] that gives [strength] becomes a limitation when [scenario] (see Fig. [k]).`
- `More broadly, our results suggest that [general lesson for the field].`
- `We hope that [Name / these findings] will [facilitate / encourage] [future direction].`〔We hope 20 本・16%〕
- 分析型：`We recommend that future [field] work [adopt practice], for example by [concrete reporting rule].`

---

## 7. 接続の言い回し（文頭、論文単位の件数）

使いすぎを避けるための目安。1 本の論文で同じ接続詞を何度も文頭に置かない（`style.md` 4）。

| 文頭 | 論文数 | 主な役割 |
| --- | --- | --- |
| However, | 124（98%） | 限界・対比。1 本あたり中央値 5 回（要旨では最高評価の方が少ない：38% vs 44%） |
| While … / Although … / Despite … | 106 / 64 / 60 | 譲歩してから主張（1 文の中で対比を完結させる） |
| Specifically, | 97 | 直前の主張を具体化（手法の節に多い） |
| In contrast, | 96 | 先行研究・基準手法との対比（実験・関連研究に多い） |
| To address [this / these] … | 87 | 課題 → 手法の橋渡し（序論・手法） |
| Additionally, / Furthermore, / Moreover, / In addition, | 90 / 89 / 77 / 41 | 追加。4 つを順に使い回すより、文の関係（理由・結果・対比）で言い換える |
| Given … | 86 | 入力・前提から入る（手法の冒頭、"Given an image I, …"） |
| Finally, | 81 | 列挙の最後・手順の最後 |
| Unlike … | 66 | 差分を主語の前に置く |
| Therefore, / Thus, / Hence, / Consequently, / As a result, | 66 / 49 / 25 / 33 / 35 | 帰結 |
| Notably, | 63 | 結果の中で特に言いたい点（使いすぎない） |
| First, / Second, / Third, | 62 / 41 / 14 | 列挙（Firstly は少ない） |
| In this paper, / In this work, | 58 / 54 | 提案の導入（結論の冒頭にも多い） |
| Inspired by … | 49 | 着想の出所（手法の節に多い） |
| To this end, | 44 | 目的 → 手段（35% の論文。多用しない） |
| In summary, | 41 | 貢献の列挙の導入 |
| In particular, | 37 | 強調しての具体化 |
| Instead, | 29 | 既存のやり方を退けて自分のやり方を言う |
| Formally, / In practice, | 24 / 24 | 定義の導入 / 実装上の扱い（手法） |
| Interestingly, / Intuitively, / Surprisingly, | 15 / 14 / 7 | 予想外の結果 / 直観の説明 / 驚きの結果（少数。効かせたい所だけ） |
| Concretely, | 10 | Specifically の代わり（少数） |

## 8. 図表の参照（論文単位の件数）

| 型 | 論文数 | 主な節 |
| --- | --- | --- |
| as {shown \| illustrated \| depicted} in Fig. [N] | 103（81%） | 手法・実験・序論 |
| as {shown \| reported \| listed} in Tab. [N] | 76（60%） | 実験 |
| Fig. [N] {shows \| illustrates \| visualizes \| compares} … | 65（51%） | 実験・手法 |
| Tab. [N] {shows \| reports \| summarizes \| compares} … | 65（51%） | 実験 |
| … (see Fig. [N]) | 29（23%） | 序論 |
| … in the supplementary {material \| Sec. [X]} | 70（55%） | 実験・手法 |

`\cref{fig:x}` → "Fig. 1"、文頭の `\Cref{fig:x}` → "Figure 1"（Author Kit の設定）。
