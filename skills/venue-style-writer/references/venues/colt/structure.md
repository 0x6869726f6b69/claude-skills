# COLT の構成の型：節ごとの型と紙面の配分

根拠：COLT 2024–2026 の受賞 7 本と採択 53 本の本文の集計（PMLR。1 本は arXiv の版）と、40 本の精読（8 本ずつ 5 バッチ。「x/8」はバッチの中の本数）。数式は抽出で崩れているので、数式の前後の文を読んだ。

## 目次

0. 物語の設計（書く前に）
1. タイトル
2. 要旨
3. 序論
4. 関連研究
5. 本論（Preliminaries・主結果・技術の概要・証明）
6. 実験（ある場合）
7. 結論・未解決の問題
8. 表と図
9. 論文の種類による変形
10. 紙面の配分（本文 12 ページ）

---

## 0. 物語の設計（書く前に）

SKILL.md の 3 節の項目に、COLT では次を足す。

- **問い**：1 文の研究の問い（Question の環境にしてもよい）。どこから来たか（上界と下界の差、誰かの open question、既存の手法の天井、広く使われている慣行の基本的な問い）。
- **主定理の置き方**：序論で非形式の版（形式の版の番号つき）か、序論の後の "Main results" の節か。比較の表を置くか。
- **tight さ**：上界・下界のどちらを示し、どちらを引くか。どの領域で、どの因子（対数、定数）を除いて tight か。
- **技術の新しさ**：既存の手法がどの段階で失敗するか。鍵となるアイデアを 1 文で。
- **本文に残す証明**：全部 / 概略 / 単純な特別な場合だけ。付録の構成。
- **仮定**：名前、役割（何を除くためか）、外せない理由（反例）。
- **既知の結果への帰着**：特別な場合（パラメータを 1 にするなど）で既知の結果に戻るか。

## 1. タイトル

- 結果をそのまま言う記述型が多い（"Optimal …"、"Nearly Optimal Regret for …"、"Lower Bounds for …"、"Faster Algorithms for …"）。コロンの型は少ない（1 バッチで 0/8）。
- 受賞の 1 本は、主結果の数（指数 4/7）をタイトル・要旨・序論・節の見出し・結論のすべてに入れ、主張を固定していた。

## 2. 要旨

**数字**：190 語（p10–p90 は 116–278）、8 文。

- **move の順**：問題・設定 →（既知の結果とその限界）→ 主結果（レートや計算量を式で）→ 下界・tight さ → 帰結・応用。"We study [task] in the [model] …" で始める型が多い（1 バッチで 5/8）。
- 受賞論文は短い（99–140 語、4–6 文）。例："既知の結果 → 壁 → 改善 → 帰結" の 4 拍。先行研究を著者・年で要旨の中で名指しする受賞論文もあった。
- レートを要旨に書く論文と、「既知の下界と一致する」とだけ書く論文が半々。8 つものレートを並べる要旨や、数量の主張が 1 つも無い要旨は弱点。
- 背景に要旨のほとんどを使わない（9 文中 8 文が背景の要旨があった）。

## 3. 序論

**数字**：約 1,320 語（p25–p75 は 1,010–1,890）で、本文の 25%。貢献の箇条書きは 30%。

| 段落・小節 | 働き | 型 |
| --- | --- | --- |
| P1 | 問題と動機 | 問題そのものから入る（受賞論文）。分野の流行（LLM など）から入る書き出しは採択論文に多い |
| P2 | 既知の結果 | "Prior to this work, the best known [bound] was [X] (Authors, Year), whereas lower bounds of [Y] are known only for [restricted model]." 上界と下界の地図を 1 段落で |
| P3 | 問い | 独立した 1 文か Question の環境。"[Authors] ([year]) asked whether …" と他の人の問いを引く型もある |
| 1.1 Our results | 主定理 | 非形式の版（"Theorem 1 (Informal; see Theorem 5)"）か形式の版。直後に先行との差と tight さを 1–2 文。比較の表（約 3 割）。特別な場合への当てはめ |
| 1.2 Techniques / Overview | 技術 | 素朴な方法 → なぜ失敗するか → 鍵となるアイデア。証明の段階を 3–4 個で |
| 1.3 Related work | 位置づけ | 序論の中の小節（半数以上） |
| （1.4 Organization） | 構成 | 短く。無い論文も多い |

- 主定理を序論で述べるのは精読で約 3/4。全部の論文が、最初の 3–4 ページで主結果の量的な形を出す。
- 2024 年の論文は序論が本文の 33–48% と長く、2026 年の論文は 9–26% と短くなり、主結果の節を分ける型が増えた（1 バッチの観察）。
- 600–900 語の 1 段落は弱点（抽出の影響もあるが、段落は働きごとに切る）。

## 4. 関連研究

- 独立した節は 47% の論文。**序論の中に置く論文が多数**（精読で 5–6/8）。論文の終わりに置く論文は 0 本。付録に送る論文もある。
- 系統ごとに太字の段落見出しで分け、各段落を自分との差で閉じる（"In contrast, our …"）。最も近い研究との差を 1 段落で言う。
- 引用は著者・年：主語なら `\citet{}` → Smith et al. (2020)、それ以外は `\citep{}`。括弧の無い引用の列（`\citet` と `\citep` の取り違え）が採択論文にもあった（真似しない）。

## 5. 本論（Preliminaries・主結果・技術の概要・証明）

**数字**：主結果・証明の節は約 2,920 語（本文の 53%）。Preliminaries の独立した節は 52%（約 680 語）。Theorem は 98%、Lemma・Proposition は 97%、Definition は 67% の論文。

- **Preliminaries**：記法（太字の "Notation." の段落）、モデル、仮定。仮定には名前を付け、役割（何を除くためか）を書く。
- **主結果の節**："Main Results" で定理を並べ、各定理の後に "In words, …" "Theorem 3 shows that …" の解釈と、仮定が外せない理由（1 文の反例）を置く。
- **技術の概要**："The main obstacle is that [standard technique] relies on [property], which fails when [our setting]."、"Suppose for a moment that [idealization]. Then … In reality, …; our main technical step shows …"。
- **証明**：本文に置くなら段階に分け（"The proof proceeds in three steps"）、各補題に役割の名前を付ける（"Lemma 4 (Concentration of the aggregate)"）。付録に送るなら "Full details are deferred to Appendix C." と 1 文で。単純な特別な場合で証明の考えを見せる型。
- **見かけの矛盾を先に解く**："This may appear to contradict [prior result]. It does not: …"。
- 2026 年の論文は、本文の定理を "informal" にして付録の定理の番号を指す型が増えた。

## 6. 実験（ある場合）

- 実験の節は 22% の論文（精読で約 1/8）。すべて理論の確認・図示の補助として置く（"to illustrate"、"sanity check"）。
- 書くなら、設定（パラメータ、試行の回数）と、理論のどの予測を確かめるか（傾き、相転移）を 1 段落で。
- 表と本文で数の食い違い（スケーリングの指数）がある論文があった。図表の数と本文を照合する。

## 7. 結論・未解決の問題

- 結論の節は 35% の論文（約 150 語）。Discussion、Open problems、Future directions で閉じる論文、閉じの節が無い論文もある。
- 受賞論文の閉じ方：どの証明の段階が壊れるか（"the only step that relies on [property] is …"）、何が改善されると何が従うか（"any further improvement would also improve the long-standing bound for …"）、範囲（"our result does not show that [popular method] fails; it only shows …"）。
- Limitations の節はほぼ無い。限界は未解決の問題か、定理の後の Remark で書く。

## 8. 表と図

- キャプションは中央値 1 個（0–3）。図が無い論文も普通。
- 比較の表（既知の上界・下界と本論文の結果）を序論に置く論文は約 3 割。列は設定・上界・下界・参考文献。
- 図を使うなら、相図（どの領域で何が可能か）、領域ごとのレートの図、構成の図。

## 9. 論文の種類による変形

| 種類 | 骨格 | 精読で見た例（`corpus.md`） |
| --- | --- | --- |
| **基本的な問い（受賞に多い）** | 広く使われている慣行 → 問いを表す尺度を定義 → 最も単純な例で下界 → 既知の上界と合わせた結論 → 文献への判定 | The Price of Adaptivity in Stochastic Convex Optimization（受賞）、Minimax Limits of k-Fold Cross-Validation via Majority（受賞） |
| **上界の改善** | 最適と信じられていたレート → 壁 → 新しい手法 → 改善したレート → 帰結 | Solving Convex-Concave Problems with O(ε^{-4/7}) Second-Order Oracle Complexity（受賞）、Faster Algorithms for Agnostically Learning Disjunctions and their Implications（受賞） |
| **下界・困難さ** | 既知の上界 → 計算・統計の困難さの仮定 → 帰着 → tight さ | Improved Hardness Results for Learning Intersections of Halfspaces（受賞）、Limitations of SGD for Multi-Index Models Beyond Statistical Queries |
| **特徴づけ・最適な値** | 問いをゲーム・モデルにする → 必要十分条件・正確な値 → 学習の言葉への翻訳 | Optimal Reconstruction from Linear Queries（受賞） |
| **新しい枠組み・分析** | 既存の解析では捉えられない性質 → 新しい概念 → 既存の手法の解析 | Smoothed Analysis for Learning Concepts with Low Intrinsic Dimension（受賞） |
| **オンライン学習・バンディット** | 設定 → 上界（アルゴリズム）と下界 → 領域ごとの比較 | Nearly Optimal Regret for Decentralized Online Convex Optimization、Thompson Sampling for Bandit Convex Optimisation |

## 10. 紙面の配分（本文 12 ページ）

下の語数は散文だけの中央値（数式を除く）で、合計は約 5,540 語（p10–p90 は 4,710–6,460）。

| 節 | 語数の中央値（p25–p75） | 本文に占める割合 |
| --- | --- | --- |
| 要旨 | 190（153–237） | 3% |
| 序論 | 1,323（1,006–1,890） | 25% |
| 関連研究（独立の節がある場合） | 561（420–807） | 10% |
| Preliminaries（独立の節がある場合） | 679（564–1,055） | 13% |
| 主結果・証明 | 2,922（2,236–3,643） | 53% |
| 結論（ある場合） | 154（122–195） | 3% |

- 節の並びは「序論 → 主結果・証明」（12 本）、「序論 → Preliminaries → 主結果・証明（→ 結論）」（18 本）が多い。
- 本文の使い方の 3 つの型：主結果の証明を本文に全部（下界の論文に多い）／本文は概略で残りは付録／定理の一覧だけで証明は全部付録（2026 年に増えた）。PDF の全体は付録で 24–180 ページになる。
- どの型でも、査読者が本文だけで主張を信じられる程度の証明の概略を残す（規定）。
