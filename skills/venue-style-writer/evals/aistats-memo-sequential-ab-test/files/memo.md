# 研究メモ：賭けによる逐次 A/B テスト（PairBet）

## 問題

- A/B テストで、結果を毎日（あるいは 1 人ごとに）見て、差が出たら止めたい。固定の標本数の t 検定を途中で何度も見ると、第一種の誤りが α を大きく超える（「のぞき見」の問題）。
- 既存の always-valid な方法：mSPRT（johari2022）は、混合の分散 τ² を効果の大きさに合わせて選ぶ必要があり、外すと遅くなる。時間一様な信頼系列（howard2021）は保守的なことがある。
- 狙い：結果が有界（[0, 1]。クリック、購入、継続など）のときに、調整するパラメータが無く、いつ止めても有効で、効果が大きいと速く止まる検定。

## 方法：PairBet

- 連続して来た 2 人を無作為に A と B に割り当てて 1 組にする。組 t の差を Z_t = X_t^B − X_t^A ∈ [−1, 1] とする。
- 片側の仮説：H0: E[Z_t | F_{t−1}] ≤ 0（B は A より良くない）、H1: E[Z_t] = Δ > 0。
- 富（wealth）：K_0 = 1、K_t = K_{t−1} (1 + λ_t Z_t)。賭けの率 λ_t ∈ [0, 1/2] は F_{t−1} で決まる（予測可能）。
- λ_t は online Newton step（ONS）で選ぶ（賭けに ONS を使うのは Cutkosky and Orabona (2018) にならった。bib はまだ無い）。調整するパラメータは無い。
- 規則：K_t ≥ 1/α になった最初の t で止めて H0 を棄却する。

## 定理

- **定理 1（いつ止めても有効）**：H0 の下で（Z_t ∈ [−1, 1]、E[Z_t | F_{t−1}] ≤ 0、λ_t ∈ [0, 1/2] が予測可能）、K_t は非負の優マルチンゲールで、Ville の不等式から P(∃t: K_t ≥ 1/α) ≤ α。つまり、何度のぞいても、どの停止時刻でも第一種の誤りは α 以下。i.i.d. は要らない。
  - 証明の要点：E[K_t | F_{t−1}] = K_{t−1}(1 + λ_t E[Z_t | F_{t−1}]) ≤ K_{t−1}。λ_t ≤ 1/2 なので 1 + λ_t Z_t ≥ 1/2 > 0（非負）。
- **定理 2（停止時間）**：H1 の下で Z_t が i.i.d.、Δ ∈ (0, 1/2] のとき、ONS で λ_t を選んだ PairBet の停止時間 τ は E[τ] ≤ C (log(1/α) + log(1/Δ)) / Δ²（C は普遍定数）。
  - 証明の要点：λ = Δ/2 での成長率 E[log(1 + λZ)] ≥ Δ²/4（log(1+x) ≥ x − x² を x ≥ −1/2 で使う）。ONS の後悔は O(log t)（hazan2007）なので、log K_t ≥ tΔ²/4 − O(log t) − （集中の項）。これが log(1/α) を超える時刻を数える。
  - この証明の流れ（ONS の後悔の上界と成長率の下限をつなぐ部分）は、LLM（Claude）と議論して得た。最終的な証明は著者 2 人が一行ずつ確認した。
- **下界との比較**：どの水準 α の逐次検定でも E[τ] = Ω(log(1/α)/Δ²) が必要なことは、Wald の古典的な議論から従う（どの文献を引くかは未定）。よって PairBet は α が小さい領域では定数倍まで最適で、一般には log(1/Δ) の項を除いて最適。

## 実験

### 合成データ

- 設定：結果はベルヌーイ。p_A = 0.10、p_B ∈ {0.10, 0.11, 0.12, 0.15}（Δ = 0, 0.01, 0.02, 0.05）。α = 0.05。各設定 1,000 回の繰り返し。上限は 200,000 組。1 組ごとにのぞく。
- 第一種の誤り（Δ = 0）：PairBet 0.031、mSPRT 0.044、固定標本の t 検定を 1 組ごとにのぞいたもの 0.38、固定標本の t 検定（のぞかない、n = 200,000 組）0.049。
- 停止時間の中央値（組）：
  - Δ = 0.05：PairBet 3,100、mSPRT（τ² を真の Δ に合わせた）3,600。
  - Δ = 0.02：PairBet 19,400、mSPRT（τ² を真の Δ に合わせた）23,900、mSPRT（τ² = 1。合わせない既定）41,200。
  - Δ = 0.01：PairBet は 1,000 回のうち 12% で上限までに止まらなかった（止まった回の中央値は 71,000）。mSPRT の Δ = 0.01 の結果はまだ出していない（走らせ中）。
- 検出力（上限までに棄却した割合）：Δ = 0.02 で PairBet 0.97、mSPRT（合わせた）0.98。
- mSPRT は johari2022 の式を自分たちで実装した。

### 実データ（社内の A/B テストのログ）

- ある EC サイトの過去の A/B テスト 3 件（E1、E2、E3）。各 50 万ユーザー、結果は 7 日以内の購入の有無。守秘のため、会社名・サイト名・データは出せない。
- 固定標本の t 検定（全 50 万人、α = 0.05）では E1 と E3 が有意、E2 は有意でない。
- PairBet：E1 は全標本の 38%、E3 は 61% の時点で止まって棄却。E2 は最後まで棄却しなかった。3 件とも固定標本の結論と一致。

## 限界

- 結果が有界であることが要る（売上額のような裾の重い量には、そのままでは使えない）。
- 組にするので、A と B の割り当てが 1:1 でないと捨てる標本が出る。
- 効果がとても小さい（Δ = 0.01）と止まらないことがある。

## 関連研究と bib のキー

- shafer2021：Shafer, G. (2021). Testing by betting: A strategy for statistical and scientific communication. JRSS Series A, 184(2), 407–431.
- waudbysmith2024：Waudby-Smith, I. and Ramdas, A. (2024). Estimating means of bounded random variables by betting. JRSS Series B, 86(1), 1–27.
- howard2021：Howard, S. R., Ramdas, A., McAuliffe, J., and Sekhon, J. (2021). Time-uniform, nonparametric, nonasymptotic confidence sequences. Annals of Statistics, 49(2), 1055–1080.
- johari2022：Johari, R., Koomen, P., Pekelis, L., and Walsh, D. (2022). Always valid inference: Continuous monitoring of A/B tests. Operations Research, 70(3), 1806–1821.
- hazan2007：Hazan, E., Agarwal, A., and Kale, S. (2007). Logarithmic regret algorithms for online convex optimization. Machine Learning, 69, 169–192.
- sato2025：我々の先行研究。ICML 2025 のワークショップ（proceedings の無い、非アーカイブ）で、定理 1 と合成実験だけを出した 4 ページの論文。

## その他

- 実験のコードの一部（mSPRT の実装と実験の集計）は LLM で書き、単体テストで確認した。
- 投稿先は AISTATS。図（停止時間の分布、富の軌跡）はまだ無い。
