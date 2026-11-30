# ACL の文体：語の選び方・論証の運び・リズム

数字の出典は `corpus.md`。

- 本文の数字：ACL 2025・2026 の受賞論文 68 本。
- 要旨の比較：long paper の受賞 68 本 vs それ以外 3,755 本。z が負なら受賞論文で少ない。受賞は 68 本と少ないので、|z| が 2 未満は傾向として読む。
- **すべて相関**。

## 目次

1. 語の選び方
2. 論証の運び
3. 主張の強さ（範囲・ヘッジ・統計）
4. リズム（文と段落の長さ）
5. 人称・態・時制
6. 言語・データ・人の書き方
7. 引用と相互参照

---

## 1. 語の選び方

### 1.1 受賞論文の要旨で少ない語・形

| 語・形 | 要旨での使用（受賞 / それ以外） | z | 代わりに |
| --- | --- | --- | --- |
| framework | 24% / 46% | −3.6 | 何を測る・作る・示すかを名詞で（benchmark, dataset, measure, analysis, account） |
| we propose | 29% / 49% | −3.2 | *we introduce*（37% / 36%）、*we show / find / derive*、発見を主語にする |
| enhance | 10% / 24% | −2.6 | 何がどう変わるかを書く（"reduces [error] from … to …"） |
| strategy | 7% / 18% | −2.3 | 何をするかを動詞で |
| module | 0% / 5% | −1.9（傾向） | 部品の働きを書く |
| state-of-the-art / SOTA | 12% / 21% | −1.9（傾向） | 何に対して何ができるか、何ができないか |
| achieves | 25% / 35% | −1.7（傾向） | 数値か、範囲つきの主張 |
| extensive experiments | 10% / 17% | −1.5（傾向） | 評価の対象と規模（"across [N] languages and [M] models"） |

log-odds で受賞論文の要旨に少なかった語：*framework, propose, multiple, datasets, address, challenging, methods, effectively, visual, experiments, multimodal, state-of-the-art, achieves, reward, enhance, complex, extensive, strategy, mechanism, adaptive, dynamically, retrieval-augmented*。→ 「複雑な課題に対処するための適応的な枠組みを提案し、多くのデータセットでの大規模な実験で SOTA を達成する」という定型の言い回し。分野の偏り（視覚・マルチモーダル・RL の手法が受賞では少ない）も含む。

### 1.2 受賞論文の要旨に多い語・形

| 語・形 | 要旨での使用（受賞 / それ以外） | z |
| --- | --- | --- |
| we derive / derived | 12% / 4% | +3.0 |
| fundamental | 15% / 7% | +2.5 |
| significantly | 28% / 18% | +2.1（ただし 3 節を参照） |
| we show (that) | 10% / 6% | +1.6（傾向） |
| first | 19% / 10%（"the first" を含む） | — |
| key insight / insight | 21% / 12% | — |

log-odds で多かった語：*countries, leaving, importantly, theory, acquisition, pretraining, heuristics, speakers, efforts, found, phenomenon, need, languages, law, technologies, frequency, transformers, underscore, variation, morphological, meanings, people*。

→ 受賞した ACL 論文は、**言語・話者・国・人・現象・理論・法則** の語彙で要旨を書く。gap を「〜が手つかずのまま残っている」（*leaving … untested*）、意義を「〜の必要性を示す」（*underscore the need*）で言う。

### 1.3 本文で控えめにする語

受賞論文の 1,000 語あたりの p90 を超えると多い：

| 語 | p90 | 補足 |
| --- | --- | --- |
| *approach* | 2.8 | |
| *framework* | 2.5 | |
| *achieves* | 2.5 | |
| *utilize / employ* | 2.2 | |
| *mechanism* | 1.7 | |
| *strategy* | 1.7 | |
| *significantly* | 1.5 | 3 節 |
| *state-of-the-art* | 1.2 | |
| *enhance* | 1.1 | |
| *paradigm* | 0.9 | |
| *Specifically,* | 0.8 | |
| *novel* | 0.8 | 57% の論文が使う。ICCV は 77% |
| *crucial / pivotal / vital* | 0.7 | |
| *very / quite* | 0.6 | |

- *delve* は 0 本。*remarkable* は 28% の論文が使うが、LLM 一般の成功を述べる冒頭の文に限られ、自分の結果には使わない。
- 強調語の連発（*critical / crucial* を 20 回、*profound*）は受賞論文にも見られた弱点。真似しない。

### 1.4 主張の動詞

- 結果は *find / show / observe / suggest*（分析論文は *demonstrate / reveal* も控えめ）。*we find that* は 34 本、*we observe that* 22 本、*we show that* 15 本、*we hypothesize that* 15 本。
- 先行研究の動詞を書き分ける：*show / find* は結果、*propose / introduce* は手法、*posit / argue* は主張、*observe* は観察。
- 現象に名前を付ける："We refer to this [phenomenon] as [term]."、"which we call [term]"。以後その語だけを使い、引用符か太字で初出を示す。

## 2. 論証の運び

### 2.1 他分野の確立した枠組みで問題を立てる

精読 40 本で最も一貫した型（1 バッチで 6/8、別のバッチで 6/8、5/8）。

- **借りる先**：
  - 言語学：形式意味論、言語類型論、音韻論、field linguistics、社会言語学
  - 心理言語学・認知科学：ToM、記憶の分類、resource-rationality、Marr の水準
  - その他：行動経済学（description-experience gap）、教育心理学、社会学（ANT、Bernstein）、法学・哲学、情報理論
- **使い方は 4 つ**：
  1. 問題を名付け・分類する（descriptive / normative、非宣言的記憶の分類）
  2. 理論が予測し、データが確かめる
  3. 方法そのものを移植する（minimal pairs、ABX、人の実験の設定を LLM で再現する、類型論にもとづく言語の選択）
  4. 結果を理論に戻す（他分野で確かめられる新しい予測にする）。精読では 4 まで進む論文が多い。
- **但し書きを付ける**：「[確立した概念] に似ているが同じではない：[違い]」と 1 文で区別する。類推の用語集（新しい用語ごとに近い言語学の概念を並べる表）を作る論文もあった。擬人化への断り書きもここに入る。
- 借りた理論の用語は、その分野の文献を `\citet` で引いて定義を短く示す（定義文の短い直接引用もある）。

### 2.2 gap は先行研究の監査で示す

「先行研究は〜を前提にしている」「〜は測られていない」を、主張ではなく **数えた事実** にする。

- 前提・網羅性を数える："Of the [N] benchmarks we reviewed, [k] presuppose [premise]."（選定基準つき。数えた表は付録でもよい）
- 比較表（資源論文の Table 1）：列は自分の資源の性質
- 能力の階段：既存のベンチマークを Level 1/2 に置き、Level 3 が空いていることを構造で示す。関連研究の見出しにも同じ分類を使う
- 2 軸の掛け合わせ：2 つの二値軸の 4 セルのうち、どこが測られていないか。セル間の特定の取り違えに名前を付けると、そのまま指標になる
- 検出力：必要なサンプル数と、先行研究の実際の数を並べる
- 学会自身の論文の監査："Of [N] recent [venue] papers that [do X], [M] [rely on proxy Y]."
- 自分の結果の前方参照："We confirm this concern empirically in Figure [n]."（仮説上の懸念を序論の時点で事実にする）
- **"gap" という語を提案の直前で使う**（1 バッチで 8/8。"To close this gap, …"、"We fill the gap by …"）。

### 2.3 代替説明を一つずつ消す

ACL の受賞論文の実験は、「何が効いたか」より「他の説明では説明できないこと」を示すように組まれている（1 バッチで 7/8）。

- 代替説明を名指しする："A difference between [A] and [B] could also stem from [alternative]. To rule this out, we …"
- 統制の種類：
  - 架空の概念（事前学習の知識を断つ）
  - 評点なし・ランダムの条件
  - 同量の自然言語
  - 同じ統計を持つ偽のデータ（n-gram metamer）
  - 能力を分けて測るタスク（言語能力と文化知識）
  - 既存の指標が原理的に変わらない操作
  - 別アーキテクチャでの再現
- 結果を見る前に、何が出たら何を意味するかを書く（"If [hypothesis] holds, …; if [alternative] were the cause, …"）。
- 予測の **向き** を武器にする："An account based on [alternative] predicts [positive relation]; we find the reverse."
- 支持の強さを段階で言い直す（"strong support for the first condition and modest support for the second"）。

### 2.4 診断 → 設計 → 診断に戻るアブレーション（手法の論文）

- 失敗を解析で見つけ、名前を付ける（2 つの現象など）→ "Guided by the observation that …" で部品を置く → アブレーションの名前も部品の名前にする → "confirms our hypothesis regarding [phenomenon]" で診断に戻る。
- 要件 (1)(2) と部品 (1)(2) を同じ番号で対応させ（"corresponding to the requirements above"）、実験の節も同じ順に並べる。
- 似た先行手法が届かなかった理由を、手法の節で違いを 3 点挙げて説明する。

### 2.5 反論に先回りする

- 公平さを宣言する：自分の手法に有利な条件を与えない、FLOP・文脈長・予算を揃える。
- 「それは自明では」への先回り："Although [result] could be anticipated from [prior theory], our contribution is to formalize and measure it …"
- 弱点を先に表で認めてから反論する（計算コストを自分で表にし、使える出力 1 つあたりのコストで答える）。
- 主張を自分で限定する："We do not claim that [stronger interpretation]; our results indicate only that [narrower claim]."
- LLM-as-judge への批判には、人手との一致と、judge を補助の確認に格下げすることで答える。

### 2.6 結果を実務・他分野の含意に翻訳する

- 社会的影響の論文は、結果を「誰がどう害を受けるか」に読み替える（偽陽性は発話を黙らせ、偽陰性は被害を残す）。そのうえで実務への推奨（R1–R5）で閉じる。
- 評価・資源の論文は、使い方の指示を書く（平均しない、評価専用、[setting] では使わない）。
- 分析論文は、2 分野への含意で閉じる（"For psycholinguistics, …; for the engineering of [systems], …"）。

## 3. 主張の強さ（範囲・ヘッジ・統計）

- **ヘッジ語は 3 会議で最も多い**（1,000 語あたり中央値 3.0、ICML 1.7、ICCV 0.9）。強調語は 4.6（ICML 3.7、ICCV 5.8）。ACL の受賞論文は、解釈の文を丁寧にヘッジし、事実の文は言い切る。
- **ヘッジを置く場所**：結果の解釈（"likely due to"、"One possible explanation is"、"We speculate"、"We attribute … primarily to"）、社会的な含意、Limitations。**要旨と貢献の箇条書きにはほとんど置かない**（may / might の連鎖は精読でほぼ 0）。
- **主張の主語を限定する**："current open-weight LLMs"、"within the scope of our experiments"、"task-dependent rather than universal"、"in English"。
- **"significant(ly)"**：
  - 受賞論文の要旨では多い（28% vs 18%）。本文でも 74% の論文が使う。
  - しかし有意差検定を本文に書く論文は 24% だけ。精読では、検定なしで使う論文が 1 バッチで少なくとも 4/8、別のバッチで 7/8 あった。
  - **検定・CI があるときだけ使う**。無ければ *substantially*、*markedly*、または数値で書く。受賞論文の悪い習慣で、手本にしない。
- **統計を書く**：
  - 現状：有意差検定 24%、CI 6%、seed・std 32%（68 本中）。人を対象にする研究とメタ評価の論文が最も厳密で、手法の論文は検定なしでも受賞している。
  - 推奨する最低限：反復回数（seed の数）、ばらつき（±std か CI）、比較に使った検定の名前と p。差が小さい比較では必ず書く。
  - 人のデータなら、混合効果モデル・bootstrap・χ² の df と N など、検定の中身まで書く。
  - 評価の規模（件数・モデル数）は統計の代わりにならない。両方書く。
- **"the first"**：受賞論文の要旨に多い（19% vs 10%）。範囲を付ける（"the first [type] to [property] under [condition]"）。
- **「人間らしい」**：人の基準値と並べたときだけ言う。
- 誇張語（*groundbreaking, unprecedented, revolutionary, paradigm shift*）は 0/40。キャプションでの断定（"proving"）も真似しない。

## 4. リズム（文と段落の長さ）

節ごとの平均文長（語、論文ごとの平均の中央値と p10–p90）：

| 節 | 平均文長 | 文長のばらつき（SD） | 12 語未満の文 | 35 語超の文 |
| --- | --- | --- | --- | --- |
| 要旨 | 22.5（17.7–28.2） | 7.1 | 8% | 9% |
| 序論 | 24.9（21.8–30.4） | 10.9 | 10% | 14% |
| 関連研究 | 23.5（20.1–32.3） | 9.7 | 12% | 14% |
| 手法・資源 | 22.5（19.8–27.4） | 12.1 | 18% | 11% |
| 実験 | 20.8（18.3–25.1） | 10.3 | 18% | 9% |
| 分析・アブレーション | 20.8（18.5–29.4） | 9.1 | 15% | 11% |
| 結論 | 21.4（17.9–24.8） | 6.2 | 7% | 6% |
| Limitations | 21.6（17.0–29.6） | 8.7 | 14% | 10% |
| 倫理 | 18.7（15.5–24.0） | 6.1 | 16% | 4% |

- 序論の文が最も長く（著者・年の引用と背景）、実験と倫理の文が短い。
- 段落は太字の run-in で区切る。結果の run-in は主張の文にする。
- コロンで「名前: 説明」「診断: 中身」「結果: 数値」を作る文が全論文にある（2026 年の要旨はコロンで言い切る文が増えている）。ダッシュの挿入は控えめに。
- 但し書き・範囲の限定・null result の詳細は脚注に置いて、本文の流れを保つ型がある（精読で約 3/8）。

## 5. 人称・態・時制

- *we* は 1,000 語あたり中央値 13.8 回、*our* は 4.3 回、受動態の目安 7.5 回。
- 時制は **現在形が多数派**：*we find* 111 vs *we found* 11、*we use* 209 vs *we used* 33。データを集めた手続き（"Annotators were recruited …"、"Participants were paid …"）は過去形・受動態で書く論文が多い。
- 先行研究の発見を語るときは過去形も使い（"X et al. (2023) found that …"）、主張の中身は現在形で書く。

## 6. 言語・データ・人の書き方

ACL に固有の項目。受賞論文でも書き方にばらつきが大きいので、**受賞論文の多数派ではなく、精読で最も丁寧だった論文の形** を基準にする。

| 項目 | 受賞論文（68 本中） | 書き方 |
| --- | --- | --- |
| 言語の明示 | English を本文で使う 50%、多言語 32% | 英語だけなら英語だけと、実験の設定か Limitations で書く。多言語なら言語コード・語族・話者数・資源のレベル・選んだ基準を表に。英語の変種・方言を扱うなら変種名を |
| 注釈者・作業者 | 29% | 人数、募集の方法（プラットフォーム）、資格（母語話者、C1、専門家の経験年数）、ガイドライン、パイロットで何を直したか |
| 注釈の一致度（IAA） | 12% | Krippendorff's α、κ、ICC、split-half reliability。二重注釈 + 裁定 + 一部の再注釈 |
| 報酬 | 19% | 時給の額か、現地の最低賃金・プラットフォームの平均と比べて。"fair" だけで済ませない |
| ライセンス | 12% | 元データの利用条件と、公開する資源のライセンス（CC BY-NC 4.0 など） |
| 人手評価 | 34% | 二重盲検、無作為の割り付け、評価者の群、尺度、件数 |
| プロンプトの詳細 | 68% | 全文を付録に置き、本文から参照する |
| モデルの名指し | 78% | 版・スナップショットの日付・規模。closed と open-weight の両方を評価するなら、役割（最新、旧世代、open の代表）を書く |
| 汚染・漏洩 | 21% | 架空の概念、新規に集めたデータ、private test、単位ごとの分割、版の時点固定、seen / unseen の言語の区別 |
| LLM による注釈・判定 | — | 人手との一致を測ってから使う。**人間同士ではなく人間と LLM の一致** を測る論文が増えている。評価対象のモデルを judge にしない |
| 研究課題（RQ） | 10% | 分析・資源の論文で、実験の節と 1 対 1 に |
| 定理 | 7% | 理論の論文だけ。定理と実験の見出しを 1 対 1 に |

- データの文書化：生成・選別の段階と残った件数（1,000 件超 → 300 件）、規模の連鎖、法の状態や版の基準日を書く。
- 費用：API の費用・GPU 時間を金額で書く論文は少ないが、資源論文では強い（再現する人の負担が分かる）。

## 7. 引用と相互参照

### 7.1 著者・年の引用（natbib、ACL のスタイル）

- **括弧の引用が中心**：68 本すべてが使う。`\citep{…}` → (Smith et al., 2024; Lee and Kim, 2025)。複数をセミコロンで 1 つの括弧に束ね、背景の主張の後ろにまとめて置く。
- **叙述の引用**（`\citet{…}` → Smith et al. (2024)）は 65% の論文が使う（ICML 56%）。使う場面は限られる：
  - 直接受け継ぐ相手（"Following \citet{x}, we …"）
  - 名指しで批判・比較する先行研究
  - 年代順に語る系譜
  - 理論の出典
  
  言語学寄りの論文（類型論・心理言語学）に多く、主張を特定の著者に帰す。
- 資源・ベンチマークの論文は「資源名 (著者, 年) + 動詞」の型が多い："[Benchmark] \citep{x} introduces …"。略語と引用は 1 つの括弧にまとめる："(ToM; \citealp{x})"。
- 所有格は `\citeposs{x}` → Smith's (1971) [theory]。括弧の中の例示は `(e.g., \citealp{a, b})`。
- **誤用を避ける**：括弧の引用を名詞として使う（"following (X et al., 2024)"、"(X, 2024) show"）。精読の 1 バッチで 3/8 にあった崩れで、`\citet` か `\citealp` で防げる。
- 匿名の主語にして括弧で引く型（"One study focused on … \citep{x}"）もある。
- BibTeX には DOI か URL を入れる（ACL の規定）。

### 7.2 相互参照

- **略さない形がほぼ全部**：*Figure N* 63 本 vs *Fig. N* 11 本、*Table N* 64 vs *Tab. N* 2、*Section N* 39 vs *Sec. N* 3、*Equation* 9 vs *Eq.* 7。`Figure~\ref{fig:…}`、`Table~\ref{tab:…}`、`Section~\ref{sec:…}`。
- 付録の参照は "Appendix [X]"（"Full results are in Appendix C."、"(prompt in Appendix B)"）。付録は 2 段組（ACL の規定）。
- Limitations と倫理の節は番号なし（`\section*{…}`）が多い。番号を付けても規定上は問題ない。
