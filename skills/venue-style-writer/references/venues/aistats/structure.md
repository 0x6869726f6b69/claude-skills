# AISTATS の構成の型：節ごとの型と紙面の配分

根拠：AISTATS 2024–2026 の受賞 11 本と Oral 75 本の本文の集計（PMLR。1 本は PDF の画像のページのため除いた）と、40 本の精読（8 本ずつ 5 バッチ。「x/8」はバッチの中の本数、「40 本中 x 本」は精読の全体）。数式は抽出で崩れているので、数式の前後の文を読んだ。

## 目次

0. 物語の設計（書く前に）
1. タイトル
2. 要旨
3. 序論
4. 関連研究
5. 本論（設定・準備、手法、定理）
6. 実験
7. 結論・限界
8. 図と表
9. 論文の種類による変形
10. 紙面の配分（投稿は本文 8 ページ）

---

## 0. 物語の設計（書く前に）

SKILL.md の 3 節の項目に、AISTATS では次を足す。

- **1 文の問い**：何が分かっていないか、何ができないか。どこから来たか（既存の枠組みの仮定、通念・慣行、2 つの系譜の交点、理論と実践の溝、先行研究の open problem）。
- **一般化か転換の 1 文**：「[既存の枠組み] の [仮定] を外すと何が言えるか」「[対象] を [別の数学的対象] と見ると何が分かるか」。受賞論文はどれもこの 1 文を持っていた。
- **論文の型**：理論が主 / 理論＋確認の実験 / 解析から手法を導く / 手法＋理論＋実データ / 実験が主（9 節）。型で実験の位置づけと序論の結果の述べ方が決まる。
- **両方の読者**：統計の読者と ML の読者で呼び名が違う語、片方にしか馴染みの無い道具。どこで併記・言い直しをするか。
- **定理と仮定**：主定理、仮定の名前と役割（いつ成り立つか、外すと何が壊れるか）、特別な場合で戻る既知の結果。否定（下界・不可能性）と肯定（上界・構成）を対にするか。
- **範囲**：扱わないこと、負ける条件、理論が覆わない部分。どこで言うか。
- **AI Use Statement**：原稿のどこに LLM が関わったか（証明・実装・実験の設計・執筆）。

## 1. タイトル

- **記述的な名詞句が主流**（精読で 40 本中約 20 本）："[Property] for [Task]"、"[Method] via [Mechanism]"、"[Object] by [Technique]"。
- コロンの型は約 3 割（40 本中 12 本）：「対象：結果」（理論）、「手法名：何をするか」（受賞の EventFlow）、「分野・造語：主張」。
- 結果や性質をタイトルに入れる型（*Exact Recovery*、*Near-Optimal*、*An Impossibility Theorem*、*Provable Sample Efficiency*、*Almost linear time*）。
- 問いの形・*Towards* は 0 本。主張の文のタイトルは受賞の 1 本（*We Still Don't Understand High-Dimensional Bayesian Optimization*）だけ。
- 手法の略称は、タイトルではなく要旨で導入する論文が多い。

## 2. 要旨

**数字**：160 語（p10–p90 は 116–216）、7 文。最高評価とそれ以外の採択で長さは変わらない。

- **move の順**：文脈（対象が広く使われている・重要だ）→ 既存の仮定・欠点（*However,* / *While …,* / 事実として述べる文）→ *In this paper / work, we …* か *We propose / study …* → 仕組み・結果の種類 → 実験の 1 文。
- **数値**：性能の数値を書くのは 40 本中 2 本（どちらも手法の受賞論文で、「最も近いベースラインより誤差が X–Y% 低い」の形を 1 回だけ）。残りは結果の種類（*asymptotically exact*、*polynomial-time*、*consistent*、*optimal or nearly optimal*、*under mild assumptions*）で強さを言う。
- **理論の論文**：レートを書くなら「先行のレート → 自分のレート」の比較の形（精読で 3/8 のバッチがある）。式を並べない論文も多い。成り立つ範囲を要旨に入れる（*in a natural regime where …*、*under mild assumptions*）。
- **最後の文**：実験の 1 文（*We demonstrate … on simulated and real data*、*… are corroborated by numerical experiments*）が多い。副産物・つながり・指針・限界で閉じる型もある。
- 最高評価の要旨は *novel*（17% vs 26%）、*utilize / employ*（6% vs 14%）、*significantly*、*effectiveness* が少ない。
- 弱点（真似しない）：「理論と実験が有効性を示す」のような中身の無い締め、要旨に書いた結果が付録にしか無いこと。

## 3. 序論

**数字**：約 740 語（p25–p75 は 630–940）で、本文の 15%。**貢献の箇条書きは 24% で 16 学会で最も少ない**。貢献の明示は 41%。Figure 1 への言及は 27%、1 ページ目の図は 6%。

| 段落・小節 | 働き | 型 |
| --- | --- | --- |
| P1 | 対象と重要さ | 対象の定義か、応用を 2–3 個並べる（*arises in settings ranging from [A] to [B]*）。一般論の書き出し（「現代の ML は目覚ましい成功を…」）は弱い |
| P2 | 既存の方法と欠点 | *The standard approach to [task] is …* → *However, …* / *Unfortunately, …*（受賞の学生論文に多い）。欠点を 2–3 個数えて並べる型（*Firstly / Secondly / Finally*、*Moreover,* で第 2 の欠点） |
| P3 | 問い・提案 | *In this paper / work, we …*。問いを独立した行に置く型は 2025–2026 年の論文に出てきた（RQ1・RQ2 を論文の骨格にする型も） |
| P4 | 仕組み・結果 | 主結果を言葉で（40 本中ほとんど）。定理番号を指す。序論に定理を置くのは 40 本中 2 本 |
| （Contributions） | 貢献 | 段落の散文と箇条書きが半々。箇条書きは 2–4 項目で、各項目に節・定理の参照。欠点と同じ番号で貢献を並べる型 |
| （Related work） | 位置づけ | 序論の中の太字の段落見出し（4 節） |
| （Organization） | 道案内 | 短く。無い論文が多い |

- 主結果の述べ方は「言葉＋定理番号」が標準（"we show that … (Theorem 2)"）。COLT のような非形式の定理の版は置かない。
- 序論に置く図は、手法の動きを 1 枚で見せる概念図か、観察（「対称なら平均が一致する」の図）。CV のような結果の見せ図は 0 本。
- 扱わないことの明言（*We do not address … here*、*out of the scope*）を序論か本論で（2026 年の論文に多い）。
- 長さの幅は大きい（0.5 ページから 2.5 ページ）。定理 4 本と表で序論が 2.5 ページになる例は詰め込み（真似しない）。

## 4. 関連研究

**数字**：独立した節は 67% の論文（約 570 語、本文の 11%）。

- **位置**：序論の中（太字の段落見出し "Related work." を含む）か、序論の直後・手法の後の独立した節。実験の後や結論の直前に置く論文は 40 本中 3 本。詳しい文献を付録に送り、本文には差分だけを残す論文もある（精読で 4/8 のバッチがある）。関連研究を全部付録に送るのは弱点（帰属の点検に耐えない）。
- 系統ごとに太字の段落見出しで分け、**各段落を自分との差の 1 文で締める**（*In contrast to …, [ours] …*、*Our approach complements …*、*We bridge this gap by …*）。
- **最も近い研究 1–2 本**は著者を主語にして（`\citet{}` → Smith et al. (2020)）、専用の段落・小節・表で差を示す（受賞論文の型）。他はまとめて括弧に入れる（`\citep{}`）。
- 理論の論文は年代順の系譜（古典 → 近年の拡張 → 残る隙間）で書く。統計の古典（Stein の方法、潜在結果、Mercer など）まで遡る論文が多い。
- 弱点（真似しない）：括弧の中に 10–25 本の引用を並べる、括弧の引用を主語にする（"(Smith et al., 2020) provides …"）、他人の論文の帰属の誤り。

## 5. 本論（設定・準備、手法、定理）

**数字**：手法・理論の節は約 1,990 語（本文の 39%）。設定・準備の独立した節は 34% の論文（約 780 語で本文の 15%。見出しに Background・Setting・Problem formulation を含めると 78%）。Theorem 74%、Lemma・Proposition 74%、Definition 50%、Algorithm 57%、Assumption 28% の論文。

- **設定・準備**（精読でほぼ全部）：記法（太字の "Notation."）、データの生成のモデル、推定・予測の対象、識別の仮定。測度論・確率論の定義を置いたら、直後に *Informally, …* / *In other words, …* で言い換える。統計と ML で呼び名が違う語を併記する（*features (or predictors)*）。
- **手法**：直観 → 式 → 実装の順。アルゴリズムの枠。素朴な解を先に示して退ける（*A naive way to … is …; however, this leads to …*）。
- **定理の前**：「次の結果が何を示すか」の 1 文（*The next result shows how …*、*We make this intuition precise in the following theorem*）。定義の前に非形式の 1 文 → *Formally, …*。
- **定理の後**（精読でほぼ全部）：*Theorem 2 shows that …* / *In words, …* / *Intuitively, …* で平易に言い直す。続けて、
  - 特別な場合で既知の結果に戻る（*When K = 1, this reduces to …*、*recovers*）。
  - 先行の保証との差（*improves the best known … by a factor of …*）。
  - 仮定の弁護（*Assumption 2 is mild: it covers …*、*is common in the analysis of …*）。
  - 結果の範囲（*Note that it covers only …; it does not imply …*）。
  - Remark で、通念の訂正や先行研究の主張との照合（「この結果は … という解釈を否定する」）。
- **証明**：付録に送るのが基本。送るときは「何を、どこへ、どんな道筋で」を 1 文で言う（*The proof combines [A] with [B] and is deferred to Appendix C*）。短い証明や証明の地図を本文に置く論文もある（理論が主の論文の約半数）。自分の arXiv 版に送るのは弱点（付録は無制限）。
- **否定と肯定の対**：下界・不可能性の定理と、上界・構成・仮定を足した場合の定理を並べ、問題の地図を描く（精読で 4/8 のバッチ）。
- **見方の転換を 1 文で**：「反復は収束しないが分布は収束する」「EM は KL で正則化した一次近似」。1 つの見方で新しい手法と既存の手法の失敗を同時に説明する型が強い。

## 6. 実験

**数字**：実験の節は 78% の論文（約 970 語で本文の 19%。16 学会で最も少ない）。標準偏差・信頼区間 37%、試行・seed の数 22%、統計的な検定 6%、コードの URL 42%。

- **位置づけを言う**：
  - 理論が主の論文：予測の確認・例示（*Our experiments are not designed as a benchmark; they test the prediction of Section 4 that …*）。1 ページ前後。図が中心。結びは *Consistent with Theorem 2*、*as theory predicts*。理論が覆わない場合（ランダムな誤差、誤指定）を見る実験も。
  - 手法が主の論文：主な証拠。ベースラインの一覧と、比較しない相手の理由（*We leave [method] out because …*）。指標の正当化に 1 段落。
- 合成データで仕組みや失敗を見せてから実データへ進む型（*We first use a controlled setting to isolate …*）。動機の欠点をそのまま測る人工の問題を作る型（受賞の学生論文）。
- 予測を先に書く：*We expect …* → *As expected, …* / *In contrast, …*。
- **ばらつきを書く**：試行の回数と、平均±標準誤差・標準偏差・分位。表の色付けの規則を先に書く（「1 標準偏差の区間が最良と重なるものを強調」）。検定をしていないなら *significantly* を使わない。
- **負けた条件を書く**：*[Baseline] is best on [subset], which we attribute to …*。精読の各バッチで 3–7 本。
- 弱点（真似しない）：ばらつきの無い表、文献の数値をそのまま比較表に並べる、本文に計時の無い「速い」、ベースラインのハイパーパラメータを恣意的に決める。

## 7. 結論・限界

**数字**：Conclusion か Discussion の節が 90% の論文（約 130 語、本文の 3%）。Limitations の見出しは 16%。

- 要約で始める（*In this paper / work, we …*、*We have shown that …*）。1–2 段落が多い。受賞論文は 3 段落以上で今後の課題を具体的に書く例がある。
- 節名は Conclusion と Discussion が半々。"Conclusion and Limitations"、"Limitations and Outlook" の run-in（2026 年に増えた）。
- **限界は 1–3 文で具体的に**：仮定（*Our analysis assumes …, which may fail when …*）、範囲（*restricted to …; extending it to … is left for future work*）、未解決（*Whether … is optimal remains open*）。独立した長い Limitations の節は少ない。
- 実務への指針で閉じる型（*we recommend … when …*、*Insights for practitioners* の節）が 2026 年に出てきた。
- 結論の節が無い論文、3 文以下の結論もあるが、真似する理由は無い。

## 8. 図と表

- キャプションは中央値 4 個（1–8）、約 32 語。1 ページ目の図は 6%。
- 図の役割：手法の概念図、観察から定理への橋（定理の前に実データで現象を見せる）、理論の予測と実験の一致、適用範囲の例（条件を満たす例・破る例）、定義の図解。
- 表：先行研究との**仮定と結果の比較表**（列に仮定・観測・回復できるもの、行に先行研究と本論文）が強い。結果の表は手法の論文で使い、理論の論文は図だけが多い。
- 1 つの図を 2 回使う（序論で手法の成功、2 節で既存手法の落とし穴）。物語の図を定式化の後に "Revisiting the example in Figure 1" で読み直す。

## 9. 論文の種類による変形

| 種類 | 骨格 | 精読で見た例（`corpus.md`） |
| --- | --- | --- |
| **理論が主** | 問いと既知の地図 → 設定 → 主定理（否定と肯定の対）→ 解釈・仮定の弁護・特別な場合 → 証明の地図 → （確認の数値例）→ 未解決 | Panprediction: Optimal Predictions for Any Downstream Task and Loss、An Impossibility Theorem for Node Embedding、A Novel Convex Gaussian Min Max Theorem for Repeated Features |
| **理論＋確認の実験（受賞の Best Paper 2025）** | 実践の観察 → 問い → 定理 → 適用範囲の例（満たす・破る）→ 予測の確認 → 仮定の限界 | Variational Inference in Location-Scale Families: Exact Recovery of the Mean and Correlation Matrix（受賞）、Gaussian Equivalence for Self-Attention、Additive Model Boosting: New Insights and Path(ologie)s |
| **解析から手法を導く** | 既存手法の挙動を 1 つの見方で説明 → その見方から新しい手法 → 理論どおりの順位を実験で確認 | Rethinking Probabilistic Circuit Parameter Learning、Functional Flow Matching（受賞）、Generative Flow Networks as Entropy-Regularized RL |
| **手法＋理論＋実データ（受賞の学生論文に多い）** | 実用上の欠点（*Unfortunately*）を数える → 同じ順に応える手法 → 保証（一致性・上界）→ 実データで比較 → 負けた条件 | Pick-to-Learn and Self-Certified Gaussian Process Approximations（受賞）、Online Learning of Decision Trees with Thompson Sampling（受賞）、Learning to Defer to a Population: A Meta-Learning Approach（受賞） |
| **手法＋実験（理論は命題 1 つか無し）** | 主流の限界 → 単純な手法 → 実装の容易さ → ベンチマークでの改善の幅 → 負けた条件の説明 | EventFlow: Forecasting Temporal Point Processes with Flow Matching（受賞）、Deep Classifier Mimicry without Data Access（受賞）、Entropic Matching for Expectation Propagation of Markov Jump Processes |
| **経験的な発見・通念の訂正** | 通念 → 最も単純な方法が並ぶ・勝つという観察 → 謎を「矛盾する 2 つの観察」として構造化 → 指針 | We Still Don't Understand High-Dimensional Bayesian Optimization（受賞） |
| **問いを骨格にする（統計の推定）** | RQ1・RQ2 を独立の行に → 理論の節の小節を RQ の問いに → 各小節を指針で締める → 実験の設定を RQ に対応 | Orthogonal Representation Learning for Estimating Causal Quantities |

## 10. 紙面の配分（投稿は本文 8 ページ、採択版は 9 ページ）

下の語数は採択版（9 ページ、2 段組）の散文だけの中央値（数式を除く）で、合計は約 5,050 語（p10–p90 は 4,250–5,840）。投稿版は 1 ページ短いので、約 1 割を削る。

| 節 | 語数の中央値（p25–p75） | 本文に占める割合 |
| --- | --- | --- |
| 要旨 | 160（138–188） | 3% |
| 序論 | 742（632–937） | 15% |
| 関連研究（独立の節がある場合） | 575（450–725） | 11% |
| 設定・準備（独立の節がある場合） | 777（507–964） | 15% |
| 手法・理論 | 1,990（1,552–2,835） | 39% |
| 実験（ある場合） | 969（712–1,376） | 19% |
| 結論（ある場合） | 130（109–209） | 3% |

- 節の並びは「序論 → 関連研究 → 手法 → 実験 → 結論」（14 本）、「序論 → 手法 → 実験 → 結論」（8 本）、「序論 → 準備 → 手法 → 実験 → 結論」（8 本）が多い。
- 本文に残すもの：定理の主張と解釈、証明の地図か概略（理論が主の論文）、アルゴリズムの枠、1–5 枚の図、実験の設定の要点。付録に送るもの：完全な証明、拡張した関連研究、追加の実験・アブレーション、実装の詳細。送るときは「何を、どこへ」を 1 文で言う。本文だけで論が閉じるようにする（付録への参照に頼りすぎない）。
- AI Use Statement と再現性のチェックリストは参考文献の前後に置き、ページ数に数えない。
