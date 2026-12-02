---
name: venue-style-writer
description: 論文の原案（日本語のメモ・英語の草稿）を、投稿先の学会で最高評価を受けた論文（Oral・Spotlight・受賞論文など）の書き方に合わせて、英語の論文本文に書き上げる。`/venue-style-writer CVPR paper.tex` のように学会名と原稿を付けて起動し、学会が無ければ選んでもらう。学会ごとのプロファイル（最高評価論文を精読・集計して作った語の選び方・論証の運び・定型表現・節の型・規定）に沿って書き、原稿の事実（数値・実験・引用）は台帳で管理して捏造せず、足りない所は \TODO{} で残す。対応は ICCV（2025）・CVPR（2025・2026）の Oral・Highlight、ECCV（2026 の Oral・Spotlight）、ICML・ICLR（2025・2026）・NeurIPS（2025）の Oral・Spotlight、ACL・EMNLP（2025・2026）・NAACL（2024・2025）・EACL（2023・2024・2026）の受賞論文、AAAI・AISTATS・UAI（2024–2026 の受賞と Oral）、COLT（2024–2026 の受賞と採択）、KDD（2025・2026 の受賞と採択）、IJCAI（2024–2026。推敲と点検だけ）、PAKDD（2024–2026。文法の修正と点検だけ）。「CVPR・ICCV・ECCV に出す論文を書いて」「ICML に投稿する原稿を Oral レベルに」「ACL・EMNLP・NAACL・EACL 向けに書き直して」「日本語のメモから英語論文を起こして」「要旨・序論を学会風に」などと頼まれたら、スキル名が出ていなくても使うこと。英文校正だけなら academic-writing-loop、誤りの検証は deep-review-modoki、査読→改訂のループは review2revise-loop。Use for drafting or rewriting a paper in the style of a venue's top-rated papers; profiles for ICCV, CVPR, ECCV, ICML, ICLR, NeurIPS, AISTATS, UAI, COLT, KDD, PAKDD, ACL, EMNLP, NAACL, EACL, AAAI and IJCAI.
---

# Venue Style Writer：最高評価論文の書き方で、原案を投稿先の水準に書き上げる

投稿先の学会で最高評価を受けた論文を読み込んで作った **学会プロファイル** に沿って、ユーザーの原案を英語の論文本文に書き上げる。中身（問題・アイデア・手法・結果）はユーザーのもので、このスキルが変えるのは **見せ方**（構成・論証の運び・語の選び方・リズム）だけ。

以下、`<skill_dir>` はこの SKILL.md があるディレクトリ、`<ws>` は作業フォルダ（原稿と同じ場所。無ければ作業ディレクトリ）、`<venue>` は学会の略称（小文字、例 `iccv`）。

## 対応している学会

| 分野 | 学会 | 状態 | プロファイル（`references/venues/` の下） |
| --- | --- | --- | --- |
| CV 系 | **ICCV** | 対応 | `iccv/` |
| | **CVPR** | 対応 | `cvpr/` |
| | **ECCV** | 対応 | `eccv/` |
| ML・データマイニング系 | **ICML** | 対応 | `icml/` |
| | **ICLR** | 対応 | `iclr/` |
| | **NeurIPS** | 対応 | `neurips/` |
| | **AISTATS** | 対応 | `aistats/` |
| | **UAI** | 対応 | `uai/` |
| | **COLT** | 対応 | `colt/` |
| | **KDD** | 対応 | `kdd/` |
| | **PAKDD** | 対応（ルールより文法の修正と点検だけ使用可） | `pakdd/` |
| AI 全般 | **AAAI** | 対応 | `aaai/` |
| | **IJCAI** | 対応（ルールより推敲と点検だけ使用可） | `ijcai/` |
| NLP 系 | **ACL** | 対応 | `acl/` |
| | **EMNLP** | 対応 | `emnlp/` |
| | **NAACL** | 対応 | `naacl/` |
| | **EACL** | 対応 | `eacl/` |
| その他 | — | 未作成（`references/adding_a_venue.md` の手順で作る） | — |

各プロファイルの元になった論文（年度・区分・本数）と学会ごとの注意は `references/venues/overview.md`、対象論文の一覧と集計の方法は各学会の `corpus.md` にある。

## 0. 起動と学会の選択

- `/venue-style-writer ICCV paper.tex` のように学会と原稿を受け取る。原稿はファイル（.tex / .md / .docx / .pdf / .txt）でも、チャットへの貼り付けでもよい。
- **学会の指定が無ければ**、質問ツール（AskUserQuestion など）で選んでもらう。1 問に出せる選択肢は 4 つまでなので、2 段で聞く。
  - 1 問目：「CV 系（CVPR・ICCV・ECCV）」「ML・データマイニング系（ICML・ICLR・NeurIPS・AISTATS・UAI・COLT・KDD・PAKDD）」「AI 全般（AAAI・IJCAI）」「NLP 系（ACL・EMNLP・NAACL・EACL）」。
  - CV 系なら 2 問目：「CVPR」「ICCV」「ECCV」。ML・データマイニング系なら 2 問目：「深層学習寄り（ICML・ICLR・NeurIPS）」「統計・不確実性・理論寄り（AISTATS・UAI・COLT）」「データマイニング（KDD・PAKDD）」で、3 問目でその群の学会を選ぶ（「ICML」「ICLR」「NeurIPS」／「AISTATS（ML と統計）」「UAI（不確実性・確率モデル・因果）」「COLT（学習理論）」／「KDD」「PAKDD（文法の修正と点検だけ）」）。AI 全般なら 2 問目：「AAAI」「IJCAI（推敲と点検だけ）」。NLP 系なら 2 問目：「ACL」「EMNLP」「NAACL」「EACL」。
  - それ以外の学会は自由入力で受け、プロファイルを作るか聞く。
  - 質問ツールが無ければチャットで聞く。
- **プロファイルが無い学会** を選ばれたら、そのことを伝えて次のどちらにするかを聞く。
  1. プロファイルを作る（`references/adding_a_venue.md`。論文 70–130 本の PDF を取得するので、件数・取得元・サイズの見込みを伝えて許可を得る。30–90 分かかる）
  2. 近い学会のプロファイルで代用する（WACV など CVF の 2 段組の会議 → CVPR か ICCV、COLING など ARR を使うほかの NLP の会議 → ACL・EMNLP・NAACL・EACL のどれか、ML 系のほかの学会 → ICML か ICLR（確率・統計に寄った会議なら AISTATS、確率モデル・因果・推論の会議〔PGM、CLeaR など〕なら UAI）、学習理論のほかの会議（ALT など）→ COLT、AI 全般のほかの会議（ECAI など）→ AAAI（IJCAI は推敲だけなので、本文を書くなら AAAI）、データマイニングのほかの会議（WSDM、WWW、CIKM、ICDM など）→ KDD（PAKDD は文法の修正だけなので、本文を書くなら KDD）。CV 系・ML 系・NLP 系をまたいで代用するのは勧めない：引用の形式、定理の比重、必須の節（ACL の Limitations、ICML の Impact Statement、NeurIPS の Paper Checklist、ICLR 2026 の LLM 利用の開示）が違う）
- 原稿のほかに、あれば受け取る：結果の数値・表、図（何が描いてあるか）、参考文献（.bib）、書いてほしい範囲（全部 / 特定の節）、最初から英語か日本語のメモか。足りなくても進め、無いものは `\TODO{}` にする。質問は 1 回にまとめる。
- **学会の規定が、AI による本文の生成を禁じているとき**（IJCAI。`ijcai/profile.md` の最初の節）：IJCAI の Generative AI Policy では、AI は **著者が自分で書いた文を磨くため（文法・綴り・文体）だけ** に使ってよく、文・アイデア・論証・分析・文献などの **新しい内容を生成してはいけない**。IJCAI 2027 の Call for Papers も「最初の文を AI に生成させない」と書いている。違反は剽窃・行動規範の違反として扱われうる。だから、このスキルは次のように動く。
  - **メモ・日本語の下書き・箇条書きから本文を書いてほしいと頼まれたら、書かない。** 規定を出典つきで伝え、できること（著者が英語で書いた草稿の推敲、形式・ページ数・匿名性・再現性の点検、プロファイルにある一般的な型の説明）を提案する。原稿に固有の論証（gap の文、貢献の箇条書き、タイトル案、定理の英文）も作らない。
  - **著者が自分で書いた英語の草稿なら、推敲モードで直す**：文法・綴り・語の選び方（誇張語を控える）・文のリズム・引用と参照の書式・匿名性（一人称の自己引用を第三者に）だけを直す。節・主張・論証・数値・文献を足さず、順序も変えない。足りない内容（限界、再現性の情報、関連研究など）は本文に書き足さず、notes で著者に伝える。2–5 節（台帳・物語の設計・書く）の代わりに、`ijcai/profile.md` の「推敲モード」の手順に従う。
  - 日本語で著者が書いた文章を英訳するのは、規定の「自分で書いた文を磨く」に入るか分からない。引き受けず、プログラム委員長（pcchair@2027.ijcai.org）に確かめるよう伝える。
  - 規定を回避する方法（AI に書かせて自分で書いたことにする、など）は勧めない。
- **PAKDD の場合**（`pakdd/profile.md` の最初の節）：PAKDD 2026・2027 の Author's Kit では、生成 AI は **文法の誤りの修正にだけ** 使ってよく、使ったら投稿フォームで申告して説明する。IJCAI より狭く、語の選び方や文のリズムも直せない。だから、このスキルは次のように動く。
  - **メモ・日本語の下書きから本文を書かない。序論の書き直しなど、文を作る依頼も引き受けない。** 規定を出典つきで伝え、できること（文法の修正、規定・構成の点検、プロファイルにある一般的な型の説明）を提案する。原稿に固有の論証（gap の文、貢献、タイトル案）も作らない。日本語の文章の英訳も引き受けない。
  - **著者が自分で書いた英語の草稿なら、文法修正モードで直す**：文法・綴り・句読点・冠詞・数の一致・時制の誤りだけを本文で直す。語の選び方（誇張語）・文の長さ・構成・引用の書式・匿名性・200 語を超える要旨は本文で直さず、notes で「何をどの方向に直すとよいか」を著者に伝える（置き換える英文は書かない）。2–5 節の代わりに `pakdd/profile.md` の「文法修正モード」の手順に従う。
  - notes に、投稿フォームでの申告の文案（文法の修正に生成 AI を使ったこと）を書く。

## 1. プロファイルを読む

`references/venues/<venue>/` を次の順で読む。

1. `profile.md`：**必ず最初に全部読む**。形式の規定（ページ数、匿名性、LLM 利用の方針）、数字の要約、最重要の原則。
2. `structure.md`：書く節の型を読む（全部書くなら全部）。9 節の表から論文の種類を選ぶ（ICCV：単一の洞察型 / 部品を積む型 / 効率型 / データセット型 / 分析型 / 理論・幾何型、CVPR：再定式化・単一の洞察型 / 部品を積む型 / 効率・システム・ハードウェア / 3D・幾何・最適化 / データセット・ベンチマーク / 分析・診断 / 応用・計測システム、ECCV：再定式化型 / 部品を積む型 / 3D・幾何・計算撮像 / 分析・診断 / データセット・ベンチマーク / 攻撃・プライバシー、ICML：理論 / 手法 / 分析 / ベンチマーク / Position、NeurIPS：理論 / 手法 / 分析・科学 / システム / D&B / Position、COLT：上界・アルゴリズム / 下界・困難さ / 特徴づけ / 新しい枠組み・モデル / 既存手法の解析 / 現象の理論的説明、UAI：広く使われる対象にレンズを当てる / 限界と最適な方法 / 識別・因果の理論 / 新しい定式化 / 推論・計算量 / 手法＋理論＋実験 / 不確実性の定量化・較正、AISTATS：理論が主 / 理論＋確認の実験 / 解析から手法を導く / 手法＋理論＋実データ / 手法＋実験 / 経験的な発見・通念の訂正 / 問いを骨格にする、ICLR：理論 / 理論＋手法 / 手法 / 分析・理解 / 大規模の実証・システム / データ・ベンチマーク、ACL：分析 / 資源・ベンチマーク / 手法 / 社会的影響 / テーマ、EMNLP：分析・解釈 / 評価方法・ベンチマーク / 資源 / 手法 / 社会的影響 / テーマ、NAACL：評価方法・測定 / 資源・ベンチマーク / 分析・理解 / 手法 / 効率・システム / 社会的影響・文化 / 低資源・テーマ / position・サーベイ、EACL：分析・言語学的な問い / 評価の作法・メタ研究 / 資源・低資源 / 手法 / 社会的影響 / 立場・質的研究、AAAI：理論・KR・形式手法 / 統合・橋渡し / 手法 / 資源・社会的影響（AISI）/ ベンチマーク / ゲーム理論・社会選択、KDD：Research の手法 / Research の理論・アルゴリズム・効率 / ADS（産業の応用）/ Datasets and Benchmarks / AI for Sciences、IJCAI：理論・計算量・KR / アルゴリズム・最適化の理論 / 理論と実証 / 手法 / 応用・検証、PAKDD：手法 / 理論・アルゴリズム / 応用・効率 / LLM の応用。IJCAI・PAKDD では型を書くためでなく、推敲・診断の観点に使う）。
3. `style.md`：語の選び方・論証の運び・主張の強さ・リズム・時制・引用と相互参照（ACL は言語・データ・人の書き方も）。**2 節（論証の運び）が最も重要**：どの学会でも、精読した論文の評価の差は語の飾りより論証の組み立てに表れていた。
4. `phrasebook.md`：書きながら、働き（move）ごとに引く。IJCAI では 1–3 節（誇張語の置き換え・引用の書式・接続の語）を推敲に使い、4 節の型は著者が自分で書くための参考として渡すだけにする（型を埋めて文を作らない）。PAKDD では本文の修正に使わず、notes の提案（著者が自分で直す）の根拠にだけ使う。
5. `corpus.md` と `stats.json`：根拠を確かめたいとき、`check` を走らせるとき。

## 2. 事実の台帳を作る（書く前に）

原稿から、論文に書いてよい事実を抜き出して `<ws>/<venue>_writing_notes.md` の「1. 事実の台帳」に表で書く。

| ID | 事実・主張 | 根拠（原稿の箇所、数値、図表） | 状態 |
| --- | --- | --- | --- |
| F1 | 提案手法は X で Y を Z% 改善 | 原稿 3 章の表 2（Y: 41.2 → 45.0） | 確定 |
| F2 | 既存手法は条件 C で失敗する | 図 3 の定性例のみ | 根拠が弱い |
| F3 | 学習なしで動く | 原稿に記述なし | 要確認 |

なぜ台帳を作るか：書き直しで最も起きやすい事故は、文章を「それらしく」するうちに、やっていない実験・無い数値・存在しない文献・言い過ぎの主張（"the first", "state-of-the-art on all benchmarks"）が混ざることだから。どの学会でも、著者は LLM を使ってよいが、内容（事実の誤り・実在しない文献の引用・剽窃）はすべて著者の責任になる。ICCV では見つかれば査読なしで不採択になりうるし、ACL は実在しない文献の引用を即不採択の対象と明記している。

- 本文に書く数値・比較・データセット名・引用は、台帳にあるものだけにする。ACL では注釈者の人数・一致度・報酬・言語の一覧も「事実」として台帳に入れる。
- 原稿に無いが論文に必要なもの（例：比較手法の数値、計算時間、限界）は `\TODO{...}` にし、台帳に「TODO」として残す。
- 一般に知られた数値（データセットのクラス数・規模、指標の慣習的な閾値、話者数など）や、ほかの論文の既知のレート・定理（標準の問題の下界、別の手法による改善など。COLT の評価で、スキルあり・なしの両方が関連研究に書き足した）も、原稿に無ければ本文に数値として書かず、`\TODO{...}` にする（例：`\TODO{conventional threshold for Krippendorff's alpha, with citation}`）。記憶の数値は正しくても出典を確かめられないので、台帳の外の事実になる。評価でも、スキルあり・なしの両方でこの失敗が出た。
- 文献は、ユーザーの .bib のキーか原稿に書かれた文献だけを引用する（ICCV・CVPR・ECCV は `\cite{}`、ICML・ICLR・AISTATS・UAI・COLT・ACL・EMNLP・NAACL・EACL は `\citep{}` / `\citet{}`（UAI はテンプレートが角括弧で出す：[Smith et al., 2020] / Smith et al. [2020]。丸括弧を手で書かない）。ACL・EMNLP・NAACL・EACL は `\citealp{}` / `\citeposs{}` も。NeurIPS は原稿の .bib と著者の好みに合わせ、決まっていなければ最高評価論文の多数派の番号形式 `\cite{}`。AAAI は `\cite{}` → (Smith et al. 2020)（著者と年の間にカンマなし）で、主語にするなら natbib の `\citet{}` → Smith et al. (2020)。IJCAI は推敲だけで、括弧の引用は `\cite{}` → [Smith et al., 2020]、主語は `Smith et al.~\shortcite{}` → Smith et al. [2020]。PAKDD は文法の修正だけなので引用の書式は原稿のまま（LNCS の番号 `\cite{}` → [1]。直す所があれば notes で伝える）。KDD は ACM の番号 `\cite{}` → [1] で、主語は手法名か人名 + 番号（`[Method]~\cite{}`、`Smith et al.~\cite{}` か `\citet{}` → Smith et al. [12]）にし、番号だけを主語にしない。キーと文献の組み合わせは変えない）。
  - 原稿に名前だけ出てくる文献（.bib のキーが無い）は `\cite{todo_midas}` のような仮のキーにし、notes の「文献の一覧」に、原稿のどこに出てきたかと一緒に載せる。
  - 原稿に無い文献を足したいときは、知っている論文でも `\TODO{cite: 著者 年 タイトルの手がかり}` とし、「追加を提案する文献（要確認）」として列挙する。実在の確認は著者に任せる。
- 主張の強さは根拠に合わせる（`style.md` の「主張の強さ」）。"first" や "state-of-the-art" は、ユーザーが根拠を示したときだけ使う。

## 3. 物語を設計する（書く前に）

`structure.md` の 0 節（物語の設計の 8 項目）に沿って、notes の「2. 物語の設計」に次を書く。ここが論文の質を決めるので、文章より先に固める。

- **一文要約**（英語）：何を示したか・どうやって・なぜ効くか。
- **gap とその根拠**：既存手法の限界を **原因まで** 言い、それを何で示すか。最高評価論文は証拠を 2 種類以上そろえる（自分の測定、失敗例の図、先行研究の暗黙の前提の指摘、理論的な議論、資源の不足）。原稿に根拠が 1 種類しか無ければ、使える証拠（原稿の数値・図から言えること）を探し、それでも足りなければ著者への提案に「gap を示す小さな実験」を書く。
- **鍵となる洞察**（key insight / key observation）：手法がなぜ効くかの一言。原稿から読み取れないときは候補を 2–3 案出し、「著者が確認する」と書く（勝手に決めない）。
- **Fig. 1 で伝える 1 つのこと**と、そのキャプション案（ICCV・CVPR は 1 ページ目の teaser が標準（CVPR は 88%）。ECCV は LNCS で 1 ページ目がタイトルと要旨で埋まるので、2 ページ目が 60%、1 ページ目が 28%。ICML は 1 ページ目の図が 31%、ACL は 52% で、無くてもよい。NeurIPS は 1 ページ目が 5%、2 ページ目の上が 51% で、序論から参照する。ICLR は 1 ページ目が 22%、2 ページ目が 47%。AAAI は 1 ページ目が 52% で、受賞論文は反例・データの地図など gap の証拠に使う。KDD は序論から参照する（67%）が、1 ページ目に置けるのは 12%（ACM の CCS Concepts などで埋まる）で、予備実験・診断の図で gap を自分のデータの数値で示す型が多い。COLT は図がほとんど無く（キャプションの中央値 1 個）、Fig. 1 は無くてよい。代わりに既知の上界・下界との比較の表を序論に置く型がある。AISTATS は 1 ページ目の図が 6% で、序論から参照するのも 27%。置くなら手法の動きの概念図か、定理の前に現象を見せる観察の図で、結果の見せ図は使わない。UAI は 1 ページ目の図が 10%、序論から参照するのが 34% で、結果の地図（既知と新しい結果の関係図）、否定 → 肯定の階段の図、グラフィカルモデル・回路の図が多い。理論の論文は図の無い序論が多い）。
- **理論がある場合**（COLT はほぼ全部、UAI は 88%、AISTATS は 84%、ICML・ICLR・NeurIPS に多い）：定理の役割（主張そのもの / 設計の導出 / なぜ効くかの説明）、仮定とその擁護、特殊例として回収できる既知の手法。COLT では加えて、主定理を序論のどこにどの形（非形式の版・形式の版・比較の表）で置くか、上界と下界の差（tight さ）、技術の概要（なぜ既存の手法では届かないか）、本文に残す証明の概略（`colt/structure.md` の 0 節）。AISTATS では、序論に非形式の定理を置かず言葉と定理番号で述べ、定理の前に「何を示すか」の 1 文、後に解釈・特別な場合で既知の結果に戻ること・仮定の弁護を置き、証明は「何を、どこへ、どんな道筋で」の 1 文で付録に送る。実験は理論の予測の確認として位置づける（`aistats/structure.md` の 5・6 節）。UAI では、何の不確実性か（誰の・どの抽出についての・どの分布か）を記法と定義で決め、新しい対象を既知の対象の一般化として示し、否定（不可能性・反例）から肯定へ進み、定理の後に必ず平易な解釈を置く。規定が本文に証明か概略を求めるので、証明を付録に送っても概略か鍵の 1 文を本文に残す（`uai/structure.md` の 0・5 節）。
- **ACL・EMNLP・NAACL・EACL の場合**（`emnlp/structure.md`・`naacl/structure.md`・`eacl/structure.md` の 0 節も同じ型）：借りる他分野の枠組み、gap を示す監査（数えた事実・比較表）、名前を付ける現象、代替説明とそれを消す統制、言語と人（対象言語、注釈者、LLM の判定の検証）、Limitations の芯（結果がどちら向きに偏りうるか）。`acl/structure.md` の 0 節。
- **KDD の場合**（`kdd/structure.md` の 0 節）：トラック（Research / ADS / Datasets and Benchmarks / AI for Sciences で求められる証拠が違う）、gap を測る数値（予備実験・自社のログ・コスト・計算量）、課題の番号と部品・Figure 1・実験の対応、データと実運用の規模、主張を直接示す測定（効率なら時間とメモリ、ADS ならオンラインの A/B テストと検定）。
- **鍵となる設計**（1–2 個）と、gap との対応、各設計の「素朴な案 → 駄目な理由 → 我々の選択」。
- **貢献**（通常 3 項目）と、各貢献を支える実験（台帳の ID）。
- **骨格の用語**：gap・要因・手法の名前を決め、全節で同じ語を使う。
- **節の構成とページ配分**（`profile.md` の分量の目安を使う）。

原稿の論旨そのもの（研究課題・中心のアイデア・主要な手法）を変えた方がよいと思っても、自分で変えない。notes の「4. 著者への提案」に理由つきで書く。

## 4. 書く

`structure.md` の型と `phrasebook.md` の言い回しで、次の順に書く。この順にするのは、手法と実験が固まってから序論と要旨を書く方が、主張と証拠がずれないから。

1. 手法 → 2. 実験（主結果 → アブレーション → 分析） → 3. 序論（貢献の箇条書きを含む） → 4. 関連研究 → 5. 結論と限界（CVPR・ECCV は結論の中か独立の節で限界を書く。ACL・EMNLP・NAACL・EACL は Limitations の節と、必要なら倫理の節。ICML は Impact Statement。ICLR は Reproducibility Statement と、必要なら Ethics Statement。AAAI は結論の中か Discussion で限界を書き、倫理に関わる話題なら番号なしの Ethical Statement。COLT は結論の節が 3 割の論文にしか無く、未解決の問題（Open problems / Discussion）で閉じる。AISTATS は Conclusion か Discussion の節（90%）に限界を 1–3 文で書き、参考文献の直前に必須の AI Use Statement を置く。UAI は Limitations の節がほぼ無く（8%）、範囲・何が要らないか・何を保証しないかを、該当する定理や指標の直後と結論に 1–2 文で書く。KDD は限界を本文（手法の Discussion か結論）に書き、人・位置・医療のデータならデータの倫理と同意の節を置く） → 6. 要旨 → 7. タイトル（2–3 案） → 8. キャプション

書き方の要点（詳しくは `style.md`）：

- **段落は主題文から**：各段落の最初の文で、その段落の主張を言う。読者が最初の文だけを拾い読みしても論旨が追えるようにする。
- **「なぜ」を書く**：設計の選択ごとに、何のためか・なぜそれで足りるかを 1 文添える。最高評価論文は手法の説明と動機の説明が交互に出る。
- **結果は数値と比較対象で**：最強の比較手法との差を本文に書き、比較手法の失敗を設計前提の言葉で説明し、負けた所・トレードオフも書く（原稿に負けの情報が無ければ `\TODO` で著者に聞く）。
- **要旨と序論の語**：学会の `style.md` 1 節にある「最高評価の要旨で少ない語」を避け、「何を示したか」で書く。ICCV では *utilize / framework / crucial / enhance / extensive experiments* が少なく *we show / we derive / we present* が多い。CVPR では *we propose*（49% vs 56%）/ *enhance / achieves / However, / extensive experiments* とコードのリンクが少なく、*we present / we show* と、カメラ・姿勢・幾何の語彙（*camera / pose / stereo / geometry / depth / multi-view*）が多い。ICML では *we propose / achieves / strategy / However,* とコードの URL が少なく、*we show / surprisingly / we prove* と問いの文が多い。ACL では *framework / we propose / enhance / strategy / state-of-the-art* が少なく、*we derive / fundamental* と言語・話者・現象・理論の語彙が多い。NeurIPS では *we propose / extensive experiments / framework / novel / However,* が少なく、*we show / surprisingly* と *scaling / tradeoff / unclear / why / bounds* の語彙が多い。ICLR では *framework / extensive experiments / paradigm / we propose / enhance / state-of-the-art* が少なく、*we show / we prove / surprisingly* と *emergence / discover / laws / how / connection* の語彙が多い。ECCV では *extensive experiments / we propose / enhance / framework / However,* が少なく（差は小さめ）、*we show* と幾何・計測の語彙（*geometry / ray / kernel / sparse / error / feed-forward*）が多い。EMNLP では *we propose*（28% vs 43%）/ *extensive experiments / mechanism / state-of-the-art / However,* とコードのリンクが少なく、*surprisingly* と、仮説・言語の多様性・公平性の語彙（*hypotheses / theories / variation / dialect / pragmatic / disparities / reliably*）が多い。NAACL では受賞の要旨に *novel* がほぼ無く（35 本中 1 本、それ以外 28%）、*we propose*（18% vs 38%）/ *enhance / strategy / extensive experiments / framework / Specifically,* が少なく、何を集め・測り・確かめたかの語彙（*collect / measure / examine / whether / annotated / cultural*）が多い。EACL では受賞の要旨に *we present / we show* が多く、*we introduce*（3% vs 25%）/ *we propose* / *crucial* / *extensive experiments* が少ない（*novel* は逆に多いので、何が新しいかを名指しする）。AAAI は要旨の比較データが無い（`aaai/corpus.md`）が、受賞の 8 本は要旨に性能の数値を入れず概念と仕組みで書いていた。本文の強調語も Oral より少ない（1,000 語あたり 3.6 vs 5.7。`aaai/style.md` 1 節）。KDD は採択論文に誇張語が最も多い側（*extensive experiments* 70%、*superiority* 32%）だが、受賞論文は *superiority*（0% vs 40%）・*remarkable*（8% vs 43%）・*novel*（62% vs 77%）が少ない。精度の手法は要旨に数値を入れないことが多く、効率化・データセット・ADS は規模・速度・業務の数値を 1–2 個入れる（`kdd/style.md` 1 節）。COLT は *we show*（85%）・*we prove*（100%）・*fundamental*・*surprisingly* が多く、*we propose*（22%）・*enhance*（5%）・*extensive experiments*（0%）が少ない。強さは *tight / optimal up to logarithmic factors / nearly optimal* のような限定つきの語で言う（`colt/style.md` 1 節）。AISTATS は最高評価の要旨で *novel*（17% vs 26%）・*utilize / employ*・*significantly*・*effectiveness* が少なく、*observational / tractable / probabilistic / reliable* が多い。本文の *state-of-the-art* は 29%（ICML 50%）で、要旨に実験の数値を書かず、強さは *consistent / asymptotically exact / under mild assumptions* のような結果の種類で言う（`aistats/style.md` 1 節）。UAI は最高評価の要旨で数値（0% vs 3.5%）・*novel*（13% vs 24%）・*achieves*（10% vs 23%）・*first* が少なく、*causal / graphical / interventional / marginal / Markov / optimal / we derive* が多い。保証は *sound and complete / strictly proper / identifiable / sharp* のような名前で言い、抽象語の *uncertainty* に頼らない（受賞論文の本文で 12%）（`uai/style.md` 1 節）。最後の文は意義・含意で閉じる。
- **型の言い回しは繰り返さない**：同じ定型句（"To this end," "Specifically," など）を何度も使わない。`phrasebook.md` の言い換えから変える。
- **文の長さを節に合わせて混ぜる**：目安は学会の `style.md` 4 節（ICCV：序論 23 語・関連研究と実験 19–20 語、CVPR：序論と手法 23 語・関連研究 21 語・実験 20 語、ECCV：序論 24 語・関連研究 20 語・実験 19 語、ICML：序論と関連研究 25 語・実験 21 語、ACL：序論 25 語・関連研究 23.5 語・実験 21 語、EMNLP：序論 25 語・関連研究 23.6 語・実験 21 語・Limitations 20.6 語、NAACL：序論 28 語・関連研究 25 語・実験 21 語・Limitations 22 語、NeurIPS：序論 24 語・関連研究 22 語・実験 20.6 語、ICLR：序論と関連研究 25 語・実験 21.5 語、EACL：序論と関連研究 25–26 語・実験 22 語・Limitations 20 語、AAAI：序論 24 語・関連研究と手法 23–24 語・実験 21 語、KDD：要旨と序論 23 語・関連研究 19 語・手法 22 語・実験 20.5 語、COLT：序論と関連研究 25 語・手法 23 語、AISTATS：要旨 22 語・序論と関連研究 23 語・手法 20 語・実験 19 語、UAI：要旨 22 語・序論と関連研究と結論 23 語・手法 20 語・実験 19 語）。6–10 語の短い文を転回点と締めに置き、30 語台の文で条件・理由を書く。
- **主張の範囲**：ヘッジ語は ICCV 0.9、ECCV 1.0、CVPR 1.1、ICLR 1.5、ICML 1.7、NeurIPS 1.9、ACL・EMNLP 3.0、NAACL 3.75、EACL 2.8、AAAI 1.2（受賞 2.5・Oral 1.0）、KDD 1.7（受賞 2.4・採択 1.7）、COLT 1.8（受賞 1.4。強調語 2.9）、AISTATS 1.7（受賞 2.8。強調語 3.0）、UAI 1.7（受賞 1.3。強調語は 17 学会で最も少ない 2.6）（1,000 語あたり）。ICML・ACL・EMNLP・NAACL・EACL は主張に条件を付け（"under mild assumptions"、"in English"、"within the scope of our experiments"）、ACL は解釈の文を丁寧にヘッジする。ICCV・CVPR は数値で強く言う所と控えめに言う所を分ける。ICLR は「何を示さないか」を自分で切り、全称（"all existing methods"）を避ける。どの学会も貢献の箇条書きは断定で書く。ACL・EMNLP・NAACL・EACL・ICLR・KDD では検定の無い "significant(ly)" を使わない（EMNLP の受賞論文は 37%、KDD の受賞論文は 38% が検定を書く）。
- **書式は学会のテンプレートに合わせる**（`profile.md` の「形式の規定」）：
  - ICCV：番号の引用 `\cite{}`、`\cref{}`（文頭は `\Cref{}`）で Fig. / Tab. / Sec. / Eq.、`\eg` `\ie` `\etal` マクロ、`\TODO{...}` は Author Kit の preamble にある。
  - CVPR：
    - **書式**：ICCV と同じ CVF の Author Kit（`\usepackage[review]{cvpr}`、2 段組）。本文は図表を含めて 8 ページで、参考文献は数えない（最高評価 60 本すべてで参考文献が 9 ページ目から始まる）。
    - **引用と参照**：番号の引用 `\cite{}`（`ieeenat_fullname`）。`\cref{}`（文頭は `\Cref{}`）で Fig. / Tab. / Sec. / Eq. を出す。`\eg` `\ie` `\etal` マクロがあり、`\TODO{...}` は preamble にある。
    - **teaser**：Author Kit の `fig/teaser.tex` が `strip` 環境で 2 段幅の teaser を置く（必須ではない）。最高評価の 88% が 1 ページ目に Fig. 1 を置く。
    - **リンク**：2026 年は本文・補足資料・rebuttal で中身を足すリンクを禁止しているので、コードは "will be released" と書く。
    - **限界**：推奨され、査読者は正直な議論をプラスに評価する（独立の節は要らない。`cvpr/profile.md`）。
    - **LLM**：開示は不要。実在しない文献の引用は、査読なしで不採択になりうる。
  - ECCV：
    - **書式**：LNCS の 1 段組（`llncs` + `eccv.sty`）で、本文は図表を含めて 14 ページ。参考文献は数えない。2026 年は本文の PDF に付録を置けず、証明・追加の結果・実装の詳細は補足資料に送る（"see the supplementary material"）。要旨は 150 語程度が目安で、キーワードが必須。
    - **引用と参照**：番号の引用 `\cite{}`（`splncs04`、60 本すべて）。参照は Fig. / Tab. / Sec. / Eq. の略形が多数。キャプションは図の下・表の上。
    - **投稿版**：外部へのリンクは匿名でも禁止なので、コードは "will be released" と書く。謝辞は入れない。
    - **限界**：推奨されるが独立の節は要らない（`eccv/profile.md`）。
    - **LLM**：開示は不要。実在しない文献の引用は査読なしで不採択になりうる。
    - `\TODO` はテンプレートに無いので、使うなら定義を足すよう notes に書く。
  - ICML：著者・年の引用（主語なら `\citet{}`、それ以外は `\citep{}`。括弧の引用を名詞にしない）、`\cref{}` で Figure / Table / Section（略さない）、定理は `theorem` / `lemma` / `assumption` などの環境、末尾に番号なしの `\section*{Impact Statement}`（Position 論文は不要）。`\TODO` はテンプレートに無いので、使うなら `\newcommand{\TODO}[1]{\textcolor{red}{[TODO: #1]}}` を足すよう notes に書く。
  - NeurIPS：引用は番号（`\cite{}`、最高評価の 72%）か著者・年（23%）のどちらかに全編で統一し、番号の引用を主語にするときは「著者名か手法名 + [n]」（"Smith et al. [12] show"）。Figure / Table / Section を一貫して使う。本文は 9 ページ。限界は結論の中の `\paragraph{Limitations.}` か独立の節で本文に置く（最高評価論文の半数は本文に無いが真似しない）。Impact Statement の節は不要で、悪用の道があれば限界の段落で 1–2 文。定理は `theorem` / `assumption` 環境、証明は付録で本文から番号で指す。投稿版は謝辞なし（採択版で "Acknowledgments and Disclosure of Funding"）。Paper Checklist は著者が埋めるので、notes に回答の下書きを書く。Position は要旨に "This position paper argues that …" を入れ、Alternative Views の節を置く。`\TODO` はテンプレートに無いので、使うなら定義を足すよう notes に書く。
  - ICLR：
    - **引用**：著者・年（`\citet{}` / `\citep{}`。最高評価 60 本すべて）。主語にする `\citet` は引用の約 2 割で、括弧の引用を名詞にしない。
    - **参照**：Figure / Table / Section を一貫して使う（略さない論文が多数）。見出しはテンプレートが大文字にするので、ソースでは普通に書く。
    - **ページ**：本文は 2025 年が 10 ページ、2026 年は投稿時 9 ページ・採択版 10 ページ。
    - **参考文献の前に置く番号なしの節**：
      - `\section*{Reproducibility Statement}`：任意だが強く推奨される。2026 年の最高評価の 60%、2025 年の 26% が置く。付録とコードの場所を指すだけでよい。
      - `\section*{Ethics Statement}`：人や敏感なデータを扱うときに置く。
    - **LLM 利用の開示**：2026 年からは、LLM が着想や執筆に大きく関わったら開示の節（付録でよい）が要る。このスキルで本文を書いたなら該当しうるので、notes に下書きを書く。
    - **限界**：規定に無く、最高評価でも本文にある論文は約 3 割。主張の範囲は本文で言う（`iclr/profile.md`）。
    - **その他**：定理は `theorem` / `assumption` 環境、証明は付録。`\TODO` はテンプレートに無いので、使うなら定義を足すよう notes に書く。
  - AISTATS：
    - **書式**：AISTATS 2027 の LaTeX のスタイル（2 段組。PaperPack の zip）。**投稿は本文 8 ページ、採択版は 9 ページ**。参考文献・AI Use Statement・再現性のチェックリスト・付録は数えない。超えると desk reject。
    - **引用と参照**：著者・年（`\citet{}` / `\citep{}`）。投稿は番号でもよいが、**採択版は著者・年が必須**なので著者・年で書く。括弧の引用を主語にしない。Section / Figure / Theorem / Assumption / Equation を略さず番号で指す。
    - **投稿版**：二重盲検。著者名・所属・謝辞・身元の分かるリンクを入れない。自分の研究は第三者として引く。
    - **AI Use Statement（必須）**：参考文献の直前に番号なしの節 `\section*{AI Use Statement}` を置く（ページ数に数えない。無いと desk reject）。生成 AI は研究にも執筆にも使ってよいが、開示が必須の使い方（証明の補助、手法の実装、実験の設計、合成データ、翻訳など）と、開示を勧める使い方（下書き・推敲、コード、図、文献の探索など）がある。このスキルが本文を書いたことと、原稿に書かれた LLM の関与を入れた下書きを書き、著者が確かめるよう notes で伝える（`aistats/phrasebook.md` 9 節）。
    - **明快さと AI の査読**：2027 年は明快さが第一の基準で、冗長・反復・一般論の水増しは不採択の候補。全投稿に事実の正しさ（根拠の無い主張、証明の穴、本文・表・要旨の食い違い、帰属の誤り）を点検する AI の査読が付く。同じ説明を繰り返さず、主張に範囲を付ける。
    - **日程**：2027 年（モントリオール、5 月 3–6 日）は、要旨 2026 年 9 月 29 日・論文 10 月 6 日で、**2026-12-02 の時点で締め切りは過ぎている**（通知 2027 年 1 月 20 日、採択版の締め切りは未定）。投稿するなら次の回（2028 年。規定は未公開）か別の会議になることを notes で伝え、2027 年の規定を目安に書いて、次の Call for Papers で確かめるよう書く。
    - `\TODO` はスタイルに無いので、使うなら定義を足すよう notes に書く。
  - UAI：
    - **書式**：UAI の LaTeX テンプレート（`uai2026-template.zip`。2027 年は未公開）。**投稿は本文 8 ページ、採択版は 9 ページ**。参考文献と付録（証明・実験の手順・詳細）は無制限で、**同じ PDF の本文の後に置き、付録は新しいページから始める**。超過や書式違反は desk reject。
    - **本文に証明か概略**：査読者は主に本文（付録なし）で判断するので、本文に十分な詳細（証明か証明の概略を含む）を置く（規定）。証明を付録に送るなら、本文に概略か鍵の 1 文を残す。
    - **引用と参照**：`\citet{}` / `\citep{}`（テンプレートが Smith et al. [2020] / [Smith et al., 2020] の角括弧で出す）。Figure / Theorem / Section / Table / Definition を番号で指す。
    - **投稿版**：二重盲検。自分の研究は第三者として書く。謝辞に名前・研究費の詳細を入れない。身元の分かる外部のリンクは禁止。採択論文は査読とともに OpenReview で公開される。
    - **LLM**：2026 年の規定は、著者になれない、執筆を助ける汎用の道具として使ってよい、内容の責任は著者、の 3 点で、開示の節の決まりは無い。2027 年の規定は 2026-12-02 の時点で未公開なので、notes で確かめるよう伝え、原稿に執筆の補助を超える LLM の関与（証明・実装など）があればその扱いも確かめるよう書く。
    - **日程**：2026 年の締め切りは 2 月 25 日 AoE（通知 6 月 1 日、採択版 7 月 8 日、会議 8 月 17–21 日）。2027 年のサイトと Call for Papers は 2026-12-02 の時点で未公開なので、notes で 2026 年の日程を目安として示し、公式の発表を確かめるよう書く。
    - `\TODO` はテンプレートに無いので、使うなら定義を足すよう notes に書く。
  - COLT：
    - **書式**：COLT の LaTeX テンプレート（PMLR の 1 段組）に `[anon]` を付ける。本文は PMLR の書式で 12 ページまで（参考文献を除く。2027 年は倫理や AI の記述などの特別な節も除く）。参考文献と付録は無制限。結果を裏付ける証明はすべて投稿に含める（付録でよい）が、貢献・新しさ・重要さは主に本文で判断されるので、査読者を納得させるだけの証明の概略を本文に置く。
    - **引用と参照**：著者・年（`\citet{}` / `\citep{}`）。Section / Theorem / Lemma / Definition の番号で指す。
    - **投稿版**：二重盲検（AC は著者を知っていて、反論の期間に査読者に明かせる）。自分の研究は第三者として書く。謝辞を入れない。採択後に proceedings を辞退して 1 ページの要旨にもできる。
    - **日程**：2027 年（東京、6 月 28 日–7 月 2 日）の締め切りは 2027 年 1 月 29 日 AoE、反論 3 月 29 日–4 月 2 日、通知 5 月 3 日。
    - **LLM**：2026 年は執筆・数学・研究に使ってよく、モデルが変わった貢献（面白いアイデアや証明）をしたら書くことを勧める。正しさ（文献と解析を含む）は著者の責任。2027 年の規定は 2026-12-02 の時点で未公開（Coming soon）で、Call for Papers は「AI の記述」の節をページ数から除くと書いているので、notes で 2027 年の規定を確かめるよう伝え、LLM の貢献があれば記述の下書きを書く。
    - `\TODO` はテンプレートに無いので、使うなら定義を足すよう notes に書く。
  - ACL：著者・年の引用（`\citet{}` / `\citep{}`、括弧の中は `\citealp{}`、所有格は `\citeposs{}`。括弧の引用を名詞にしない）、`Figure~\ref{}` / `Table~\ref{}` / `Section~\ref{}`（略さない）、結論の後・参考文献の前に番号なしの `\section*{Limitations}`（**必須。無いと即不採択**。新しい結果を入れない）、人のデータ・悪用の恐れがあれば `\section*{Ethical Considerations}`。関連研究を付録だけに置かない。対象の言語を本文で名指しする。`\TODO` はテンプレートに無いので、使うなら定義を足すよう notes に書く。AI の利用は Responsible NLP checklist で開示し、詳細は採択版の Acknowledgements に書くよう notes で伝える。
  - EMNLP：ACL と同じ（ARR の規定、`acl_latex.tex`、著者・年の引用、必須の `\section*{Limitations}`）。
    - 受賞論文の Limitations は約 220 語（ACL は 175 語）と長めで、93% が持つ。倫理の節は 52%。
    - 2026 年は Paper Integrity Policy があり、実在しない文献の引用や AI だけで書いた論文は査読なしで不採択、著者全員が 2 年間 EMNLP に投稿できなくなりうる。
    - その年のテーマ（2025 は Interdisciplinary Recontextualization of NLP、2026 は New Missions for NLP Research）に合う論文は、Theme の賞の対象になる。
  - NAACL：ACL と同じ（ARR の規定、`acl_latex.tex`、著者・年の引用、必須の `\section*{Limitations}`）。
    - 受賞論文の Limitations は約 170 語で、94% が持つ。倫理の節は 49%（約 140 語と、ACL・EMNLP より長い）。
    - 2027 年の回は ARR の 2026 年 10 月の締め切り（10 月 12 日）で、COLING 2027 と同じ回を使う。この締め切りは 2026-12-01 の時点で過ぎているので、これから書く原稿は NAACL 2027 に間に合わない（ARR で査読済みの論文は 12 月 23 日までコミットできる）。投稿の予定を notes で確かめる。コミットのときに主にする会議を 1 つ選ぶ。著者は全員、査読者の登録が要り、OpenReview のプロフィール（ORCID・所属・利益相反）を整える。
    - その年のテーマ（2024 は Languages of Latin America、2025 は NLP in a Multicultural World、2027 は Language as a Medium for Agentic Communication）に合う論文は、Theme の賞の対象になる。2027 年は「エージェントを複数使うだけではテーマに合わない」と明記されている。
  - EACL：ACL と同じ（ARR の規定、`acl_latex.tex`、著者・年の引用、必須の `\section*{Limitations}`）。
    - 受賞論文の Limitations は約 220 語で、90% が持つ。倫理の節は 34% と ACL 系で最も少ないが、人・資源・医療を扱うなら置く。
    - 受賞論文は測り方（評価の作法・指標・人の判断）と代替説明の統制が中心で、人の評価 62%・検定 34% と多い。対象言語は英語だけでも名指しする。
    - EACL は毎年ではない（2023・2024・2026。2025 年は無し）。2027 年（アテネ）の締め切り（ARR 2026 年 8 月 3 日、コミット 10 月 11 日）は 2026-12-01 の時点で過ぎているので、投稿の予定を notes で確かめる。2027 年のテーマは "The Human in Language"。
    - AI による執筆の補助は許されるが、実在しない文献の引用とすべて AI が生成した論文は desk reject の対象で、EACL 2027・2028 にコミットできなくなりうる。
  - AAAI：
    - **書式**：AAAI-27 Author Kit（`\usepackage[submission]{aaai2027}`、2 段組、US レター）。本文は図表・本文中の付録・Ethical Statement を含めて 7 ページ、参考文献は 2 ページまで。節の番号は既定で無い（`\section{}` のままでよい）。タイトルは Title Case。要旨に引用を入れない。`hyperref`・`geometry`・`float`・`wrapfig`・`titlesec` などは禁止で、採択版のソースは 1 つの .tex（`\input` 不可）なので、`\input` できる下書きは採択の前に 1 つにまとめるよう notes に書く。
    - **引用と参照**：`\cite{}` → (Author Year)、`\citet{}` → Author (Year)、`\shortcite{}` → (Year)。括弧の引用を主語にしない。Figure~\ref / Table~\ref（略さない形が多数）。
    - **投稿版**：匿名。謝辞を入れない。自分の研究は第三者として書く。**本文に補足資料へのリンクを書かない**（匿名の GitHub・Hugging Face も不可）。コード・データは補足資料（Code and Data Supplement）で出すと書き、「採択後に公開」を再現性の証拠にしない。
    - **再現性**：再現性のチェックリスト（Author Kit の `ReproducibilityChecklist.tex`）が必須で、査読者が評価する。本文に実行の回数・ばらつき・乱数の種・計算機・（主張するなら）検定を書き、notes にチェックリストの回答の下書きを書く。
    - **限界と倫理**：Limitations の節は規定に無い。結論か Discussion で限界を書く。倫理に関わる話題なら番号なしの `\section*{Ethical Statement}`（本文 7 ページに含む）。
    - **LLM**：AAAI-27 は慎重に使ってよい（内容の責任は著者）。実在しない文献と剽窃は処分の対象。
    - `\TODO` はテンプレートに無いので、使うなら定義を足すよう notes に書く。
  - KDD：
    - **書式**：ACM の `acmart`（`\documentclass[sigconf,anonymous,review]{acmart}`、2 段組）。投稿は 1 つの PDF で、本文 8 ページ + 参考文献 + 付録（ページ無制限、同じ書式）。最初の 8 ページで完結させる（査読者は付録を読まなくてよい）。採択版は 12 ページまで。節は番号つき（`\section{}`）。
    - **引用と参照**：`\cite{}` → [1]（ACM-Reference-Format）。主語は手法名か `Smith et al.~\cite{}` で、番号だけを主語にしない。Figure / Table / Section（略さない形が多数）、付録は Appendix A。
    - **投稿版**：二重盲検。謝辞・身元の分かる自己引用を入れず、自分の研究は第三者として書く。データの提供・実運用をした組織は名指ししてよい。コードは匿名の GitHub のリポジトリ（anonymous.4open.science など）で示すことが強く勧められ、締め切りの後は反論でも足せない。
    - **再現性と倫理**：本文に実行の回数・ばらつき・計算機・（主張するなら）検定を書く。データの倫理的な使用と同意の節が勧められる（コーパスの 60 本には 1 本も無かったので、人・位置・医療のデータなら置くと差がつく）。
    - **日程とトラック**：2027 年は締め切りが年 2 回で、第 1 回（2026 年 7 月）は終わっている。第 2 回は 2027 年 2 月なので、日程を Call for Papers で確かめるよう notes に書く。トラック（Research / ADS / Datasets and Benchmarks / AI for Sciences）で規定が違うので、投稿するトラックも確かめる。
    - **LLM**：ACM の方針で、文・図・コードなどを生成 AI に作らせたら論文の中で申告する（ふつうは Acknowledgments。綴り・文法の確認だけなら不要）。このスキルで本文を書いたら該当するので、notes に申告の下書きを書く。
    - `\TODO` はテンプレートに無いので、使うなら定義を足すよう notes に書く。
  - IJCAI：**本文を書かない**（0 節）。著者の英語の草稿を推敲するときに、次の規定に合っているかを見て、合っていなければ notes で知らせる（`ijcai/profile.md`）。
    - **ページ**：本文 7 ページ（図表を含む）+ 参考文献 2 ページで、超えると査読なしで不採択。IJCAI の Author's Kit の余白・文字を変えない。
    - **補足資料**：付録・証明・データ・コードは本文の締め切りまでに補足資料で出す。全証明を外部の全文版だけに置かない。
    - **匿名性**：自分の研究は第三者として書く。謝辞・貢献の記述は投稿版に入れない。
    - **再現性**：2027 年は再現性のチェックリストがあり、査読者が「再現できるか」を採点する。
    - **限界と倫理**：限界の節は規定に無いが、結論で限界と未解決の問題を書く論文が多い。敏感なデータ・課題なら Ethical Statement を勧める。
  - PAKDD：**本文を書かない**（0 節）。文法を直すときに、次の規定に合っているかを見て、合っていなければ notes で知らせる（`pakdd/profile.md`）。
    - **ページ**：Research・Applied Data Science・LLM と Agentic AI の特別トラックは、参考文献と付録を含めて 12 ページ（Survey Track は本文 15 + 参考文献 3 の 18 ページ）。Springer の LNCS/LNAI のテンプレート。ほかの書式は不採択になりうる。
    - **要旨**：200 語まで。
    - **匿名性**：二重盲検。自分の研究は第三者として書く。著者の一覧と順序は投稿後に変えられない。
    - **二重投稿**：arXiv の版は可だが、投稿する論文の中でその arXiv の版を引かない。
    - **生成 AI**：文法の誤りの修正だけ。使ったら投稿フォームで申告し、説明する。
    - **日程**：2027 年（ウェリントン、6 月 29 日–7 月 2 日）の締め切りは 2026 年 12 月 4 日 AoE（11 月 20 日から延長）。採否は 2027 年 2 月 26 日。全員が会場で発表する（来ないと論文は載らない）。
  - 共通：貢献は `itemize` か太字ラベルの段落、太字の小見出しは `\paragraph{...}`。
- **匿名性**：著者が分かる書き方（"our previous work [X]"、所属、身元が分かるリンク、謝辞）を入れない。自分たちの先行研究は第三者として引用する。
- **コーパスの論文の文章を写さない**：`phrasebook.md` にあるのは多くの論文で共通の定型句と、構造だけを抜き出したテンプレート。特定の論文の文を流用すると、剽窃の検査（ICCV は IEEE の剽窃規定で扱う）に掛かるおそれがある。
- **隠し文を入れない**：白文字・極小文字などで LLM の査読を操作しようとする文（プロンプトインジェクション）は、ICML・ACL・EMNLP・NAACL・EACL・ECCV・CVPR（2026 年から）では即不採択。AAAI では倫理違反（不採択から複数年の参加禁止まで）。IJCAI でも禁止で、不採択と処分の対象。

既存の英語の草稿を書き直すときは、著者の用語（手法名・記号・専門用語）と事実はそのまま残し、変えた理由を notes の「3. 変更点」に節ごとに短く書く。

## 5. 点検する

1. **数値の照合**：本文中の数値・比較・データセット名を台帳と突き合わせる。台帳に無いものは消すか `\TODO{}` にする。
2. **文献の照合**：引用のキー（`\cite` / `\citep` / `\citet`）がユーザーの .bib か原稿にあるか。無いものは仮のキー（`todo_…`）か `\TODO{cite: …}` になっていて、notes に一覧があるか。
3. **統計との比較**：

   ```bash
   python -P <skill_dir>/scripts/corpus.py check <ws>/<venue>_draft.tex --stats <skill_dir>/references/venues/<venue>/stats.json
   ```

   要旨の長さ・節ごとの平均文長・we の頻度・受動態・ヘッジ語・強調語・節の分量（論文全体のとき）・貢献の箇条書きの有無を、コーパスの分布（p10–p90）と比べ、最高評価の要旨で少ない語と、本文で多すぎる語を挙げる。「範囲外」は直す理由を考える材料で、数字合わせのために文を変えない（内容に必要な長さが優先）。Python が使えなければ `profile.md` の数字で目で確かめる。
4. **`profile.md` の点検表**（ページ配分、匿名性、主張と証拠、避ける語）。
5. **物語の一貫性**：要旨・序論の貢献・実験・結論で、同じ主張を同じ強さで言っているか。

## 6. 渡す

- `<ws>/<venue>_draft.tex`（原稿が .md なら .md）：論文本文。学会のテンプレートの `main.tex`（ICCV・CVPR の Author Kit、ECCV の公式キットの `main.tex`、ICML の `example_paper.tex`、NeurIPS の `neurips_2025.tex`、ICLR の `iclr2026_conference.tex`、AAAI の `AnonymousSubmission2027.tex`、AISTATS 2027 の LaTeX のスタイル（PaperPack）、UAI の LaTeX テンプレート、COLT の LaTeX テンプレート（`[anon]`）、KDD の acmart の `sample-sigconf.tex`、ACL・EMNLP・NAACL・EACL の `acl_latex.tex` の構成）に `\input` できるよう、節ごとの本文だけを書く（プリアンブルは書かない。ICML は Impact Statement、ACL・EMNLP・NAACL・EACL は Limitations と必要なら Ethical Considerations の節も含める。NeurIPS は限界の段落か節を本文に置き、Paper Checklist の回答の下書きを notes に書く。ICLR は Reproducibility Statement と、必要なら Ethics Statement を参考文献の前に置く。AISTATS は参考文献の直前に AI Use Statement の節（必須）を置く。UAI は結論に限界の文を入れ、付録は参考文献の後に新しいページから。KDD は限界の段落と、必要ならデータの倫理の節を本文に置く）。部分だけ頼まれたらその部分だけ。
- `<ws>/<venue>_writing_notes.md`：1. 事実の台帳、2. 物語の設計、3. 変更点（節ごと、何をなぜ）、4. 著者への提案（論旨・追加実験・図）、5. `\TODO` の一覧、6. `check` の結果、7. 使ったプロファイル（代用ならその旨）、8. NeurIPS なら Paper Checklist の回答の下書き（項目ごとに Yes / No / NA と、本文の根拠の場所。No なら理由）。ICLR なら LLM 利用の開示の節の下書き（このスキルが本文を書いたこと、著者が確かめるべきこと。2026 年からは大きく関わった場合に必須）。AAAI なら再現性のチェックリストの回答の下書き（項目ごとに yes / partial / no / NA と、本文か補足資料の根拠の場所）。UAI なら LLM の規定（2026 年は執筆を助ける道具として可、2027 年は未公開）と原稿の LLM の関与の扱い、書式（投稿 8 ページ・採択版 9 ページ、参考文献と付録は同じ PDF、本文に証明か概略）、2027 年の Call for Papers が未公開であること（2026 年の締め切りは 2 月 25 日）。AISTATS なら AI Use Statement の下書きの確認点（開示が必須の使い方を漏らしていないか）、書式（投稿 8 ページ・採択版 9 ページ、採択版は著者・年）、2027 年の締め切りが過ぎていることと次の回の規定の確認、再現性のチェックリスト。COLT なら LLM の貢献の記述の下書き（2026 年の規定）と 2027 年の規定の確認、書式（本文 12 ページ、証明の概略は本文）、締め切り。KDD なら ACM の方針に沿った生成 AI の利用の申告の下書き（採択版の Acknowledgments 用）、書式（acmart の sigconf、本文 8 ページ）、投稿するトラックと次の締め切りの確認。
- **PAKDD の場合**：上の 2 つの代わりに、`<ws>/pakdd_corrected.tex`（文法の誤りだけを直した原稿。それ以外は原稿のまま）と `<ws>/pakdd_writing_notes.md`（1. 文法の修正の一覧、2. 著者への提案：語の選び方・構成・匿名性・要旨の長さ・足りない内容を「何をどの方向に」で。置き換える英文は書かない、3. 規定への対応と投稿フォームでの申告の文案、4. `check` の結果）。本文を書くよう頼まれて断ったときは、ファイルを作らず、チャットで規定とできることを伝える。
- **IJCAI の場合**：上の 2 つの代わりに、`<ws>/ijcai_polished.tex`（推敲した原稿。節・主張・数値・引用は原稿のまま）と `<ws>/ijcai_writing_notes.md`（1. 変更点の一覧、2. 著者への指摘、3. 規定への対応：推敲だけを行ったこと、4. `check` の結果）。メモから書くよう頼まれて断ったときは、ファイルを作らず、チャットで規定とできることを伝える。

チャットでは次を短く伝える：一文要約、選んだ型とその理由、タイトル案、`\TODO` の数と主なもの（特に、根拠が弱い主張）、代用プロファイルを使ったか。日本語で説明し、英文はそのまま貼れる形で渡す。

## 頼まれ方による調整

- **日本語のメモ・箇条書きから**：2–3 を厚めにし、物語の設計を先にチャットで見せて（短く）、そのまま書き進める。ユーザーの確認を待つのは、論旨が読み取れないときだけ。
- **英語の草稿の書き直し**：著者の声を残す。全面的に書き換えず、構成（段落の働き・順序）を直してから文を直す。
- **一部の節だけ**（例：「Introduction だけ」「Abstract と貢献だけ」）：その節の型だけを使い、他の節と矛盾しないように原稿全体は読む。
- **診断だけ**（「どこを直せばいい？」）：書き直さず、`check` の結果と型との差を notes にまとめる。
- **PAKDD**：頼まれ方にかかわらず 0 節の規定に従う。本文や節（序論など）の書き直しはしない。英語の草稿は文法の修正だけ、診断は「何が足りないか・どの方向に直すか」だけを伝え、代わりの文は書かない。
- **IJCAI**：頼まれ方にかかわらず 0 節の規定に従う。メモから・日本語からは書かない。英語の草稿は推敲だけ、診断は「何が足りないか」だけを伝え、代わりの文は書かない。

## 関連スキル

書き上げた後の英文校正は academic-writing-loop、技術的な誤りの検証は deep-review-modoki、査読と改訂のループは review2revise-loop、図の作成は nature-figure-composer、rebuttal は rebuttal-phrasebook。

## プロファイルを作り直す・学会を足す

`references/adding_a_venue.md`（手順）、`references/analyst_brief.md`（精読エージェントへの依頼文）、`scripts/corpus.py`（一覧・取得・集計・照合）。
