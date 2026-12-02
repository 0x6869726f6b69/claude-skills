# COLT の文体：語の選び方・論証の運び・リズム

数字の出典は `corpus.md`。
- 本文の数字：COLT 2024–2026 の受賞 7 本と採択 53 本（PMLR）。統計はほぼ **採択論文の標準**。数式は抽出で崩れているので、語と文の数字は散文の部分の目安。
- 精読の数字：40 本を 8 本ずつ 5 つのバッチで読んだ（「x/8」はバッチの中の本数）。
- **すべて相関**。受賞は 7 本だけなので、受賞の特徴は傾向として読む。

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

| 語 | COLT（60 本中） | ほかの学会（使う論文の割合） | 書き方 |
| --- | --- | --- | --- |
| *we prove / theorem* | 100% | ICML 50%、NeurIPS 43%、KDD 48% | 主張の動詞の中心 |
| *we show (that)* | 85% | ICML 60%、ICLR 58%、KDD 30% | 結果の言い方の中心 |
| *fundamental* | 58% | ICML 58%、ECCV 68%、PAKDD 28% | 問いの重さを言うとき。多用しない |
| *surprisingly* | 33% | NAACL 40%、ACL 26%、CVPR 8% | 予想に反する結果を言うとき |
| *we propose* | **22%** | KDD 95%、CVPR 83%、ICML 61% | 手法より結果を言う。"we give / we design / we show" |
| *novel* | 43% | CVPR 80%、KDD 73%、ICML 48% | 受賞論文はほとんど使わない（0–1 回） |
| *significantly* | 53% | KDD 87%、ICML 69% | 統計の検定ではなく「大きく」の意味で使われる。レートの差で言う |
| *state-of-the-art* | 20% | CVPR 75%、ICML 54% | 比べた結果を著者・年で名指しする |
| *enhance* | **5%** | KDD 87%、ICML 52% | *improve* と、どの依存がどう変わるか |
| *extensive experiments* | **0%** | KDD 70%、ICML 24% | 使わない |
| *very / quite* | 72% | NAACL 71%、CVPR 23% | 削るか量で |

- 強調語は 1,000 語あたり 2.9 で、15 学会で最も少ない（EMNLP 3.1、ICML 3.7、CVPR 5.2）。受賞論文は 3.6 とやや多いが、*novel* はほとんど使わず、改善を **桁** で言う（「指数的に」「多項式から準多項式へ」）。
- 精読で弱点に挙がった語：自分の結果への膨らんだ形容（*remarkable, powerful, elegant*）、"the first" の繰り返し、流行の語から入る書き出し。

### 1.2 結果の強さを言う定型の語

- 上界・下界：*upper bound, lower bound, matching, nearly matching, tight, optimal, minimax optimal, near-optimal*。
- 範囲：*up to logarithmic factors, up to constant factors, in the regime [condition], for all [parameter] ≥ [value], whenever [condition]*。
- 計算量：*polynomial, quasi-polynomial, exponential, sample complexity, query complexity, oracle complexity, runtime*。
- 特徴づけ：*if and only if, necessary and sufficient, characterize, exactly*。

## 2. 論証の運び

### 2.1 問いを立てて答える

- 研究の問いを独立した 1 文（Question の環境、太字）にし、主定理を "We answer this question in the affirmative / negatively" で返す（精読で 1 バッチ 5–6/8）。
- 問いの出どころ：上界と下界の差（"leaves a polynomial gap in [parameter]"）、他の人の open question（"[Authors] ([year]) asked whether …"）、既存の手法の天井、広く使われている慣行の基本的な問い。
- **受賞論文の型**：
  - 広く使われている手法・慣行について基本的な問いを立てる（パラメータを知らない代償、k-fold の k の選び方）。
  - 既存の尺度では問いを書けないと言い、自分で尺度を定義する。
  - 最も単純な例（硬貨投げ、多数決）で下界を示す。
  - 既知の上界と合わせて、文献への判定（「この方法はこの意味で最適」「この理論ではこれは保証できない」）を言う。
  - 1 つの概念上の一手から複数の結果を出す。

### 2.2 既存の手法が届かない理由を先に言う

- 「素朴な方法 → なぜ失敗するか → 鍵となるアイデア」の段落（精読で 1 バッチ 6–8/8）："A natural approach is to [X]. Unfortunately, [precise obstruction], so this yields at best [weak bound]. Instead, we [key idea]."
- 鍵となるアイデアを 1 文で言う（1 バッチで 7/8）："Our key observation is that …"。
- 理想化から入る："Suppose for a moment that [idealization]. Then … In reality, [complication]; our main technical step shows that … still holds."
- 定数分の差が小さく見えるときは、それがなぜ必要かを反事実で示す（「この改善が無いと [応用] は得られない」）。

### 2.3 定理を読ませる

- 定理の直後に、平易な言い直し（"In words, …"、"Theorem 3 shows that …"）、先行との差（"improves the dependence on [parameter] from [old] to [new]"）、tight さ（"matches the lower bound of … up to …"）を 1–3 文で（精読でほぼ全部）。
- 特別な場合に当てはめる（"It is instructive to instantiate Theorem 2 for …"）。特別な場合で既知の結果に戻ることを言う（"When B = 1, we recover …"）。
- 仮定が外せないことを 1 文の反例で示す（"The assumption that [A] cannot be dropped: …"）。
- 見かけの矛盾を先に解く（"This may appear to contradict [prior result]. It does not: …"）。
- 主張の範囲を自分で言う（"We stress that this does not imply [stronger statement]; it only shows …"）。

### 2.4 学習の言葉に戻す

- 幾何・組合せ・確率の結果を、ベイズ誤差・学習曲線・標本複雑度の言葉に翻訳する（受賞論文）。
- 自分の手法の一部が「新しくない」ことを率直に言い、新しい部分を絞る（受賞論文）。

## 3. 主張の強さ

- ヘッジ語は 1,000 語あたり 1.8（p10–p90 は 0.6–2.9）、強調語は 2.9（1.9–5.1）。受賞はヘッジ 1.4・強調 3.6。
- 強さは **限定つきの語** で言う。*optimal* は「どの尺度で、どの領域で、どの因子を除いて」と一緒に（精読で tight さを主張する論文は、いつも範囲を付けていた）。
- *the first* は 83% の論文が使う。範囲を限る（"the first [efficiency class] algorithm for [general setting]"、"to the best of our knowledge"）。
- 予想（conjecture）と定理を混ぜない。"we conjecture that [the gap] is [an artifact of our analysis / intrinsic]" と分ける。
- 実験は「理論を確かめる」範囲で言う（"consistent with the √B scaling predicted by Theorem 1"）。

## 4. リズム

| 節 | 平均文長の中央値（語） | 12 語未満の文 | 35 語を超える文 |
| --- | --- | --- | --- |
| 要旨 | 23.9 | 12% | 15% |
| 序論 | 24.9 | 12% | 17% |
| 関連研究 | 25.0 | 11% | 20% |
| Preliminaries | 22.7 | 18% | 15% |
| 主結果・証明 | 22.9 | 17% | 15% |
| 結論 | 23.5 | 12% | 9% |

- 長い文（35 語超）が ML 系より多い。条件・範囲・依存を 1 文に入れるため。読みやすくするには、主張の文を短く、条件を後ろの文に分ける。
- **太字の段落見出し**（\paragraph）：Notation、Organization、Concurrent work、Our results、Technical overview など（精読でほぼ全部）。
- 数式は文の一部として読ませる（"where …"、"i.e., …"）。表示式の後に必ず解釈の文を置く。
- 600–900 語の段落は弱点。働きごとに切る。

## 5. 人称・態・時制

- *we* は 1,000 語あたり 15.9 回（受賞 19.6）で多い。*our* は 4.7 回。受動態の目安は 8.1 回。"We show / we prove / we give / we establish" で主張し、証明の中も "we" で進める（"we first bound …, then …"）。
- 定理・主張は現在形。先行研究は現在形か過去形（"Smith et al. (2020) showed / show"）。1 本の中でそろえる。
- くだけた言い方（口語の強調、"pretty"、感嘆）は避ける（採択論文にもあったが弱点）。
- 自分の先行研究は第三者として書く（規定）。

## 6. 引用と相互参照

### 6.1 引用

- **著者・年**（natbib）：主語なら `\citet{key}` → Smith et al. (2020)、括弧なら `\citep{key}` → (Smith et al., 2020)。括弧の引用は 83%、本文の引用は 93% の論文。一部の論文は番号や英字のラベル（[ABC20]）を使う。投稿するテンプレートの既定に合わせ、1 本の中でそろえる。
- 他の人の問いに答えるときは名指しする："[Authors] ([year]) asked whether …"。
- 先行の上界・下界は、レートと一緒に引く："the best known bound of [X] (Smith et al., 2020)"。
- 真似しない書き方：`\citet` と `\citep` の取り違え（括弧の無い引用の列、"(Smith et al. (2020))"）。採択論文にもあった。

### 6.2 相互参照

| 形 | 使う論文（60 本中） |
| --- | --- |
| Theorem / Lemma・Proposition / Definition | 98% / 97% / 67% |
| Section / Sec. | 85% / 7% |
| Figure / Table | 45% / 35% |
| Equation / Eq. | 23% / 22% |
| Appendix | 87% |

- **略さない形（Theorem / Section / Figure）が多数**。定理・補題・定義の番号で論証を組む。
- 非形式の定理は形式の版の番号を添える："Theorem 1 (Informal; see Theorem 6 in Appendix B)"。
- 付録の証明を指す："The proof is deferred to Appendix C."（67% の論文が証明を付録に送る）。
