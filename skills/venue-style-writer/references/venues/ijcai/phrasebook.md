# IJCAI フレーズ集：推敲で使う置き換えと、著者が自分で書くための型

**このファイルの使い方（ほかの学会と違う）**：IJCAI の Generative AI Policy により、このスキルは IJCAI の本文を書かない（`profile.md` の最初の節）。

- **1–3 節**は推敲で使う：著者の文の中の誇張語・引用の書式・つなぎの語を、意味を変えずに置き換える。
- **4 節**の型は、**著者が自分で書くときの参考として渡すだけ**。このスキルが型を埋めて著者の論文の文を作ってはいけない（それは「新しい内容の生成」になる）。

ここにあるのは、多くの論文に共通する定型句と、特定の論文の文ではない構造の型だけ。〔N 本〕は 60 本中の論文の数。

## 目次

1. 推敲で使う置き換え（誇張語 → 原稿の数値・平易な語）
2. 引用と参照の書式
3. 接続の言い回し（頻度表）
4. 著者が自分で書くための構造の型（参考）

---

## 1. 推敲で使う置き換え

原稿にある語を、**原稿の中の情報だけで** 置き換える。新しい数値・比較・主張は足さない。置き換えられなければ、語を削るか、notes で著者に聞く。

| 原稿の語 | 置き換え |
| --- | --- |
| *groundbreaking, revolutionary, astonishing* | 削る（"an important problem" など、原稿の主張の強さに合う平易な語） |
| *drastically / significantly improves*（検定なし） | 原稿の数値を使う："reduces the median time from [a] to [b]" |
| *novel approach* | "an approach" / "a new approach"、または手法の名前 |
| *superior performance* | 原稿の比較をそのまま："solves [m] of [n] instances, versus [k] for [baseline]" |
| *extensive experiments demonstrate the effectiveness* | 原稿の範囲で："experiments on [the benchmark named in the draft] show that [the effect stated in the draft]" |
| *utilize / employ* | *use* |
| *Obviously, / Clearly,*（証拠の前） | 削る |
| *simple yet effective* | 削るか、原稿の性質の語（"training-free", "linear-time"）が原稿にあればそれ |
| *In order to* | *To* |
| *a important, a algorithm* | *an important, an algorithm*（冠詞） |
| "In our previous work [X], we showed …" | "X et al. [2025] showed …"（匿名性。notes で知らせる） |

## 2. 引用と参照の書式

- 括弧の引用：`\cite{a}` → [Smith et al., 2020]。束ねる：`\cite{a,b}` → [Smith et al., 2020; Lee, 2021]〔角括弧の著者・年 59 本〕。
- 主語の引用：`Smith et al.~\shortcite{a}` → Smith et al. [2020]〔9 本〕。角括弧ごとの主語（"[Smith et al., 2020] show"）や年だけ（"[2020] show"）を、この形に直す。
- 手法名を主語にする：`[Method]~\cite{a} [verb]` → [Method] [Smith et al., 2020] does …
- 参照：Figure~\ref{}〔48 本〕、Table~\ref{}〔50 本〕、Section~\ref{}〔26 本〕。1 本の中でそろえる。
- 補足資料："in the supplementary material"、"(proof in the supplementary material)"、"Statements marked with ($\star$) are proved in the supplementary material."

## 3. 接続の言い回し（文頭、論文単位の件数、60 本中）

推敲で、同じ語の連続を言い換えるときに使う（意味の同じものの中で）。

| 句 | 本数 | 用途 |
| --- | --- | --- |
| However, | 59 | 転回。1 段落に 1 回まで |
| Specifically, | 48 | 具体化。続けて使わない |
| By [doing] / Given [X] / With [X] | 48 / 45 / 39 | 手段・前提 |
| Finally, | 45 | 列挙の締め |
| In this paper, / In this work, | 40 / 11 | 1 回だけ |
| While [X] / Although / Despite [X] | 39 / 17 / 25 | 譲歩 |
| Moreover, / Furthermore, / Additionally, / In addition, | 38 / 38 / 35 / 22 | 追加。同じ語を続けない |
| In contrast, / Unlike [X] | 38 / 16 | 対比 |
| First, / Second, | 34 / 21 | 列挙 |
| Therefore, / Thus, / Consequently, / As a result, / Hence, | 34 / 25 / 23 / 14 / 11 | 帰結 |
| To address [X], / To this end, | 29 / 15 | 問題 → 対処 |
| In particular, | 26 | 特定 |
| Notably, | 20 | 強調。多用しない |
| In summary, | 19 | まとめ |
| Formally, / Intuitively, | 13 / 9 | 形式化 / 直観（理論の論文） |
| In practice, | 13 | 理論から実装へ |

## 4. 著者が自分で書くための構造の型（参考）

**このスキルは IJCAI では、これらの型を埋めて文を作らない。** 著者が自分の言葉で書くときの骨組みとして渡す。

**緊張関係と未解決の問い（序論）**
- `[Requirement A] and [requirement B] pull in opposite directions: [family 1] [achieves A] but [fails B], whereas [family 2] [achieves B] but [fails A].`
- `[The simpler case] is well understood, but [the harder case] has not been settled.`
- `This leaves a basic question open: [question]?`
- `In general, [property] cannot be achieved together with [property 2] [cite]. Can a [relaxed version] be achieved?`

**洞察と位置づけ**
- `A close inspection of [the analysis in prior work] reveals that [factor] is what limits [result].`
- `While [design choice] may appear counterintuitive, it is natural here: [reason].`
- `With [parameter] set to [value], our formulation recovers [known problem] as a special case.`
- `Our results are summarized in Table [n], where [marker] indicates [condition].`

**理論の運び**
- `Proof (Sketch). [Main idea]. Statements marked with ($\star$) are proved in the supplementary material.`
- `Theorem [n] shows that [parameter A] controls [quantity 1], whereas [parameter B] controls [quantity 2].`
- `Theorem [n] might suggest that [naive reading]. This is not the case: [hidden dependence].`
- `Remark. [Result] characterizes [setting under assumptions]; it is not a guarantee for [broader case].`
- `Example [n] (continued). [What changes]: [formal statement], that is, [plain reading].`

**実験と結論**
- `Our experiments address [k] questions: (1) [...]? (2) [...]? We answer (1) by [comparison] and (2) by [ablation].`
- `On [easy instances], the overhead dominates; on [hard instances], [benefit] outweighs it.`
- `Our approach inherits a limitation of [underlying framework]: [limitation]. Lifting it would require [richer setting].`
- `Open problems. [Question]? [Known facts]. As a possible starting point, one could consider [idea].`
