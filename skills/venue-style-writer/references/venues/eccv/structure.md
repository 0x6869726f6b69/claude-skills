# ECCV の構成の型：物語の設計と節ごとの型

数字の根拠は 3 種類ある（詳細は `corpus.md`）。英語の型の文は `phrasebook.md` にある。

- ECCV 2026 の最高評価論文 60 本の本文の集計。「60 本中」か「%」で示す。
- 精読した 40 本の段落単位の分析。「x/40」で示し、バッチ（8 本）ごとの数なら「x/8」と書く。
- 採択 2,834 本の要旨・タイトルの比較（最高評価 163 本とそれ以外 2,671 本）。

## 目次

0. 物語の設計（書く前に埋める）
1. タイトル
2. 要旨
3. 序論
4. 関連研究
5. 手法
6. 実験
7. 結論・限界
8. 図とキャプション
9. 論文の種類による変形
10. 紙面の配分（14 ページと補足資料）

---

## 0. 物語の設計（書く前に埋める）

ECCV の最高評価論文は、精読した 40 本のほとんどが **「既存の系統がどれも [X] をしない」→「鍵となる観察・再定式化」→「部品」→「公平な比較と、なぜ効くかの確認」** の一本道で組まれていた。文を書く前に、次の表を埋める。

| # | 項目 | 書き方 | 最高評価論文での頻度 |
| --- | --- | --- | --- |
| 1 | 一文要約 | "We show that [reformulation / observation] lets [method] [capability], which [prior lines] cannot." | — |
| 2 | 系統ごとの欠落 | 既存の手法を 2–3 の系統に分け、それぞれが何をしないかを言い、「どれも [X] をしない」と 1 文で締める | 精読でバッチごとに 4–8/8 |
| 3 | gap の証拠 | 先行研究の前提・要件の指摘を土台にして、観察の図か数値（序論の Fig. 1 か動機づけの節）、理論、失敗例を重ねる | 前提の指摘 7–8/8、観察 5/8（あるバッチで） |
| 4 | 鍵となる観察・再定式化 | "Our key observation is that [object] already carries [information]" / "We reformulate [problem] as [problem]" | 要旨で明示 5/8（バッチごと） |
| 5 | 課題と部品の対応 | 難しさ (i)(ii)(iii) → 設計の要件 → 部品を 1 対 1 で対応させる | 精読で多数 |
| 6 | 貢献の種類 | 手法 / データセット・ベンチマーク / 分析 / システム・装置。2026 年は種類ごとに査読の基準が変わるので、序論で言う | — |
| 7 | 公平性と「なぜ効くか」 | 何をそろえて比べるか（データ、メモリ、計算量）、改善の理由を確かめる対照は何か | 公平性の宣言 6/8（あるバッチで） |
| 8 | 負けと限界 | 負ける設定とその理由、限界 2–3 点と解決の方向 | 負けを理由つきで書く約 3/4、限界 約 4 割 |

**骨格を最後まで通す**：序論の課題 (i)–(iii) を、次の場所まで同じ番号と語で通す。
- 手法の小節
- アブレーションの行
- 結論の言い直し

Fig. 1 の panel (a)(b)(c) を、序論の論の順に参照すると、図だけを追っても序論の要旨が分かる。

## 1. タイトル

| 型 | 最高評価論文 | 例の構造 |
| --- | --- | --- |
| 名前: 説明 | 62%（それ以外 65%、差なし）。コロンを含むのは 70% | [Name]: [Doing X] for/from [Y] |
| 名前が主張の句 | 精読で数本 | "Register Any Point"、"Face Anything" のように、名前自体が能力を言う |
| 理解・見直しの書き出し | 5.5%（それ以外 2.2%、z = +2.7） | "On the Reliability of [X]"、"Revisiting [X]"、"Why [X] [Y]" |
| 名詞句・主張の文 | 少ない | "[Property] of [Object] for [Task]" |
| 問い | 0% | — |

- *for* を含むタイトルは最高評価でやや少ない（47% vs 53%、傾向）。長さの中央値は 9 語。
- 精読では、Oral の多くがタイトルに手法名を出さず、見直し・主張の型をとっていた（あるバッチで Oral 3/4）。
- 2–3 案を出す：(a)「名前: 説明」、(b) 見直し・理解型、(c) 名前が主張になる型。

## 2. 要旨

**数字**：語数の中央値は 172（p10–p90 は 138–217）、7 文（6–10）。キットの目安は 150 語程度だが、最高評価の 7 割が超えていた。投稿版は 150–200 語を目安にする。

| 文 | 働き | 注意 |
| --- | --- | --- |
| S1 | 文脈（＋限界） | 文脈から入るのが多数。1 文に文脈と課題を収める型（"[Family] performs well on [A] yet falls short on [B]"）もある。分野一般の書き出し（"Recently, deep learning …"）は精読で 0。**We から入る要旨**は 13.5%（それ以外 7.7%） |
| S2 | 既存の対処と限界 | "Recent work addresses this by [technique]. However, …"。最高評価の要旨は文頭の *However,* がやや少ない（28% vs 33%） |
| S3 | 鍵となる観察・再定式化 | 洞察か言い換えを 1 文で明示する（バッチごとに 5/8）。*key insight* は最高評価で多い（17% vs 10%） |
| S4 | 提案と仕組み | "We introduce [Name], a [type] that [core idea] instead of [convention]. Specifically, …"。**最高評価は *we propose* が少ない（41% vs 49%、z = −2.1）** |
| S5 | 結果 | 数値を入れる要旨は 33%（それ以外 28%。Oral は 46%）。入れるなら最強のベースラインとの差か、速度の倍率。*extensive experiments* は少ない（19% vs 27%、z = −2.1） |
| S6 | 意義・公開 | "These results show / highlight that …" か、公開の予告で締める。投稿版は URL を書かない（2026 年はリンク禁止） |

- 最高評価の要旨に少ない語：*extensive experiments*、*we propose*、*enhance*（9% vs 15%）、*framework*（44% vs 50%）。log-odds で見ると *improving, adaptation, guidance, fusion, fine-tuning, challenge, experimental, mitigate, employs, demonstrate, iterative, preserve*。
- 最高評価の要旨に多い語：*we show*（6.7% vs 4.0%、傾向）。log-odds で見ると *feed-forward, ray, patch, predicts, handles, track, sensors, bounded, field, resolution, geometry, sparse, error, decompose, view, kernel, generality*。
  - → **何を予測・分解・回復するかを、幾何と計測の語彙で具体的に言う**。改善・適応・融合の一般語で言わない。

## 3. 序論

**数字**：語数の中央値は 625（p25–p75 は 536–697）で、本文の 14% を占める。平均文長は 23.7 語。抽出では段落が結合しやすいので、段落数は参考程度にする。

**段落の型**（精読 40 本の多数派）：

| 段落 | 働き | 型（詳細は `phrasebook.md` 2） |
| --- | --- | --- |
| P1 | タスクと重要性 | 「[Task] は [分野] の中心的な問題で、[応用] に使われる」、装置・モデルの一般的な事実、短い命題（"[Concept] is essential to [goal]."）。1 文目からタスクに入る |
| P2 | 既存の系統と欠落 | 系統ごとに長所と欠落を言い、「どれも [X] をしない」と 1 文で締める。転換は *However* / *Despite [progress], [goal] remains …* |
| P3 | 観察・問い | 修辞疑問（"does [component] actually help, or is it largely ignored?"）の直後に、"Surprisingly, we observe …" と Fig. 1 の観察で答える。予想される反論を数値で先に片付ける（"A common concern is … In practice, this is not the case: …"） |
| P4 | 鍵となる観察と提案 | 洞察を手法名より前か同時に述べる（精読でバッチごとに 6/8）。"Our key observation is that …"、"Rather than [X], we [Y]"。**貢献の種類を明言する**（"Our contribution is not [type A]. Instead, …"） |
| P5 | 結果の予告 | 見出しの数値（"+3.5 dB"、"[k]× faster"）を置く論文もある（序論で数値を書くのは約 3 割） |
| 貢献 | 箇条書き | 精読で 30/40。項目は 3（2–4。4 項目を超えるものは 0）。導入は "In summary, our contributions are threefold:"。**最後の項目は検証**（結果・SOTA・実機）にする |

**貢献の動詞**：*propose*、*introduce* が中心で、*develop / design / identify / demonstrate* が続く。項目には、何ができるようになったかを書く（"…, enabling [benefit]"）。

**序論で控えること**：
- 論文構成の段落（"The rest of the paper is organized as follows"）
- 分野一般の書き出し
- 4 項目以上の貢献
- 300 語を超える段落（Oral にもあったが真似しない）
- "the first" の繰り返し（新規性は再定式化で言う）

**Fig. 1**：
- 2 ページ目が 60%、1 ページ目が 28%。序論から参照する論文は 77%。
- 役割：
  - 既存手法の失敗と提案の対比
  - 反論への証拠（速度・コスト）
  - ベンチマークの飽和
  - panel ごとに論の段階を示す
- 1 ページ目の Fig. 1 は、本文から参照せずにキャプションだけで自立させる論文もあった。

## 4. 関連研究

**数字**：独立した節がある論文（57 本）で、語数の中央値は 459（p25–p75 は 354–557）。本文の 10% を占める。平均文長は 19.7 語で短い。

- **位置**：序論の直後が 92%（精読で 39/40）。題は "Related Work" が最多。
- **太字の run-in で 2–4 個に切る**（精読でほぼ全部）。系統ごとに 1 段落にする。
- **各段落を本研究との差分で締める**（精読で多数。最後のブロックでまとめて締める論文もある）。型は "These methods [achieve A] but do not [B], which our setting requires." / "While these methods …, they share [limitation]. In contrast, our approach …"。
- **最も近い研究は名指しで差を言う**："The work closest to ours is [Method] [n], which [does X] under [restriction]; we lift this restriction by [Y]."
- **共通の前提を名指しする**："Despite their diversity, these methods share a common assumption: … In contrast, we …"
- ✓/✗ の性質比較の表を置く論文もある。ただし、自分で選んだ性質を自分だけが満たす表は恣意的に見えやすい。
- 引用の束はカテゴリ名の直後に置く（"[Category] methods [3, 7, 12]"）。10 本を超える束や、関連研究を 1 段落に詰めることは避ける。

## 5. 手法

**数字**：語数の中央値は 1,687（p25–p75 は 1,397–2,049）で、本文の 39% を占め、4 会議で最大の比重。平均文長は 24.3 語。

- **全体図**（Fig. 2 など）はほぼ全部の論文にある。節の冒頭で道筋を予告する："Given [input], our goal is to [output]. [Fig. k] gives an overview: we first [step] (Sec. [a]), then [step] (Sec. [b]), and finally [step] (Sec. [c])."
- **準備の節**：物理・幾何・撮像のモデルを Background / Preliminaries に分ける論文がある（3D・計算撮像に多い）。仮定（正射影、滑らかな軌道など）を明示して範囲を切る。
- **太字の run-in** で部品と設計の理由を区切る（精読でほぼ全部）。小見出しを "Why [X]?" の問いにする論文もある。
- **設計の理由は 3 拍で書く**（精読でバッチごとに 5/8）：素朴な案 → その失敗（図・観察）→ 我々の選択。"A straightforward option is to [X]. When [condition] holds, however, this [fails] (Fig. [n]). We therefore [design]."
- **前の段に残った欠点で次の小節を始める**："[Previous stage] still leaves [defect]; we address it with [component]." パイプラインの各部品が、自分で自分を正当化する形になる。
- **課題 (i)(ii)(iii) と部品を 1 対 1 で対応させる**：難しさを "These considerations suggest that an effective [X] should …" で要件に変え、部品を要件の順に置く。
- **出発点を明示する**："Following [Method] [n], we …"、"We start from …"。
- **誤読を先回りする**："Note that [quantity] is not a measure of [misreading]; rather, it captures [intended meaning]."
- 定理は 5% の論文にだけある（計算撮像・幾何の Oral）。置くなら命題に名前を付け、序論で前方参照し、手法で証明し、結論で言い直す。証明は補足資料に送る。

## 6. 実験

**数字**：語数の中央値は 1,321（p25–p75 は 987–1,607）で、本文の 28% を占める。平均文長は 18.9 語で、4 会議で最も短い（12 語未満の文が 23%）。

- **順序**：実装の詳細（データ、学習、GPU）→ 主表（ベンチマークごと）→ 定性比較 → アブレーション → 分析・効率。精読では、実装の詳細とアブレーションを本文に置く論文がほぼ全部だった。
- **公平性を宣言する**（あるバッチで 6/8）：
  - ベースラインを同じデータで学習し直す（"we retrain [Baseline] on our training set and denote it [Baseline*]"）
  - メモリ・パラメータ数・計算量をそろえる
  - 「同じデータ・同じ手順だから、差は設計による」と言う
- **指標を選んだ理由を書く**："[Metric] is fragile for [case] because [reason], so we match by [criterion]."
- **結果の語り**：
  - 本文に数値を書く（約 3/4）。型は "raises [metric] from [a] to [b] relative to the strongest baseline"。
  - 主表は、最良を太字・2 位を下線にし、指標の向き（↑↓）を付ける。
  - 定性比較は「ベースラインがどこで失敗し、提案がどこで保つか」を、部位・条件で言い分ける。色枠で失敗の型を図に埋め込む論文もある。
- **なぜ効くかを確かめる**：
  - 介入実験（推論時に部品を外す）
  - 予測を先に書く（"Without [bias], the two groups should perform equally. Instead, …"）
  - 反証できる予測（「[A] と [B] が干渉するなら、組み合わせはどちらか単独より悪くなるはず」）
  - 序論の主張を、同じ条件のアブレーションで閉じる
- **負けと例外を理由つきで書く**（精読で約 3/4）：
  - "[Method] improves in every setting except [case], which we trace to [factor]."
  - 「相手は対象データで全教師ありなので予想どおり。それでも差は小さい」
  - trade-off がどちらに傾くかを書く
- **効率の数値**（速度・メモリ・学習コスト）は 38% の論文が書く。計測の手順（版、ウォームアップ、中央値）を書くと検証できる。
- **ユーザースタディ**は 15%。書くなら、参加者数・組の数・勝ち／負け／引き分けの件数を書く。
- **ばらつき**：±・std は 18%、seed は 10%。最高評価論文でも少ないが、差が小さいときは "mean ± std over [N] runs" を書く。

## 7. 結論・限界

**結論**
- 語数の中央値は 123（p25–p75 は 99–153）で、5 文以下が多い。見出しは Conclusion が最多（53 本）。
- 冒頭は "We presented [Name], a [type] that [core idea]." で、手法と結果を言い直す。新しい結果は出さない。
- 最後の 1 文で意義か展望を言う（"a step toward [broader goal]"）。Oral に多い。

**限界**
- 必須ではない。本文に限界がある論文は約 4 割（精読で 18/40）。
  - 見出しに "Limitation" が入る：15%
  - 結論の中で触れる：25%
  - 独立した節は精読で 2/40 だけ
- **書く**：査読者は正直な議論をプラスに評価するよう指示されている。結論の中に "**Limitations.**" の run-in で 2–3 文。型は「限界 → 原因 → 解決の方向」。
  - 入力・仮定："[Method] relies on [input / assumption]; errors in [input] can [bias the output]."
  - 失敗の条件："Under [extreme condition], [Method] can still fail because [cause]; [remedy] could reduce this."
  - 範囲："We do not address [setting]; extending [Method] to it is a natural next step."
- 限界を補足資料だけに送る論文もあったが、真似しない（本文に 1–2 文は残す）。
- **否定的な社会的影響**：精読で 2/40。顔・人物の再構成、監視、攻撃、生成の研究なら、限界の段落で 1–2 文触れる（悪用の道 → 緩和策・防御の推奨）。

## 8. 図とキャプション

- キャプションの数は中央値 10.5（8–14）、語数の中央値は 32。図は表より多い（精読の中央値で図 7・表 4）。
- **キャプションで主張を言う**（あるバッチで 6/8）。第 1 文を結論の文にする（"[Method] maintains [quantity] across [conditions]."）。続けて、何をどう読むかを 1 文で書く。
- 読み方の注記を付ける（"brighter is lower"、"Best viewed zoomed in"）。
- teaser の panel 記号を、序論で論の順に参照する。
- キャプションを長くしすぎない（本文と内容が重なる）。

## 9. 論文の種類による変形

| 種類 | 骨格 | 精読で見た例（`corpus.md`） |
| --- | --- | --- |
| **再定式化型の手法** | 系統ごとの欠落 → 鍵となる観察 → 問題の言い換え（"we predict [Y] instead of [X]"）→ 少ない部品 → 公平な比較 → なぜ効くかの対照。新規性を「初の」ではなく言い換えで語る（Oral に多い） | Register Any Point、Volume Transformer、LSRM、Make Geometry Matter for Spatial Reasoning、Keep It Simple: Multi-Key Episodic Memory Retrieval |
| **部品を積む型の手法** | 課題 (i)(ii)(iii) → 部品 1 対 1 → 各部品を「素朴な案の失敗 → 選択」で正当化 → 段階的なアブレーション（行を貢献の順に）。"the first" や "novel" の多用は避ける | OmniForcing、CameraAnything、Dress-ED、RPM-Distill、ReSplat |
| **3D・幾何・計算撮像** | 物理・幾何のモデルを Background に分ける → 仮定を明示 → 理論（命題に名前）→ シミュレーションで予言を確認 → 試作機・実機。実機での低下を認め、ノイズ実験で原因を確かめる | Broadband Wide Field of View Imaging with Computational Mirrors、Provable and Robust Wavefront Sensing、PRISM-VO、Poppy、Rolling Shutter Camera Self-Calibration、Heat Kernel Textures |
| **分析・診断** | 予測を先に書く（バイアスが無ければ [X] になるはず）→ "Instead, …" → 交絡を 1 つずつ潰す分析の連鎖 → 現象に名前を付ける → 名前から処方を導く → 発見の文を見出しに | What CLIP Knows but Cannot Say、Why Far Looks Up、On the Reliability of Cue Conflict and Beyond |
| **データセット・ベンチマーク** | 既存ベンチマークの飽和・前提を示す（反証できる予測で）→ 作り方（出典、段階、件数）→ 公平な評価 → 近道（ショートカット）を自分で疑って測り直す → まだ解けないことを数値で。採択版までにデータの公開が必須 | FEEL、OmniScript |
| **攻撃・プライバシー** | Threat Model の節 → 動機づけ専用の観察の節（対照的な 2 つの数値）→ 手法 → 有効性・適用範囲・耐性を主張の節題で → 防御の推奨で締める。反証の対象（「[手法] はプライバシーを守る」）は相手の言葉で示す | Seeing Through the Weights、Proteus、Generating Multi-view Adversarial Examples |

## 10. 紙面の配分（14 ページと補足資料）

本文は図表を含めて 14 ページ（LNCS の 1 段組）。参考文献は数えない。2026 年は付録を本文に置けない。
- 下の語数は **散文だけ** の中央値で、合計は約 4,480 語（p10–p90 は 3,970–5,120）。
- 図が 8–14 枚入るので、散文は ICLR・NeurIPS（約 4,600–4,800 語）よりやや少ない。

| 節 | 語数の中央値（p25–p75） | 本文に占める割合 |
| --- | --- | --- |
| 要旨 | 186（170–215） | 4% |
| 序論 | 625（536–697） | 14% |
| 関連研究 | 459（354–557） | 10% |
| 手法 | 1,687（1,397–2,049） | 39% |
| 実験 | 1,321（987–1,607） | 28% |
| 分析・アブレーション（独立の節がある場合） | 596（276–873） | 13% |
| 結論 | 123（99–153） | 3% |

- 最も多い並びは「序論 → 関連研究 → 手法 → 実験 → 結論」（60 本中 37 本）。次が「… → 実験 → 限界 → 結論」（5 本）。
- **補足資料への送り方**：
  - 補足資料を本文から指す論文は 52%。
  - 言い回し："[Details on X] are given in Sec. [n] of the supplementary material."、"(Supp. Sec. [x])"、"Tab. [n] in the supplementary material"。節や表まで指すと親切。
  - 2026 年の規定では付録を本文に置けないので、"Appendix" ではなく "supplementary material" と呼ぶ。精読では "appendix" と書く論文もあったが、補足資料の側の付録を指していた。
- **本文に残すもの**：実装の詳細（GPU、学習時間）、主表、主なアブレーション、定性比較の図、効率の数値。
- **補足資料に送るもの**：証明、全結果の表、閾値の別の版、データの出典と作り方の詳細、追加の比較、動画。
