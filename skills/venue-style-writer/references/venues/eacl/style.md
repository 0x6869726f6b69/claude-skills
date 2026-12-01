# EACL の文体：語の選び方・論証の運び・リズム

数字の出典は `corpus.md`。本文の数字は EACL 2023・2024・2026 の受賞論文 29 本、要旨の比較は受賞 29 本とそれ以外 918 本。精読は 29 本すべて（「x/6」はバッチの中の本数）。**すべて相関**で、本数が少ないので傾向として読む。ARR に共通の書き方は `../acl/style.md` も参照。

## 目次

1. 語の選び方
2. 論証の運び
3. 主張の強さ
4. リズム
5. 人称・態・時制・綴り
6. 引用と相互参照

---

## 1. 語の選び方

### 1.1 要旨で受賞論文に多い語・少ない語（要旨での使用率、受賞 vs それ以外）

| 多い | 少ない |
| --- | --- |
| *we present* 28% vs 14% | *we introduce* 3% vs 25% |
| *we show* 21% vs 12% | *we propose* 21% vs 31% |
| *we derive* 10% vs 3% | *crucial / pivotal / vital* 0% vs 7% |
| *in-depth / thorough* 7% vs 2% | *Specifically,* 0% vs 5% |
| | *extensive experiments* 0% vs 5% |
| | *fundamental* 0% vs 4% |

- *novel* は受賞の要旨の方が多い（35% vs 19%）。ただし精読では、自分の提案を *novel* で飾る受賞論文は少なく、何が新しいか（初めて測った現象、初めての資源）を名指ししていた。
- 本文の語（29 本中の論文の割合）：*utilize / employ* 79%、*novel* 62%、*significantly* 62%、*framework* 55%、*state-of-the-art* 45%、*extensive experiments* 10%。*extensive experiments* はほぼ使わない（ACL 25%、NAACL 6%）。

### 1.2 主張の動詞

- 本研究の導入："In this work, we …"（55% の論文）、"We present …"（34%）、"In this paper, we …"（34%）、"Here, we …"（21%）。
- 発見：*we find / we show / we observe*。新しい現象には名前を付ける："We call this [term] and argue that it differs from [known phenomenon] in two respects."
- 推奨：*should*（Recommendation、Guideline）。

## 2. 論証の運び

### 2.1 測り方を問う

- 受賞論文の多くは、評価の作法・指標・人の判断・モデルの限界の診断を主題にしていた。手法で性能を競う論文は少数。
- **集計した指標を分解する**：全体では互角でも、成分（適合率と再現率、言語、長さ、変種）で逆の傾向を見せる。"[Property] is not a single, fixed property of [models]: it shifts with [factor 1] and [factor 2]."
- **指標の定義と実装のずれを指摘する**："The commonly used implementation of [metric] deviates from its stated definition in [N] respects."

### 2.2 代替説明を自分で立てて潰す

- "One might ask whether [observation] simply reflects [benign explanation]." → 統制 → 結果。
- **種類の違う証拠を重ねる**：分布の偏り、同じ種類の別のデータでの違い、対照実験、の 3 つで退ける。
- **名前を付けた統制**：「情報を与えない条件でも解けるなら近道がある。偶然の水準に留まるので近道は無い」のように、統制の論理を 1 文で言う。
- 自分の設定にも疑いを向ける：調整した重みも一種の教師だと認め、調整しない版を併記する。

### 2.3 gap を監査・前提・食い違いで立てる

- **監査**："Through an audit of [N] [papers], we find that [k] ([p]%) [do not do X]."（評価・メタ研究の受賞論文）
- **暗黙の前提の指摘**："Previous assessments of [object] were based on [procedure]; this tacitly assumes that [property] is uniform."（無作為の標本の品質は一様、英語が原言語、テンプレートの順序は恣意的、など）
- **先行研究の食い違い**："Prior work disagrees on whether [technique] helps: [A] reports [benefit], whereas [B] points to [risk]."
- 他分野の手順を骨組みに借りる（医学の体系的レビューの段階を小節の名前にする）。

### 2.4 人と言語の学問を使う

- **対立する理論の予測を先に書く**："We compare two accounts of [process]: on [account A], …; on [account B], …. If [pattern P] appears before [pattern Q], this would support [A]."
- 言語学式の最小対（例文 (1a)/(1b)）で、何を統制したかを見せる。
- 結果の説明に言語の近さ（語彙・類型）や言語の社会的地位を使う。
- 精読の複数のバッチで、獲得理論、形式意味論、心理学・哲学、人類学の方法を、問いの設定と解釈の両方に使う論文があった。2027 年のテーマ "The Human in Language" に合う。

### 2.5 言語と範囲を名指しする

- 英語だけでも "English" と書く（受賞論文の 76%）。書かない受賞論文（Best を含む）もあったが弱点。
- 多言語・低資源の論文は、語族・文字・話者の規模・変種、入れられなかった言語と理由まで書く："Our study covers only [k] of [N] [languages]; the selection was driven by [budget] and by [the availability of native speakers]."
- 話者共同体との関わりを書く（母語話者を翻訳者・評価者として雇う、地元のネットワークで変種をそろえて募る、共同体の承認を記録する）。
- 主張を対象言語の範囲に限る。

### 2.6 控えめに、しかし提言ははっきり

- 事実は控えめに（"should be read as a lower bound"、"could"）、慣行への評価と提言ははっきり書く。
- 自分の結果に釘を刺す："We caution against reading too much into this ranking: [reason]."
- 不利な指標を隠さず、手作業の分析で指標の偏りを示し、次の評価を足す動機にする。

## 3. 主張の強さ

- ヘッジ語は 1,000 語あたり 2.8（p10–p90 は 1.0–5.2）、強調語は 3.7（2.3–6.9）。ACL（3.0 / 4.6）・EMNLP（3.0 / 3.1）・NAACL（3.75 / 3.6）と同じ範囲。
- **検定**：34% の受賞論文が統計的な検定（Wilcoxon、bootstrap、McNemar）を書く。検定の無い *significantly* / *obviously* は弱点として挙がった。
- 小さな標本（数百件）の小差を「上回る」と断言しない。

## 4. リズム

| 節 | 平均文長の中央値（語） | 12 語未満の文 | 35 語を超える文 |
| --- | --- | --- | --- |
| 要旨 | 23.0 | 9% | 9% |
| 序論 | 25.9 | 11% | 20% |
| 関連研究 | 25.4 | 12% | 16% |
| 手法 | 24.0 | 16% | 12% |
| 実験 | 21.7 | 17% | 12% |
| 結論 | 23.3 | 7% | 13% |
| Limitations | 20.1 | 16% | 11% |

- 序論と関連研究の文が長い（35 語を超える文が 2 割）。1 文に条件と理由を詰める論文が多いが、平均 33 語の論文は読みにくいと挙がった。
- **太字の段落見出し（`\paragraph`）**で区切る（精読でほぼ全部）。発見の文を見出しにすると、見出しだけで結論が読める。
- 600 語を超える結果の段落は弱点。

## 5. 人称・態・時制・綴り

- *we* は 1,000 語あたり 16.5 回と、ACL 系の受賞論文で最も多い（ACL 13.8、EMNLP 11.8、NAACL 15.2）。*our* は 5.1 回。受動態の目安は 10.0 回。
- 主張・発見は現在形、手順は過去形でよい。1 本の中でそろえる。
- **英国式の綴り**（*favour, analyse, behaviour*）の受賞論文が複数あった。どちらでもよいが、1 本の中でそろえる。
- 自分の先行研究は第三者として書く（ARR の規定）。

## 6. 引用と相互参照

### 6.1 引用

- natbib の著者・年：括弧の引用 `\citep{}`（29/29）、名前を主語にする `\citet{}`（83%）。
- 真似しない書き方（受賞論文にもあった）：
  - 括弧の引用を主語・名詞にする（"(Smith et al., 2020) show"）。精読の 1 バッチで 3/6。
  - 名前の二重表記（"Smith et al. (Smith et al., 2020)"）。
- 新しい資源は、言語・出典・ライセンス（CC BY-SA など）・公開の条件を本文に書く。

### 6.2 相互参照

| 形 | 使う論文（29 本中） |
| --- | --- |
| Figure / Fig. | 90% / 3% |
| Table | 93% |
| Section / Sec. | 59% / 10% |
| Equation / Eq. | 14% / 7% |

- 略さない形（Figure / Table / Section）がほぼ全部。ACL のテンプレートは節に番号を付けるので、"Section 4" で指す。
