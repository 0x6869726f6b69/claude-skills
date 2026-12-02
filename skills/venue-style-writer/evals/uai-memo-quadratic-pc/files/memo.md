# 研究メモ：確率回路で二次の期待値を厳密に計算する（QuadPC）

## 問題

- 確率回路（probabilistic circuit, PC）は、滑らかで分解可能（smooth and decomposable）なら、周辺確率や一次の期待値 E[w^T X] を回路の大きさに線形な時間で厳密に計算できる（choi2020）。
- しかし、不確実性の下での意思決定では、二次の量が要る：予測の分散、二乗損失の期待値、平均と分散のトレードオフ（E[u] − λ Var[u]）。現状は Monte Carlo（MC）で近似している。
- 問い：二次の関数 f(x) = x^T A x + b^T x + c の期待値 E_p[f(X)] を、滑らかで分解可能な PC で厳密に、多項式時間で計算できるか。

## 方法：QuadPC

- 二値の変数 X ∈ {0,1}^n。回路の各ノード v について、そのスコープの変数の平均ベクトル μ_v と二次のモーメント行列 M_v = E_v[X X^T]（スコープの中だけ）を、葉から根へ動的計画法で計算する。
  - 和ノード：子の μ と M を重みで平均する。
  - 積ノード：子のスコープは互いに素（分解可能性）なので、同じ子の中のブロックは子の M、違う子の間のブロックは平均の積 μ_i μ_j。
- 根で E[f(X)] = tr(A M_root) + b^T μ_root + c。

## 定理

- **定理 1（厳密かつ多項式時間）**：p が滑らかで分解可能な PC（辺の数 |C|、変数の数 n、葉は二値の変数のベルヌーイ）なら、QuadPC は任意の二次の f について E_p[f(X)] を O(|C| n^2) の時間で厳密に計算する。
  - 証明の要点：各ノードで (μ_v, M_v) がスコープの上の分布の一次・二次のモーメントであることを、高さに関する帰納法で示す。和ノードは混合なのでモーメントの重み付き平均、積ノードはスコープが互いに素で独立なので、異なる子の変数の積の期待値は期待値の積。各ノードの計算は O(n^2)。
- **定理 2（分解可能性は外せない）**：滑らかだが分解可能でない PC では、一次の期待値 E_p[X_1] の計算でさえ #P 困難。
  - 既知の帰着から従う（vergari2021 に近い結果があるかもしれないが、要確認。どの文献を引くかは未定）。
- 定理 1 の証明の英語の書き下しは LLM（Claude）に手伝わせた。数学の中身とアルゴリズムの実装は自分たちで書いた。

## 実験

- 二値の密度推定のベンチマーク Twenty Datasets（NLTCS から Ad まで 20 個）。PC は Strudel（dang2020）で各データセットに学習した。
- 課題：f(x) = (1^T x)^2（オンになる変数の数の二乗）の期待値。
- 比較：MC（10^4 サンプル、10 回の繰り返しの平均）。
- 結果（計算できた 18 データセット）：
  - 時間の中央値：QuadPC 0.21 秒、MC 3.4 秒（中央値で 16 倍速い）。
  - MC の相対誤差（QuadPC の厳密値に対して）：中央値 1.8%、最大 6.5%（Reuters-52）。
  - QuadPC の時間は n^2 にほぼ比例した（log-log の傾き 1.9）。
- Ad（1,556 変数）と BBC（1,058 変数）は、ノードごとの n^2 の表で 16 GB のメモリが足りず、計算できなかった。
- 計算機：CPU 1 台（16 GB）。GPU は使っていない。

## 限界

- 変数は二値だけ（連続の葉は、葉のモーメントが分かれば同じ形で扱えるはずだが、今回は試していない）。
- メモリが O(n^2)（ノードごと）で、1,000 変数を超えると苦しい。
- 二次まで。三次以上の多項式は扱っていない。
- 分解可能性が要る（定理 2）。

## 関連研究と bib のキー

- choi2020：Choi, Y., Vergari, A., and Van den Broeck, G. (2020). Probabilistic circuits: A unifying framework for tractable probabilistic models. Technical report, UCLA.
- khosravi2019：Khosravi, P., Choi, Y., Liang, Y., Vergari, A., and Van den Broeck, G. (2019). On tractable computation of expected predictions. NeurIPS 32.
- vergari2021：Vergari, A., Choi, Y., Liu, A., Teso, S., and Van den Broeck, G. (2021). A compositional atlas of tractable circuit operations for probabilistic inference. NeurIPS 34.
- dang2020：Dang, M., Vergari, A., and Van den Broeck, G. (2020). Strudel: Learning structured-decomposable probabilistic circuits. PGM 2020.
- kimura2025：我々の先行研究（AISTATS 2025）。一次の f（線形）だけを扱った。
- khosravi2019 は回帰回路の予測の期待値とモーメントを扱っているので、我々の結果とどこが違うかをはっきりさせる必要がある（構造の条件が違うはず。要確認）。我々の知る限り、一般の二次の f の厳密な期待値を、滑らかで分解可能な PC の上で O(|C| n^2) で示したのは初めて。

## その他

- 投稿先は UAI。図（時間の比較、n に対する時間）はまだ無い。
