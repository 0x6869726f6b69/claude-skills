# EMNLP の文体：語の選び方・論証の運び・リズム

数字の出典は `corpus.md`。

- 本文の数字：EMNLP 2025・2026 の受賞論文 60 本。
- 要旨の比較：main の巻の受賞 96 本 vs それ以外 4,417 本。受賞が少ないので z の値は小さく出る。z が負なら受賞で少ない。
- ACL と共通する書き方は `../acl/style.md` にも詳しい。
- **すべて相関**。

## 目次

1. 語の選び方
2. 論証の運び
3. 主張の強さ（範囲・ヘッジ・検定）
4. リズム（文と段落の長さ）
5. 人称・態・時制
6. 引用と相互参照
7. 言語・人・LLM の書き方

---

## 1. 語の選び方

### 1.1 受賞の要旨で少ない語・形

| 語・形 | 要旨での使用（受賞 / それ以外） | z | 代わりに |
| --- | --- | --- | --- |
| we propose | 28% / 43% | −2.9 | *we introduce / we show / we find / we ask*、または発見を主語にする |
| extensive experiments | 3% / 11% | −2.4 | 評価の範囲を具体的に（"across [N] models and [M] languages"） |
| mechanism | 4% / 12% | −2.3 | 何がどう働くかを動詞で言う |
| コードのリンク・"code is available" | 10% / 19% | −2.2 | 要旨には書かない（投稿版は匿名） |
| utilize / employ | 4% / 10% | −2.0 | *use* |
| state-of-the-art | 8% / 15% | −1.9 | 比較の相手と条件を名指しする |
| However,（文頭） | 22% / 31% | −1.9 | 1 文目で文脈と限界を *yet / but* でつなぐ |
| novel | 10% / 17% | −1.7 | 新しさは対比で示す |

- log-odds で受賞の要旨に少なかった語：*demonstrate, propose, extensive, baselines, code, datasets, limitations, knowledge, mechanism, limited, github, experiments, structural, reducing, leading, failure, rely, designed, furthermore, strong, real-world, control, outperforms*。
- → 「既存手法は限界がある。我々は強い性能の枠組みを提案し、広範な実験で有効性を示し、コードを公開する」という定型の言い回し。

### 1.2 受賞の要旨に多い語・形

| 語・形 | 要旨での使用（受賞 / それ以外） | z |
| --- | --- | --- |
| surprisingly / surprising | 3.1% / 0.9% | +2.2 |
| We から始まる要旨 | 11.5% / 4.8% | — |
| 問いのタイトル | 5.2% / 2.7% | +1.5（傾向） |

log-odds で多かった語：*expressions, variation, randomly, era, conformal, methodological, hypotheses, LLM-generated, reliably, dialect, tone, theories, fairness, experiment, MT, disparities, explanation, decoder-only, pragmatic, speech, analyses, suggesting*。
- → 受賞の EMNLP 論文は、**仮説と理論（*hypotheses, theories, explanation*）、言語の変異と話者（*variation, dialect, tone, pragmatic, speech*）、公平性と測定の信頼性（*fairness, disparities, reliably, conformal*）** の語彙で要旨を書く。

### 1.3 本文で控えめにする語

受賞論文の 1,000 語あたりの p90 を超えたら、多いと考える。

| 語 | p90 | 補足 |
| --- | --- | --- |
| *approach* | 2.3 | |
| *framework* | 2.3 | |
| *strategy* | 1.9 | |
| *achieves* | 1.8 | |
| *enhance* | 1.4 | |
| *mechanism*、*utilize / employ* | 1.3 | |
| *significantly* | 0.8 | 55% の論文が使う。検定した差だけに（3 節） |
| *novel* | 0.8 | 47% の論文が使う |
| *we propose* | 0.8 | 57% の論文が使い、他の学会（約 80%）より少ない |

- *extensive experiments* は 13%、*state-of-the-art* は 28% の論文にしか出ない。性能の競争より、何が分かったかで書く学会。
- 誇張語の連打（ある論文の *surprising* 8 回など）、宣伝調の語、"the first" の繰り返しは、受賞論文にもあったが真似しない。2025 年の受賞論文に多く、2026 年は減っていた。

### 1.4 主張の動詞

- *we introduce* は 75% の論文が使う。*we observe* は 67%、*we show (that)* は 42%、*we propose* は 57%。
- 分析の論文は *we find / we show / we argue / we hypothesize*、資源の論文は *we introduce / we release*、手法の論文は *we introduce / we propose*。
- **現象・失敗に名前を付ける**："We refer to this failure mode as [term]."、"We trace this behavior to what we call [name]: [definition]." 名前は序論で付け、見出しと Limitations で同じ語を使う。

## 2. 論証の運び

### 2.1 問いを転換する・通念を検証する

- **問いの入れ替え**："We replace the question '[old]?' with '[new]?'"。以後の手法・評価・分析を、すべて新しい問いから導く。
- **通念の検証**："[Prior studies] establish [A], but leave open whether [B]."、"Is [effect] a limit of [capability], or a confusion between [task A] and [task B]?"
- **思考実験で始める**：具体例 1 つで、問いの必要性を見せる。
- **概念の区別で gap を作る**："This behavior is related to, but different from, [concept 1] and [concept 2]: …"

### 2.2 他分野の枠組みを借りる

- 言語学・翻訳学・心理学・認識論・法・神経科学の枠組みを、**設計の原理か解釈の物差し**として使う（精読でバッチごとに 5–6/8）。
- 概念を具体例 1 つで定義し、中立な用語を引用つきで決める（"We adopt [term] as a deliberately neutral label …"）。
- 飾りとして引くだけの使い方はしない。

### 2.3 代わりの説明を、条件つきの予測と統制で消す

- 型："If [alternative] were responsible for [effect], then [manipulation] should bring it down to [reference level]. [Observed result]; [alternative] alone therefore cannot account for [effect]."
- 統制の例：
  - 同じ内容の入力どうしの比較（書き換えたペア）
  - 長さ・頻度・綴りをそろえた部分集合
  - ランダムな対照（matched random pruning）
  - 傾向スコアでそろえた群
  - 反対の結果を予測する対照タスク（"where [alternative] would predict the opposite"）
- **既存の説明を 1 つずつ退ける**：(i)(ii)(iii) を予告し、予測 → 結果 → 棄却を繰り返す。
- **相関から介入へ**："The link observed so far is correlational; we next manipulate [A] directly."
- **関門を置く**：介入が成功したときだけ、次の測定に進む。

### 2.4 発見ごとに含意を言う

- 結果の見出しを発見の文にし、"Takeaway [N]." や "Implications:" で 1 文の含意を添える。
- 結論の 1 文目で、結果の読み方を言い切る："[Agreement on A] does not imply [agreement on B]."

### 2.5 不利な結果と費用を正直に書く

- "[Intervention] restores [metric] only in part and only for [subset]."
- 費用を先に書き、総量で取り返せるかを示す。資源の制約がある環境では利点が残らないことも書く。
- 見出しの数値を自分で限定する："Given that [estimation step] compounds uncertainty, we report these figures as approximate magnitudes."

## 3. 主張の強さ（範囲・ヘッジ・検定）

- ヘッジ語は 1,000 語あたり 3.0（p10–p90 は 1.3–5.8）で、ACL と同じく 7 学会で最も多い。強調語は 3.1（1.6–5.5）と少ない。解釈の文は丁寧にヘッジし、測った事実は断定する。
- **範囲を自分で切る**：
  - 「[結果] は [X] として読むべきで、[Y] ではない」（2026 年の受賞論文に多い）
  - "We do not equate [diagnostic evidence] with [downstream evidence]."
  - 英語だけの研究なら、そう書く。
- **検定**：
  - 受賞論文の 37% が書く（ACL 24%）。並べ替え検定、ブートストラップ、信頼区間（8%）。
  - "significant(ly)" は検定した差だけに使う。検定していない差（部分集合の比較、統制の結果）は、数値と向きで言う。
  - 検定なしで *significantly* を使う受賞論文もあったが、真似しない。
- **因果と相関を書き分ける**。厳密な部分（定理・統制）と外挿の部分を明示する。

## 4. リズム（文と段落の長さ）

| 節 | 平均文長の中央値（語） | 12 語未満の文 | 35 語を超える文 |
| --- | --- | --- | --- |
| 序論 | 25.2 | 12% | 17% |
| 関連研究 | 23.6 | 18% | 16% |
| 手法 | 21.8 | 18% | 12% |
| 実験 | 21.2 | 19% | 9% |
| 結論 | 21.9 | 10% | 9% |
| Limitations | 20.6 | 15% | 8% |

- 序論は長めの文で文脈と条件を述べ、gap を短い断定文で言い切る（"Neither line [does X]."、"We call this effect [term]."）。
- 序論は 3–6 段落と短い。段落が 250 語を超えたら分ける。
- 略号を次々と出さない。初出で展開し、使う数を絞る。

## 5. 人称・態・時制

- *we* は 1,000 語あたり 11.8 回（p10–p90 は 8.0–16.8）、*our* は 4.0 回、受動態の目安は 8.1 回。データの作り方と注釈の手順は受動態でもよい。
- 時制：発見と主張は現在形、実験の手順は過去形でもよい。1 本の中でそろえる。
- *In this paper / In this work* は 35–42% の論文が使う。1 回だけにする。

## 6. 引用と相互参照

### 6.1 引用の形式

- **60 本すべてが natbib の著者・年**。主語にする引用（"[Author] ([Year]) show"）は 73% の論文が使う（ACL 65%）。
- 先行研究の主張・結果を論拠にするときは `\citet` を主語にする。手法・資源を名指すときは「名前 (Author, Year)」にする。
- 括弧の中に並べるときは `\citealp`。
- **真似しない誤用**（受賞論文の多くにあった）：
  - `\citep` を名詞として使う（"as shown in (Smith et al., 2024)"）
  - `\citet` を括弧の中に入れる、セミコロンでつなぐ
  - 著者名を二重に書く
- 大きな引用の束（10 本を超えるもの）は、2025 年の受賞論文に多かったが、代表例に絞る。

### 6.2 相互参照

| 形 | 使う論文（60 本中） |
| --- | --- |
| Figure / Fig. | 90% / 15% |
| Table / Tab. | 98% / 3% |
| Section / Sec. | 50% / 7% |
| Equation / Eq. | 13% / 20% |

- **略さない形（Figure / Table / Section）**が多数（ACL と同じ）。
- 付録は "Appendix [X]" と呼ぶ。95% の論文が本文から付録を指す。

## 7. 言語・人・LLM の書き方

| 項目 | 本文にある論文（60 本中） |
| --- | --- |
| "English" と名指し | 48% |
| 多言語・N 言語 | 27% |
| 注釈者・クラウドワーカー | 32% |
| 報酬 | 20% |
| 一致度（κ など） | 20% |
| 人手評価 | 42% |
| プロンプトの詳細 | 82% |
| LLM の名前（GPT-4、Llama、Qwen など） | 90% |
| 汚染への言及 | 25% |
| seed・ばらつき | 42% |
| ライセンス | 7% |

- **言語**：対象の言語を名指しする。英語だけの研究で一度も "English" と書かない受賞論文が約半数あったが、真似しない（"English" を米国英語などと定義する範囲の書き方が良い手本）。
- **人**：注釈者・参加者の人数・属性（母語話者か、専門家か）・報酬・一致度・倫理審査を書く。受賞論文でも、報酬と倫理審査を本文に書くのは少数だった。本文か倫理の節に書く。
- **LLM**：
  - モデル名と版（日付）、温度、回数を書く（日付まで書く受賞論文は少数）。
  - 判定・ラベル付けに使うなら、人との一致を本文で示す（精読で約半数が示していた）。
  - 評価データが学習に入っていないか（汚染）に触れる。
- **AI を執筆に使ったら**、Responsible NLP checklist で申告し、採択版の Acknowledgements に書く。受賞論文の数本は本文の謝辞で開示していた。
