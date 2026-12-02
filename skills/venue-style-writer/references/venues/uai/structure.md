# UAI の構成の型：節ごとの型と紙面の配分

根拠：UAI 2024–2026 の受賞 8 本と Oral 63 本の本文の集計（PMLR）、40 本の精読（8 本ずつ 5 バッチ。「x/8」はバッチの中の本数）、最高評価 71 本とそれ以外の採択 687 本の要旨の比較。数式は抽出で崩れているので、数式の前後の文を読んだ。

## 目次

0. 物語の設計（書く前に）
1. タイトル
2. 要旨
3. 序論
4. 関連研究
5. 本論（準備・定義・定理・例）
6. 実験
7. 結論・限界
8. 図と表
9. 論文の種類による変形
10. 紙面の配分（投稿は本文 8 ページ）

---

## 0. 物語の設計（書く前に）

SKILL.md の 3 節の項目に、UAI では次を足す。

- **何の不確実性か**：誰の（学習者の・専門家の）、何についての（パラメータ・構造・遷移・予測）、どの抽出についての確率か。どの記法で区別するか（P と Q、lower と upper、identified と sharp）。
- **ギャップの名前**：名前の付いた現象か課題（「最適部分構造の破れ」「選択によるバイアス」）。1 文の問いと、1 文の答え（*impossible* / *affirmatively* / *in the negative*）。
- **既知の対象との関係**：新しい対象は何の一般化か。特別な場合でどの既知の結果に戻るか。
- **否定と肯定の階段**：不可能性・反例 → 仮定を足すと言えること → 新しい方法。
- **本文に残す証明**：概略、鍵の 1 文、短い補題の証明。UAI は本文に証明か概略を求める。
- **小さな例**：2–4 要素の数値の例を 1 つ決め、背景・定義・定理・実験で使い回す。
- **何が要らないか・何を保証しないか**。
- **実験が測るもの**：主張する性質（事後分布の質、被覆、計算の回数）を直接測る指標。

## 1. タイトル

- **主張を書かない名詞句が主流**（精読のバッチで 4/8–6/8）："[Object] in/for [Setting]"、"[Task] via [Mechanism]"。
- 理論の論文は手法名を入れない（対象を名詞で言う：*Polynomial Semantics of Tractable Probabilistic Circuits*、*σ-Maximal Ancestral Graphs*）。手法の論文は略称つきのコロンの型（*EventFlow:* のような形は少数）。
- 結果を言うタイトルは、限界・価格・不可能性の語（*Fundamental Limits …*、*The Price of …*、*Don't Test What You Can Deduce*）。2026 年にコロンや比喩のタイトルが増えた。
- 問いの形・*Towards* は少ない。

## 2. 要旨

**数字**：159 語（p10–p90 は 117–203）、7 文。最高評価とそれ以外の採択で長さは同じ（それ以外は 165 語）。

- **move の順**：文脈（対象の重要性・普及）→ ギャップ（*However,* / *While …* / *Although …*）→ *In this paper, we …* / *We introduce …* → 仕組み → 結果の種類 → 実験の 1 文。
- **数値を書かない**：最高評価の要旨で数値を書いたのは 0%（それ以外の採択 3.5%）。精読でも、要旨に性能の数値を書いたのは 2026 年の数本だけ。計算量や率は語で言う（*exponential*、*logarithmic*、*polynomial*、*nonasymptotic*）。
- **保証を名前で言う**（精読の 1 バッチで 8/8）：*sound and complete*、*strictly proper*、*identifiable*、*deterministic optimal policies*、*finite-sample certificates*、*representation theorem*。
- **範囲と「何が要らないか」を入れる**（精読の 1 バッチで 5/8）：*without requiring an environment model*、*in the strongly log-concave setting*、*under the discrete IV setting*。
- **最後の文**：実験がある論文は実験の 1 文で閉じる（精読の 1 バッチで 5/5。*validate / demonstrate / confirm*）。実験の無い理論の論文は、応用・含意・表現定理で閉じる。
- 最高評価の要旨で少ない語：*novel*（13% vs 24%）、*achieves*（10% vs 23%）、*first*（4% vs 11%）、*outperform*（8% vs 14%）、*performance / better / effective / robust / consistently / demonstrating*。多い語：*causal / graphical / interventional / marginal / Markov / optimal / interpretable / theory / we derive*（18% vs 11%）。
- 弱点（真似しない）：200 語を超える装飾的な要旨、記号・式・レートを詰め込んだ要旨、要旨に引用を入れる、「有効性を示す」だけの締め、要旨と序論で貢献の数が食い違う。

## 3. 序論

**数字**：約 720 語（p25–p75 は 620–960）で、本文の 14%。貢献の箇条書きは 34%、貢献の明示は 52%。Figure 1 への言及は 34%、1 ページ目の図は 10%。

| 段落・小節 | 働き | 型 |
| --- | --- | --- |
| P1 | 対象と重要さ | 対象を「標準の道具」と述べる、歴史から入る、要件から入る。一般論の書き出し（*Uncertainty pervades every aspect of …*）は弱い |
| P2 | 先行研究の系統 | 系統を引用つきで並べ、*Despite this body of work, …* / *However, …* で転じる |
| P3 | 名前の付いたギャップ・問い | *Two issues remain open: …*、*This raises a basic question: …?*、文献の予想を名指しする（*Several works have suggested, implicitly or explicitly, that …*） |
| P4 | 答え・提案 | *In this paper, we show that … is impossible.* / *We answer this question affirmatively.* / *To this end, we introduce …* |
| （Contributions） | 貢献 | 箇条書きと段落が半々。箇条書きは 2–4 項目で、各項目に定理番号・節番号。2026 年は太字の見出しつきの段落か箇条書きが増えた |
| （Related work） | 位置づけ | 序論の中の run-in 段落か、序論の直後の節（4 節） |

- **序論の長さは二極**（精読の 1 バッチ）：背景・関連研究を含む長い型（1,150–1,500 語。受賞の 2 本）と、短い型（400–760 語。理論の Oral に多い）。
- **主結果は言葉と定理番号で予告する**。序論に非形式の定理を置く論文は少ない。比較表（計算量・項の数・仮定）を序論に置く論文はある（受賞の論文に多い）。
- **動機の具体例**を序論に置き、後の節や実験で戻る型（物理の例から要件を (1)(2)(3) で抽出し、最後の実験でその例に戻る）。
- Figure 1：結果の地図（変換の関係図）、問題を示す図、手法の全体図。CV のような結果の見せ図は少ない。理論の論文は図の無い序論が多い。
- 道案内の段落（*The rest of the paper is organized as follows.*）は少ない（精読で各バッチ 1–2 本）。代わりに各段落で「Section k で示す」と節を指す。

## 4. 関連研究

**数字**：独立した節は 75% の論文（約 590 語、本文の 12%）。

- **位置は 3 通り**：序論の中か序論内の run-in 段落（理論の論文に多い）、序論の直後の独立した節（手法＋実験の論文に多い）、終わり近く（少数）。付録に送る論文もある。
- 系統ごとに太字の段落見出しで分け、**段落を自分との差で締める**（*Unlike …*、*By contrast, …*、*Our setting is orthogonal to …*、*We bridge this gap by …*）。精読の各バッチで多数。
- 先行研究の限界で段落を締め、次の段落で自分の空白に渡す型も多い。
- **定理の粒度で引く**：先行の定理を番号つきで再掲する、[Author, Theorem k] と指す（精読の 1 バッチで 5/8）。
- **引用は著者・年の角括弧**：`\citep{}` → [Smith et al., 2020]、`\citet{}` → Smith et al. [2020]（UAI のテンプレート）。系譜の説明では著者を主語にする。丸括弧の引用を手で書かない。引用を名詞として使わない（*as described by [Smith et al., 2020]* ではなく *as described by Smith et al. [2020]*）。

## 5. 本論（準備・定義・定理・例）

**数字**：手法・理論の節は約 2,230 語（本文の 42%。COLT に次いで多い）。準備の独立した節は 42% の論文（約 620 語、本文の 12%。見出しに Background・Setting・Problem formulation を含めると 79%）。Theorem 77%、Lemma・Proposition 73%、Definition 59%、Algorithm 46%、Assumption 25% の論文。

- **準備の節**（精読でほぼ全部）：教科書的な定義（POMDP、d-分離、scoring rule、chordal completion）も本文で再定義する（読者がゲーム理論・RL・ML・統計にまたがる）。節の冒頭に案内の文（*In this section, we …*）。
- **定義の後に言い換え**：*Informally, …*、*In words, …*、*Intuitively, … requires that …*。測度論・確率論の定義では必ず。
- **仮定は名前を付けて**（*Assumption 2 (Individual-level exclusion)*）、直後に (i) 何を許すか、(ii) 落とすと何を失うか、(iii) どれだけ一般的に成り立つか（*generically satisfied*、*standard in …*）を書く。
- **定理の前**：「次の結果が何を示すか」の 1 文。定理の見出しの括弧に内容を書く（*Theorem 3 (Oversmoothing is avoided when …; proof in Appendix B)*）。
- **定理の後**（精読でほぼ全部）：*In words, …*、*Theorem 3 essentially says that …*、*The practical consequence of Theorem 2 is that …*、*The bound has two terms: …, which vanishes as …, and …, which reflects …*。続けて、極限の場合、どの仮定が効くか、特別な場合で既知の結果に戻ること（*When …, our condition reduces to [known result]*）。
- **証明**：付録が基本。本文には概略（*Proof sketch. We argue by induction over …. The crucial step is …*）か鍵の 1 文、短い補題の証明。概略を太字の Step に分ける。証明の戦略を独立した小節にする受賞論文もある（誤差を 3 項に分け、定理の後の概略もその分解に沿わせる）。
- **主張の強さの書き分け**：Theorem（証明あり）と Claim（発見的な観察）を分け、*This result should be read as … rather than …* と強さを置き直す。経験的な観察に *proves* を使わない。
- **否定 → 肯定の階段**（精読の 1 バッチで 5/8）：不可能性の定理 → 部分的な肯定（proper だが strict でない）→ 肯定（ランダム化すれば strict）。素朴な策を *seemingly reasonable* と持ち上げ、最小の例で破る。
- **既知の対象の一般化**：MCAR/MAR/MNAR → SCAR/SAR/SNAR、MAG → σ-MAG、MDP → JMDP。新しい形式から古い形式を回復できること（後方互換）を Remark で示す。
- **小さな数値の例**（精読の 1 バッチで 6/8）：2–4 要素のゲーム、3 状態、3 変数のグラフ、4 つの world。同じ例を背景から実験まで使い回す型と、例を節ごとに拡張する型（精確な確率 → 区間 → credal）。グラフの図では凡例（色・形・辺の意味）を本文でも言う。
- **計算量**：何の回数・大きさか（検定の回数、回路の大きさ、出力の大きさ）を主語にして O(·) で言う。下界と上界を対にする。形式的な定理にせず 1 文で済ませる論文も多い（*NP-complete, so we use a heuristic*）。
- **何を保証しないか**：*Note that [our quantity] is defined on [proxy]; hence we do not claim that it bounds [target].*

## 6. 実験

**数字**：実験の節は 65% の論文（約 1,160 語で本文の 22%）。標準偏差・信頼区間 45%、試行・seed の数 28%、統計的な検定 13%、コードの URL 44%（受賞 75%）。

- **実験の無い理論の論文も Oral になる**（2024 年に多い）。2026 年は理論が中心でも確認の実験を付ける論文が増えた。
- **冒頭で目的を 1 文で言う**（精読の 1 バッチで 5/5）：*The goal of our experiments is to (i) check whether [prediction of Theorem 2] holds on [data], and (ii) assess [practical behaviour].*
- **位置づけ**：理論の論文は「予測の確認」「例示」「理論の範囲の外への拡張」のどれかを宣言する。手法の論文は主結果で、問いを図の番号に対応させる（*We ask three questions: (1) … (Fig. 2)?*）。
- **主張する性質を直接測る**：事後分布の質なら事後分布の間の距離（真の事後分布が得られるモデルを選び、その理由を書く）、区間なら名目の水準と実際の被覆を SE つきで並べる、効率なら計算の回数。
- **予測 → 確認**：*In line with Corollary 2, …*、*consistent with Theorem 4*。理論で名付けた現象を実験の指標にする（違反率）。
- **一部だけ違う対照で効果を特定する**：*[Variant] is identical to our method except for [one choice]; the gap isolates the effect of [choice].* 別の説明を潰す（*the improvement does not come from …*）。
- **不利な結果を書く**（精読の 1 バッチで 6/8）：*On [unfavourable regime], it underperforms [baseline], which indicates that its advantage depends on [property].* 常に勝つ手法は無い、と書く論文もある。
- ばらつきを示す（多くの論文）。検定はしない論文が多いので、*significantly* は使わない。
- 弱点（真似しない）：ばらつきの無い表、最良の太字だけの表、結論を書かないキャプション（*Results of …*）、実験の観察を *proof* と呼ぶ。

## 7. 結論・限界

**数字**：Conclusion か Discussion の見出しは 96% の論文（約 160 語、本文の 3%）。Limitations の見出しは 8%。

- 節名は Conclusion(s) が多く、Discussion、Conclusion and Limitation、Broader Perspective もある。長さは 1–3 段落で、1 段落が多い。
- **限界の独立した節はほぼ無い**が、**範囲を限定する文はほぼ全部の論文にある**。限界は、該当する定理・アルゴリズム・指標の直後か結論に 1–2 文で書く（*Our closed-form expressions assume [simplification] for tractability*、*Nevertheless, our approach has notable limitations. First, …*）。
- 具体的な今後の課題（アルゴリズム化、より広い構造、仮定を外す）。受賞論文は、実務家がどの変種を選ぶかの基準まで書く例がある。
- 否定的な結果を「分野の理解を正す知見」として締める（*Taken together, these results show that [difficulty] is intrinsic to [model] rather than an artifact of [technique].*）。
- 弱点（真似しない）：結論の節が無い、3 文以下の要約だけの結論、*promising directions* だけの漠然とした締め。

## 8. 図と表

- キャプションは中央値 5 個（2–8）、約 27 語。1 ページ目の図は 10%。
- 図の役割：結果の地図（既知の変換と新しい変換、辺に大きさの増え方）、否定 → 肯定の階段を描く 3 パネル、グラフィカルモデル・回路・ゲームの図、問題を示す図、実験の結果。
- 表：**desiderata の比較表**（既存の系統を基準で ✓ / × にし、自分の行にも × を残して「唯一の追加要件」を名指す）、計算量・項の数の比較表、既存の規則の網羅的な回収の 2 次元の表（行に不確実性の表し方、列に集約の仕方）、結論を 1 枚に集約する表（アーキテクチャごとに「起きるか・どの条件で避けるか」）。
- キャプションには図から何を読むかを 1 文書く。主な解釈をキャプションだけに置かず、本文でも言う。

## 9. 論文の種類による変形

| 種類 | 骨格 | 精読で見た例（`corpus.md`） |
| --- | --- | --- |
| **広く使われる対象に 1 つのレンズを当てる（受賞に多い）** | 対象の普及 → なぜ・いつ効くかが分かっていない → レンズ（GP 極限、公理）→ 構造的な事実を定理・系で → 1 枚の表か定理番号つきの一覧 → 短い確認の実験 | Gaussian Process Limit Reveals Structural Benefits of Graph Transformers（受賞）、Nonlinear Axiomatic Attribution for Cooperative Games（受賞） |
| **限界と最適な方法（否定 → 構成）** | 文献の予想を名指す → 不可能性 → 内在的であることの解釈 → 構成的な補完（出力に最適なアルゴリズム） | Fundamental Limits and Optimal Methods for Sharp Analytical Causal Bounds in Instrumental Variable Models（受賞）、The Price of Valid Inference After Causal Discovery |
| **識別・因果の理論** | 設定と記法 → 名前の付いた仮定 → 識別の定理（sound / complete）→ 素朴な策を最小の例で破る → アルゴリズム | A General Identification Algorithm For Data Fusion Problems Under Systematic Selection、$σ$-Maximal Ancestral Graphs、Targeted Reduction of Causal Models |
| **新しい定式化・枠組み** | 既存の形式では表せない例 → 一般化した形式 → 古い形式の回復 → 性質の定理 → （実験なしもある） | Joint MDPs and Reinforcement Learning in Coupled-Dynamics Environments、Recursively-Constrained Partially Observable Markov Decision Processes、Generalized Expected Utility as a Universal Decision Rule – A Step Forward |
| **推論・アルゴリズム（計算量）** | 厳密な方法の計算量 → 構造（疎さ・木幅）を使う方法 → 計算量の上界と下界 → 特別な場合で既知の方法に戻る → 確認の実験 | Polynomial Semantics of Tractable Probabilistic Circuits、Computing Exact Nash Equilibria in Graphical Games、Don't Test What You Can Deduce: Causal Discovery with Logical Inference |
| **手法＋理論＋実験（受賞の学生論文）** | 2 つの系統の間に自分を置く → 手法 → 証明の戦略の小節 → 計算量の比較表 → 実験 → コードの公開 | Proximal Interacting Particle Langevin Algorithms（受賞）、Learning Accurate and Interpretable Decision Trees（受賞）、Approximate Bayesian Computation with Path Signatures（受賞） |
| **不確実性の定量化・較正** | 何の不確実性かを名指す → 対になる概念と対比して定義 → 小さな数値の例 → 指標の定義 → 被覆・事後分布の質を直接測る | Truthful Elicitation of Imprecise Forecasts、Label-Wise uncertainty decomposition for Multi-label Classification by Maximizing Type II Likelihood、Model-Agnostic Online Certificate-Driven Calibration for Time Series Forecasting Under Distribution Shift |

## 10. 紙面の配分（投稿は本文 8 ページ、採択版は 9 ページ）

下の語数は採択版（9 ページ）の散文だけの中央値（数式を除く）で、合計は約 5,340 語（p10–p90 は 4,360–6,290）。投稿版は 1 ページ短いので、約 1 割を削る。

| 節 | 語数の中央値（p25–p75） | 本文に占める割合 |
| --- | --- | --- |
| 要旨 | 159（142–186） | 3% |
| 序論 | 716（618–964） | 14% |
| 関連研究（独立の節がある場合） | 593（431–864） | 12% |
| 準備（独立の節がある場合） | 624（525–980） | 12% |
| 手法・理論 | 2,226（1,472–3,188） | 42% |
| 実験（ある場合） | 1,164（869–1,552） | 22% |
| 結論（ある場合） | 157（128–256） | 3% |

- 節の並びは「序論 → 関連研究 → 手法 → 実験 → 結論」（11 本）、「序論 → 関連研究 → 準備 → 手法 → 実験 → 結論」（8 本）、「序論 → 準備 → 手法 → 結論」（6 本。実験の無い理論の論文）が多い。
- 本文に残すもの：定義・仮定・定理と、その解釈、証明の概略か鍵の 1 文、小さな例、アルゴリズムの枠、主張を直接測る実験の要点。付録に送るもの：完全な証明、実験の手順と追加の結果、詳しい関連研究。付録は参考文献の後、新しいページから。
- 序論に定義を詰め込んで本文の 3 分の 1 を使うと、本論を圧迫する（採択論文にもあるが真似しない）。
