# UAI の文体：語の選び方・論証の運び・リズム

根拠：UAI 2024–2026 の受賞 8 本と Oral 63 本の本文の集計、40 本の精読、最高評価 71 本とそれ以外の採択 687 本の要旨の比較（`corpus.md`）。数字は論文の割合か 1,000 語あたりの回数。

UAI の文章は、AISTATS（ML と統計）と COLT（学習理論）に近く、17 学会で最も強調語が少ない。確率・因果・推論の形式の対象を、記法と定義で正確に名指し、定理の後に必ず平易な言い換えを置く。

## 目次

1. 語の選び方
2. 論証の運び
3. 主張の強さ
4. リズム
5. 人称・態・時制
6. 引用と相互参照

---

## 1. 語の選び方

### 1.1 多い語と少ない語（ほかの学会と比べて）

語を使った論文の割合（UAI / AISTATS / ICML / NeurIPS / COLT）。

| 語 | UAI | AISTATS | ICML | NeurIPS | COLT | 読み方 |
| --- | --- | --- | --- | --- | --- | --- |
| *state-of-the-art* | **27%** | 29% | 50% | 62% | 18% | 精読では、自分の手法に使う論文はほぼ無く、ベースラインの紹介に使う |
| *zero-shot* / *training-free* | 0% / 1% | 0% / 0% | 12% / 8% | 13% / 5% | 0% | 流行の語を使わない |
| コードの公開の文 | 11% | 14% | 28% | 27% | 0% | URL は 44%（受賞 75%）にあるが、宣言は少ない |
| *we introduce* | 61% | 53% | 76% | 62% | 55% | *we propose*（72%）と並ぶ |
| *we observe* | 52% | 65% | 68% | 52% | 38% | 観察より定義と定理で語る |
| *limitation* | 62% | 51% | 68% | 72% | 28% | 語はあるが、Limitations の見出しは 8% だけ |
| *Eq. (N)* / *Equation (N)* | 34% / 23% | 23% / 37% | 26% / 24% | 23% / 22% | 22% / 25% | 論文の中で揃える |
| *Section N* / *Sec. N* | 70% / 13% | 80% / 7% | 65% / 11% | 67% / 18% | 87% / 7% | 略さない形が多い |

本文の語（論文の割合。受賞 8 本 / Oral 63 本）：

- *we show* 58%（**100%** / 52%）、*we propose* 59%（50% / 60%）、*we demonstrate* 24%（50% / 21%）、*we develop* 21%（38% / 19%）、*we derive* 21%、*we prove* 15%、*we establish* 11%。
- *inference* 59%、*consistent / consistency* 56%（38% / 59%）、*asymptotic* 38%、*estimator* 32%、*interpretab-* 32%（50% / 30%）、*tight* 18%、*provably* 8%、*minimax optimal* 1%。
- ***uncertainty* 45%（受賞 12%、Oral 49%）**：受賞論文は抽象語の *uncertainty* をほとんど使わず、形式の対象（違反確率、被覆、識別、lower / upper の確率）で言う（2.3）。
- *outperform* 49%（75% / 46%）、*significantly* 55%（25% / 59%）、*enhance* 25%、*extensive experiments* 7%、*novel* 49%（38% / 51%）。
- *Remark* 34%（受賞 62%）、*Intuitively* 10%、*simple* 59%、*surprising(ly)* 10%、*counterintuitive* 4%。

要旨（最高評価 71 本 vs それ以外 687 本）：

- 最高評価で少ない：*novel*（13% vs 24%）、*achieves*（10% vs 23%）、*first*（4% vs 11%）、*outperform*（8% vs 14%）、数値（0% vs 3.5%）。語では *performance / better / effective / robust / consistently / demonstrating / principled / neural / networks / tasks*。
- 最高評価で多い：*we derive*（18% vs 11%）、*fundamental*、*in order to*。語では *causal / interventional / graphical / directed / marginal / Markov / transition / optimal / interpretable / theory / estimated / needed / remain / although*。
- 最高評価の要旨は「性能で勝った」でなく「何が言えるか・何が要るか」の語で書く。

### 1.2 結果の強さを言う語

- 保証の名前：*sound and complete*、*strictly proper*、*identifiable / identified up to …*、*sharp*（境界）、*exact*、*consistent*、*finite-sample*、*nonasymptotic*、*representation theorem*、*polynomial-time*、*NP-hard / #P-hard*（困難さも結果）。
- 範囲つきで：*under [assumption]*、*in the [regime] setting*、*with probability at least 1 − δ over the draw of …*、*generically*、*for any [class]*、*up to [equivalence]*。
- 計算量は語で：*exponential*、*logarithmic in the input size*、*linear in the output*、*optimal in the output size*。
- 実験：*competitive*（並ぶが勝ってはいない、の意味で正確に）、*consistent with Theorem k*、*in line with Corollary k*、*as predicted*。経験的な観察に *proves* / *empirical proof* を使わない。
- 他人の仕事にだけ使う語：*breakthrough*、*remarkable*。

## 2. 論証の運び

### 2.1 ギャップに名前を付け、1 文で答える

- **名前の付いたギャップか現象**：*a phenomenon we refer to as [term]*、*Two issues remain open: …*。名前を後で評価の指標にする（現象の頻度を違反率として測る）。
- **1 文の問いと 1 文の答え**：*Whether [question] has remained open. We answer it in the [negative / affirmative] (Theorem k).*、*This paper shows that [conjectured property] is impossible.*、*This raises a basic question: does [object] [achieve property] by design, or only [weaker alternative]?*
- **文献の予想を名指して覆す**：*Several works have suggested, implicitly or explicitly, that [claim]. We show that [claim] does not hold.* 否定的な結果を「分野の理解を正す知見」として読ませる：*these results show that [difficulty] is intrinsic to [model] rather than an artifact of [technique].*
- **応用・社会の要件から書き出す**（2025 年の受賞の 2 本）：*In [application], a [system] should not only [soft desideratum] but also [hard requirement that must hold exactly].*

### 2.2 否定から肯定へ、既知から新しい対象へ

- **否定 → 部分的な肯定 → 肯定**：不可能性 → proper だが strict でない → ランダム化すれば strict。困難（NP^PP-hard）を示した直後に、困難の源を 2 つに分け、その回避を節の構成にする（受賞論文：*Dealing with PP-hardness*、*Dealing with NP-hardness*）。
- **素朴な策を持ち上げてから破る**：*A natural guess is that [benefit]. Theorem k shows that this fails in the worst case.*、*Appealing as it is, [naive scheme] works well only when [strong condition] holds.*
- **既知の対象の一般化**：新しい対象を、既知の階層・類比に重ねる（MCAR/MAR/MNAR → SCAR/SAR/SNAR、MAG → σ-MAG、MDP → JMDP、g-formula の一般化）。極限やパラメータの特別な値で既知の方法に戻ることを 1 文で示す。
- **1 つのレンズで既存の手法を読み替える**：既存の 2 系統が暗に同じ近似をしていると示し、同じレンズで仮定を 1 つ外すと新しい手法が自然に出る（受賞論文の Motivations の節）。

### 2.3 何の不確実性かを、記法と定義で決める

UAI は不確実性の会議だが、最高評価の論文は抽象語の *uncertainty* に頼らない（受賞の 12%、精読の 1 バッチで 2/8）。

- **記法で分ける**：学習者の分布 P と真だが見えない分布 Q（「データは学習者の不確実性に関係なく真の過程から来る」と 1 文で念を押す）、full data law と observed law、周辺と同時、identified と sharp、precise と imprecise、期待値と最悪の場合。
- **どの抽出についての確率か**を定理の文に書く：*with probability at least 1 − δ over the draw of the sample*、問題のインスタンスの分布、介入の事前分布。
- **対象に名前を付ける**：lower / upper probability、credal set、belief の共分散、second-order variance、MEC（structural uncertainty）、違反確率 Pr(¬φ)。
- **2 層に分ける**：モデルの不確実性と標本の不確実性、識別と推定、抽象化の誤差と推定の信頼度を、別の節・別の尺度で扱う。
- **評価をその対象で**：違反確率なら Pr(¬φ) を表の列に、区間なら名目と実際の被覆を SE つきで、事後分布なら事後分布の間の距離（真の事後分布が得られるモデルを選び、その理由を書く）。
- *aleatoric / epistemic* の区別は、括弧の中の定義で済ませる。

### 2.4 定理と定義を読ませる

- 定義の後：*Informally, [object] lets [agent] [do something]. Formally, …*、*Read informally, [definition] asks that [plain restatement]. A larger [parameter] means a stronger form of [property], and letting [parameter] → [limit] recovers the exact [property].*（3 段の読み方を定義のたびに繰り返す型）
- 仮定の後：*Assumption k says that [plain reading]; it is mild because [reason].* 番号つきの列挙 → 1 文ずつの平易な説明 → Remark で既存の仮定との強さの比較。
- 定理の後：*In words, Theorem k states that …*、*Theorem k essentially says that …; in other words, the larger [quantity] is, the [stronger] [effect] becomes.*、*The practical consequence of Theorem k is that …*。
- **上界を最良・最悪の場合に読み替える**：*To see what Theorem k buys, suppose [error] grows as O(T^α). Then [quantity] stays constant when α = 0 and degrades to [worst-case rate] when α = 1.*
- **見かけの矛盾を解く**：*This may look at odds with [earlier hardness result]. The tension disappears once one notes that …*
- **主張の強さを書き分ける**：*This result should be read as [weaker interpretation] rather than [stronger interpretation].*、Theorem と Claim (heuristic) を分ける、*The bound is vacuous in the regime we test; the agreement there is empirical.*

### 2.5 理論と実験をつなぐ

- 実験の冒頭で目的を 1 文で：*Our experiments aim to (i) check whether [prediction of Theorem k] holds on [data], and (ii) assess [practical behaviour].*
- 予測を先に書いて受ける：*In line with Corollary k, [observed trend], whereas [contrasting model] [contrasting trend].*
- 優位の原因を仮定に帰す：*The gain of [method] stems from [assumption the baselines need but the data violate]; when [that violation] is removed, the baselines perform on par with ours.*
- 理論が覆わない部分を自分から言う：*Our guarantees concern the [worst-case] regime; here we examine how [method] behaves under [conditions] the analysis does not cover.*

## 3. 主張の強さ

- **強調語は 1,000 語あたり 2.6 で 17 学会で最も少ない**（受賞 1.8、COLT 2.9、AISTATS 3.0、ICML 3.7、NeurIPS 4.8、KDD 5.2）。ヘッジ語は 1.7（受賞 1.3）。
- **範囲をその場で限定する**：定理と主張に範囲（分布の条件、モデルのクラス、少なくとも 1 つのモデルが正しい）をその場で添える。強い動詞（*impossible*、*affirmatively*）は仮定の明示とセット。
- **何が要らないか**：*Importantly, [method] does not require [costly prerequisite]; its only additional requirement is [mild requirement], which is cheap because [reason].* desiderata の表で自分の行にも × を残す。
- **何を保証しないか**：*Note that [our quantity] is defined on [proxy]; hence we do not claim that it bounds [target].*、*[Our update] does not inherit [property] of [canonical framework].*
- **弱さを本文の途中で認める**（精読の 1 バッチで 8/8）：定理の直後、実用上の考慮、計算量の小節、実験の考察で。結論の最後にだけ押し込めない。Limitations の節は 8% だけ。
- **不利な結果**：*On [unfavourable regime], it underperforms [baseline], which indicates that its advantage depends on [property] rather than being universal.*
- *significantly* は検定とセットで（検定を書く論文は 13%）。誤差の範囲が無ければ語を弱める。*the first* は範囲か *to the best of our knowledge* と一緒に。

## 4. リズム

- 文長の中央値：要旨 22 語、序論と関連研究 23 語、準備 21 語、手法 20 語、実験 19 語、結論 23 語。
- 太字の段落見出し（`\paragraph{}`）を多くの論文が使う（精読のバッチで 6–7 本 / 8 本）。2026 年は太字の run-in、Proof Sketch の太字の Step、貢献の箇条書きが増えた。
- 本文の箇条書きは少なめ（貢献の箇条書きは 34%、2–4 項目）。
- 段落の長さ：定義の段落が 200 語を超えないようにする。定義を 20 個並べるなら、間に「何のための定義か」を 1 文足す。
- **繰り返さない**：同じ限界の文を要旨・序論・結論で繰り返す、要旨と序論の貢献の段落が同じ文、は弱点。
- 弱点（真似しない）：宣伝調の語（*paradigm shift*、*cutting-edge*、*undeniable*、*profound*、*catastrophic*）、感嘆符、口語（*Without surprise* → *As expected*）、1 文に主張と限定を詰め込んだ 40 語超の要旨の文、誤字。

## 5. 人称・態・時制

- *we* は 1,000 語あたり 13.2（受賞 13.9）、*our* は 3.4。
- **受動態の目安は 9.8 で、17 学会で 2 番目に多い**（EACL 9.9、AISTATS 9.1）。定義・設定・証明の案内・計算量は受動態が自然（*is defined as*、*is given in Appendix B*、*can be computed in O(…)*）。主張と貢献は *we* の能動態。
- 時制：自分の結果は現在形（*we show*、*Theorem 2 states*）、実験の手続きは過去形か現在形（揃える）、先行研究は現在形か過去形。

## 6. 引用と相互参照

### 6.1 引用

- **著者・年を角括弧で**：UAI のテンプレートの natbib の設定で、`\citep{}` → [Smith et al., 2020]（86% の論文）、`\citet{}` → Smith et al. [2020]（85%）。丸括弧の (Smith et al., 2020) は 8% だけで、手で書かない。
- 系譜の説明では、議論の軸になる研究の著者を主語にする（`\citet{}`）。まとめて挙げるときは括弧に入れ、10 本以上を 1 つの括弧に並べない（代表 2–3 本＋総説）。
- 括弧の引用を名詞や主語にしない（*as described by [Smith et al., 2020]* ではなく *as described by \citet{smith2020}*）。
- 定理の粒度で引く：*by Theorem 3.1 of \citet{smith2020}*、先行の定理を番号つきで再掲する。

### 6.2 相互参照

- Figure 77%、Theorem 77%、Lemma・Proposition 73%、Section 72%（Sec. 13%）、Table 65%、Definition 59%、Algorithm 46%、Eq. 34%（Equation 23%）、Assumption 25%、Appendix 92%。
- 定理の見出しの括弧に内容と証明の場所を書く（*Theorem 3 (…; proof in Appendix B)*）。
- 図の各パネルを命題番号と対応させる。実験の問いを図表の番号と対応させる。
