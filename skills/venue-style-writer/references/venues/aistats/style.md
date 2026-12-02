# AISTATS の文体：語の選び方・論証の運び・リズム

根拠：AISTATS 2024–2026 の受賞 11 本と Oral 75 本の本文の集計、40 本の精読、最高評価 85 本とそれ以外の採択 1,061 本の要旨の比較（`corpus.md`）。数字は論文の割合か 1,000 語あたりの回数。

AISTATS の文章は、ML の会議（ICML・NeurIPS・ICLR）と学習理論（COLT）の間にある。手法と実験を持つが誇張は少なく、定理を持つが証明は付録に送り、統計の言葉と ML の言葉の両方で書く。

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

語を使った論文の割合（AISTATS / ICML / NeurIPS / ICLR / COLT）。

| 語 | AISTATS | ICML | NeurIPS | ICLR | COLT | 読み方 |
| --- | --- | --- | --- | --- | --- | --- |
| *state-of-the-art* | **29%** | 50% | 62% | 52% | 18% | 自分の手法に使うなら、具体的な比較つきで（精読で自分に使ったのは 40 本中 4 本ほど） |
| *scalab-* | 22% | 40% | 35% | 32% | 2% | 規模の売り文句は少ない |
| *zero-shot* / *training-free* | 0% / 0% | 12% / 8% | 13% / 5% | 27% / 3% | 0% | 流行の語を使わない |
| コードの公開の文 | 14% | 28% | 27% | 27% | 0% | URL は 42% にあるが、「公開する」の宣言は少ない |
| *limitation* | 51% | 68% | 72% | 52% | 28% | 限界は語でなく範囲の文で書く論文も多い |
| *in this paper* | 59% | 44% | 48% | 58% | 67% | 提案の導入は *In this paper / work, we* |
| *we introduce* | 53% | 76% | 62% | 78% | 55% | *we propose*（70%）・*we present*（58%）と並ぶ |
| *Equation (N)* | 37% | 24% | 22% | 15% | 25% | 式の参照は略さない（*Eq.* 23%） |
| *Section N* | 80% | 65% | 67% | 62% | 87% | *Sec.* は 7% |

本文の語（論文の割合。受賞 11 本 / Oral 75 本）：

- *we show* 67%（55% / 69%）、*we propose* 59%（73% / 57%）、*we prove* 30%（45% / 28%）、*we establish* 21%、*we derive* 21%、*we develop* 24%。
- *consistent / consistency* 42%、*asymptotic* 40%、*inference* 45%、*estimator* 37%、*uncertainty* 31%、*provably* 26%、*tight* 19%、*minimax optimal* 5%。統計の語彙（一致性、漸近、推定量、事後分布）が ML の会議より多い。
- *outperform* 47%（受賞 82%、Oral 41%）、*significantly* 55%、*enhance* 29%、*extensive experiments* 9%（KDD 70%）。
- *Remark* 49%（受賞 18%、Oral 53%）、*Intuitively* 8%（受賞 18%）、*simple* 70%（受賞 82%）、*surprising(ly)* 19%。

要旨（最高評価 85 本 vs それ以外 1,061 本）：

- 最高評価で少ない：*novel*（17% vs 26%）、*utilize / employ*（6% vs 14%）、*effectiveness*、*significantly*、*proposed*、*challenge*、*applications*。
- 最高評価で多い：*observational*、*tractable*、*probabilistic*、*modeling*、*family*、*reliable*、*decisions*、*crucial*（13% vs 5%）。
- 受賞の要旨（miniconf に要旨がある 9 本）に *novel* は 0 本、*state-of-the-art* も 0 本。

### 1.2 結果の強さを言う語

- 理論：*consistent*、*asymptotically exact*、*identifiable*、*sound but not complete*、*provably*、*minimax optimal*、*optimal or nearly optimal*、*problem-dependent*、*up to logarithmic factors*、*closed-form*、*polynomial-time*。範囲つきで：*under mild assumptions*、*in the regime where …*、*for every finite [n]*（漸近でないこと）。
- 実験：*competitive*（並ぶが勝ってはいない、の意味で正確に）、*on par with*、*comparable to*、*improves over [baseline] in k of m settings*。
- 単純さ：*simple to implement*、*a few lines of code*、*closed-form*、*no tuning parameters*。受賞論文は単純さを美徳として前に出す（精読で 5/8 のバッチ）。
- *the first* は範囲（設定・regime）と一緒に。*to the best of our knowledge* は 12%。
- 他人の仕事にだけ使う語：*breakthrough*、*remarkable*。

## 2. 論証の運び

### 2.1 問いを 1 文で立てる

受賞・Oral に共通する強みは、中心の問いが 1 文で言えること。型は 5 つ。

1. **仮定を 1 つ外す一般化**："Existing [methods] assume that [assumption]; we relax this by …"（専門家が固定 → 母集団から来る、有限次元 → 関数空間、i.i.d. → 繰り返しの特徴）。
2. **通念・慣行の訂正**："Contrary to common practice, we find that [simple method] performs on par with …"（受賞の Best Student Paper 2026）、「この結果は boosting が正則化問題を解くという解釈を否定する」。
3. **理論と実践の溝**："While [method] performs well in practice, [aspect] remains poorly understood."（精読で 5/8 のバッチ）。
4. **2 つの系譜の交点**："[Line A] offers [strength] but lacks [property], and [line B] guarantees [property] but cannot …"（精読で 4/8 のバッチ）。
5. **先行研究の主張・open problem**：先行研究が open problem としたものを解く、先行研究の否定的な主張を条件つきで覆す（Remark で 1 つずつ照合する）。

問いを独立した行に置く（*We ask: …?*、RQ1・RQ2）型は 2025–2026 年の論文に出てきた。答えを先に予告する（「一般には否、実務的な場合は可」）と、次の節の割り当てが分かる。

### 2.2 欠点を数え、同じ順に応える

- 既存手法の欠点を *Firstly / Secondly / Finally* で数え、貢献や手法の利点を *First / Second / Finally* の同じ順に並べる（受賞の学生論文、精読で各バッチ 1–3 本）。要旨で "Three contributions underpin these conclusions." と予告する。
- 背景の節を競合手法のレビューとして書き、欠点を 3 つ挙げ、手法の節の冒頭で 1 対 1 に回収する（受賞の Best Paper 2026）。
- 素朴な解を先に示して退ける：*A naive way to … is to …; however, this leads to [cost], so we instead …*。否定の結果（Proposition 1：素朴な拡張は壊れる）で新しい定理の必要性を作る。

### 2.3 両方の読者に橋を架ける

AISTATS の読者は統計と ML の両方にいる。精読の各バッチで 5–8 本が橋を明示していた。

- **用語の併記**：*features (or predictors)*、*high-probability bounds (or confidence intervals)*、*score function (i.e., REINFORCE-like)*、*also known as*、*often called … or …*。
- **言い直し**：ML の仕組みを統計の概念で（注意機構＝重みつきの pooling で GLMM に帰着、線形の摂動＝Laplace 近似、反復の第 2 段＝最尤推定）。統計の手続きを ML の語彙で（EM の更新を「学習率」「momentum」で語る）。
- **定義の直後の言い換え**：測度論・確率論の定義を置いたら、*Informally, …* / *Roughly speaking, …* / *In other words, …* で言い直す（精読で 5/5）。
- **分野で意味がずれる語を定義する**（*score function* を対数密度の勾配と定義する、など）。
- 統計の標準例（8 schools）と道具（CLT・信頼区間、共役事前分布、proper scoring rule、ランダム行列）を ML の対象に当てる構図（精読で 6/8 のバッチ）。統計の古典（Stein、潜在結果、Mercer）まで系譜を遡る。
- 統計の読者向けには、データの生成のモデル・識別の仮定・信頼区間・標本計算量を定理の前に言葉で置く。ML の読者向けには、応用と実装（JAX、GPU）を書く。

### 2.4 定理を読ませる

- 前：*The next result shows how [method] exploits [structure].* / *We make this intuition precise in the following theorem.* / 定義の前に非形式の 1 文 → *Formally, …*。
- 後：*Theorem 2 shows that …* / *In words, …* / *Intuitively, …* / *The main takeaway of this proposition is …*。続けて *Notably, this improves …*、*When …, it reduces to …*、*Assumption 2 is mild: …*。
- **観察から定理へ**：定理の前に実データの図で現象を見せ（「対称なら平均が一致し、非対称ならずれる」）、*We now formalize this result.* で定理に入る（受賞の Best Paper 2025）。読者は定理を読む前に結論を見ている。
- **適用範囲を両側の例で**：条件を満たすが強く誤指定された例 → 条件を破る例（二峰、歪み）を、太字の見出しで並べる。
- **見方を 1 文で転換する**：*Although [iterates] do not converge, their [distribution] does.* *Rather than treating [phenomenon] as noise, we model [algorithm] as [mathematical object].*
- **範囲の段落**：仮定が何を買っているか、どこまで広がりそうか、非形式の拡張は形式の保証でないことを 1 段落で分ける。

### 2.5 理論と実験をつなぐ

- 理論が主の論文は、実験の役割を明言する：「予測の確認」「理論の外（ランダムな誤差、仮定の誤指定）」「例示」。*Our experiments are not designed as a benchmark; they test the prediction of Section 4 that …*。
- 予測を先に書いて受ける：*We expect … / As expected, … / In contrast, …*。結びは *Consistent with Theorem 2*、*as theory predicts*、*confirming the analysis in Section 4*。
- 1 つの見方で新しい手法と既存の手法の失敗を同時に説明した論文は、実験でもまずベースライン同士の順位が理論どおりかを見せてから、自分の手法を出していた。
- 定理を実務の規則に言い換える（不可能性の結果 → ステップ幅の上限、上界の中の量 → 推定の方法と比の目安）。*Practical implications*、*Insights for practitioners* の節。

## 3. 主張の強さ

- ヘッジ語は 1,000 語あたり 1.7（受賞 2.8）、強調語は 3.0（UAI 2.6・COLT 2.9 に次いで少ない。ICML 3.7、NeurIPS 4.8、KDD 5.2）。
- **範囲を自分で切る**：*Note that it covers only …; it does not imply …*、*We do not address … here*、*Because we do not assume [strong condition], we cannot expect [stronger guarantee]*。結果の範囲を限定する文は精読の各バッチでほとんどの論文にあった。
- **負けた条件を書く**：*[Baseline] is best on [subset], which we attribute to its [inductive bias]*、*When [data condition], one should not expect large gains over [baseline]*。手法の代償を貢献の段落で先に認める（「追加の計算量は … だが、疎な更新なので軽い」）。
- **保証の範囲を数字で言う Remark**：*sound but not complete*、「計算量は順伝播の約 4 倍」「上界は約 1.5 倍の過大評価で、深さとともに悪化する」。
- *significantly* は検定とセットで（検定を書く論文は 6%）。*we believe* は解釈と結論に限る。*may* が多い論文は主張の範囲を細かく限っている。
- **2027 年の AI の査読**は、根拠の無い主張、証明の穴、本文・表・要旨の食い違い、関連研究の誤った帰属を点検する。2026 年の論文の書き方（扱わないことの明言、厳密と発見的の区別、段落ごとに位置づけを 1 文で締める）に合わせる。

## 4. リズム

- 文長の中央値：要旨 22 語、序論と関連研究 23 語、手法・準備 20–21 語、実験 19 語、結論 21 語。
- 太字の段落見出し（`\paragraph{}`）を使う論文が多い（精読で 6–8 本 / 8 本）。本文の箇条書きは少なく（貢献の箇条書きは 24%）、使うなら 2–4 項目。
- 段落は働きごとに切る。序論の 1 段落目は 2–4 文で、すぐに対象に入る。
- **繰り返さない**：2027 年は明快さが第一の基準で、冗長・反復は不採択の候補。同じ説明を要旨・序論・本論で 3 回書かない。要旨の締めを「理論と実験が有効性を示す」のような中身の無い一般文にしない。
- 弱点（真似しない）：華美な語（*plethora*、*tremendously*、*quintessential*、*delve*）、感嘆符、コンマでつないだ文、スラッシュの略記の過密、推論でない所の *Hence*、誤字。英綴りと米綴りを混ぜない。

## 5. 人称・態・時制

- *we* は 1,000 語あたり 15.5（受賞 17.2）、*our* は 3.4。
- **受動態の目安は 9.1 で、EACL・UAI に次いで多い**（EACL 9.9、UAI 9.8）。統計の書き方の影響で、定義・設定・証明の案内は受動態が自然（*is defined as*、*is deferred to Appendix B*、*is assumed to*）。主張・貢献は *we* で能動態にする。
- 時制：自分の結果は現在形（*we show*、*Theorem 2 states*）、実験の手続きは過去形か現在形（論文の中で揃える）、先行研究は現在形か過去形。

## 6. 引用と相互参照

### 6.1 引用

- 著者・年（natbib）：括弧の (Smith et al., 2020) 87%、本文の Smith et al. (2020) 80%。**採択版は著者・年が必須**（投稿は番号でもよいが、一貫させる）。
- 最も近い先行研究 1–2 本は著者を主語にする（`\citet{}`）。それ以外はまとめて括弧（`\citep{}`）に入れ、代表 2–3 本＋ *see [survey]* にする。
- 括弧の引用を主語にしない（"(Smith et al., 2020) provides …" は "Smith et al. (2020) provide …" に）。
- 教科書や論文の定理・節の番号まで引く（*Theorem 3.1 of Smith et al. (2020)*）論文が精読で 4/8 のバッチにあった。証明を借りるときに有効。

### 6.2 相互参照

- Section 80%、Figure 74%、Theorem 74%、Lemma・Proposition 74%、Table 57%、Algorithm 57%、Definition 50%、Equation 37%、Assumption 28%、Appendix 88%。
- 略さない形（*Section 3*、*Figure 2*、*Equation (4)*）が多い（*Sec.* 7%、*Fig.* 23%、*Eq.* 23%）。論文の中で揃える。
- 仮定には番号を付け（*Assumption 2*）、定理の中で番号で参照する。
