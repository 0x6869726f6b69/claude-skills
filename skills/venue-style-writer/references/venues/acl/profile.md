# ACL プロファイル：概要（最初に読む）

ACL（Annual Meeting of the Association for Computational Linguistics）は毎年開催（2025 ウィーン、2026 サンディエゴ）。投稿は ACL Rolling Review（ARR）を通す。このプロファイルは ACL 2025・2026 の **受賞論文**（本会議の long paper）から作った。

- 最高評価の区分（ACL Anthology の公式データの受賞の印）：
  - 2025：Best Paper 4、Outstanding Paper 26、Best Resource Paper 3、Best Theme Paper 3、Best Social Impact Paper 2。計 38 本（long paper 1,602 本中）
  - 2026：Best Paper 3、Outstanding Paper 18、Best Resource Paper 4、Best Theme Paper 2、Best Social Impact Paper 3。計 30 本（long paper 2,222 本中）
- 本文を読んだ論文：受賞 68 本すべて。うち 40 本（Best / Resource / Theme / Social Impact の 24 本すべて + Outstanding 16 本）は精読エージェントが段落単位で読んだ。
- 要旨の比較：受賞 68 本 vs それ以外の long paper 3,755 本。
- 詳細と限界は `corpus.md`、数字は `stats.json`。

## ICCV・ICML との主な違い

| 項目 | ACL | ICML | ICCV |
| --- | --- | --- | --- |
| 必須の節 | **Limitations**（無いと即不採択）。倫理の節は任意 | Impact Statement | なし |
| 引用 | 著者・年（`\citet` / `\citep` / `\citealp` / `\citeposs`） | 著者・年 | 番号 |
| 参照 | Figure / Table / Section（略さない。`Figure~\ref{}`） | Figure / Table / Section | Fig. / Tab. / Sec. |
| ヘッジ語（1,000 語あたり） | **3.0**（最も多い） | 1.7 | 0.9 |
| 言語の明示 | English を本文で使う論文 50%、多言語 32% | 5% | 1% |
| 人手評価 | 34% | 9% | 6% |
| 有意差検定・p 値 | 24% | 10% | 6% |
| 定理 | 7% | 40% | 6% |
| 1 ページ目の Fig. 1 | 52% | 31% | 84% |

## 数字の要約（受賞論文の中央値。括弧は p10–p90）

| 項目 | 値 |
| --- | --- |
| 要旨 | 166 語（118–197）、7 文（4–9）、平均文長 23 語 |
| 本文の散文 | 約 4,480 語（3,670–5,130）。節は 7 個（Limitations・倫理を含む）、小節 9 個 |
| 分量の配分 | 序論 14%、関連研究 9%、手法・資源の構築 30%、実験 27%、分析 14%（独立の節がある場合）、結論 2.5%、Limitations 4%、倫理 2% |
| 序論 | 約 610 語。貢献の箇条書き 43%、貢献をまとめる文 53%。論文構成の段落は 68 本中 0 本 |
| Limitations | 68 本中 63 本で検出（実際は全部にあるはず）。中央値 175 語（65–482） |
| 倫理の節 | 49%。中央値 111 語 |
| 文長 | 序論 25 語、関連研究 23 語、手法 22 語、実験 21 語 |
| 人称・態 | *we* 1,000 語あたり 13.8 回、*our* 4.3 回、受動態の目安 7.5 回 |
| 時制 | 現在形が多数派（*we find* 111 vs *we found* 11、*we use* 209 vs *we used* 33） |
| 関連研究の位置 | 序論の直後 71%、実験の後（終盤）12%、独立の節なし 18% |

## 形式の規定（ARR Call for Papers・査読フォーム、ACL 2026 / 2025 Call for Main Conference Papers、`acl_latex.tex`、2026-11-30 確認）

| 項目 | 規定 |
| --- | --- |
| ページ数 | long paper **8 ページ**、short paper **4 ページ**。参考文献は無制限。採択後は +1 ページ（9 / 5）。超えると即不採択 |
| Limitations | **必須**。"Limitations" という題の節を論文の最後（参考文献の前）に置く。ページ数に数えない。**無いと即不採択**。Limitations の節に追加の結果を入れる、関連研究を付録だけに置く、などは長さの規定の悪用として即不採択の対象 |
| 倫理 | 倫理の節（"Ethical considerations" を推奨）は任意で、ページ数に数えない |
| Responsible NLP checklist | 投稿時に必須。不正確・不完全・誤解を招く内容は即不採択になりうる。採択論文では公開される |
| AI の利用 | 生成 AI は著者になれない。執筆・コーディングへの利用とその範囲は **checklist で開示**し、詳細は Acknowledgements に書く |
| テンプレート | 公式の ACL テンプレート（`\usepackage[review]{acl}`、2 段組）。改変不可。付録も 2 段組 |
| 引用 | natbib。`\citet`（Author (Year)）、`\citep`（(Author, Year)）、`\citealp`（括弧の中で使う Author, Year）、`\citeposs`（所有格）。BibTeX に DOI か URL を入れる |
| 匿名性 | 二重盲検。補足資料・リポジトリのリンクも匿名化。ダウンロードを追跡できるサービス（Dropbox など）のリンク不可。プレプリントの公開に制限は無い |
| 隠し文 | 本文のすべてのテキストは人間の読者に向けて見える形で書く。プロンプトインジェクションは即不採択 |
| 文献 | 実在しない文献の引用（"hallucitations"）は即不採択の対象 |
| テーマ | ACL 2025：Generalization of NLP Models、ACL 2026：Explainability of NLP Models（年ごとに変わる） |

## 査読で見られること（ARR の査読フォームより、書き方に関わる部分）

- **Soundness**：科学的な主張をはっきり述べ、十分に支えているか。研究課題の深さと広さ、実験の技術的な健全さ、評価の方法の妥当性。
- **Excitement**：主観でよいとされる。変革的・革新的・意外なもの、たとえば **一般的な前提・手法・データセット・指標に挑む証拠** を示す論文が高く評価される。
- **Overall Assessment**：受賞候補（Outstanding）は「魅力的・議論を呼ぶ・意外・印象的・分野を変えうる」もの。
- **Reproducibility**：読者が主な結果を再現できるか、ベースラインとして使えるか。
- **Limitations and Societal Impact**：限界と、正と負の社会的影響を十分に論じているか。**限界と負の影響について正直な著者は、罰せられるのではなく評価される**べきだと査読者に指示している。
- 倫理上の懸念は ACL Code of Ethics と checklist に照らして見られる。

→ 書き方への含意：**SOTA の更新より「何が分かったか・何が前提を覆すか」を前に出す**。限界は具体的に、検証できる形で書く。

## 最重要の原則（このプロファイルの要約）

1. **他分野の確立した理論・枠組みで問題を立てる**。精読で最も強い共通点（言語学・言語類型論・心理言語学・認知科学・社会学・法学・行動経済学・教育学から借りる。1 バッチで 6/8、別のバッチでも 6/8）。借りた概念には「似ているが同じではない」と但し書きを付ける。（`style.md` 2.1）
2. **gap は先行研究の監査で示す**：前提・網羅性を数える（"Of the [N] benchmarks we reviewed, [k] presuppose …"）、比較表、能力の階段、2 軸の掛け合わせ、検出力の数値。"gap" という語を提案の直前で名指しする論文が多い。（`style.md` 2.2）
3. **見つけた現象に名前を付け、議論の単位にする**（精読の 1 バッチで 7/8）。名前は検証した範囲に合わせて限定する。（`structure.md` 0）
4. **代替説明を一つずつ消す**：統制条件、架空の概念、既存の指標が原理的に通れないテスト、別アーキテクチャでの再現。結果の数値の直後に「なぜそうなるか」を 1 文付ける。（`style.md` 2.3）
5. **SOTA の更新を主な貢献にしない**。受賞論文の要旨は *framework*（24% vs 46%）、*we propose*（29% vs 49%）、*enhance*、*strategy*、*state-of-the-art* が少なく、*we derive*、*fundamental*、言語・話者・現象の語彙が多い。手法を出すなら「診断 → その失敗を直す設計」の形にする。（`style.md` 1）
6. **言語を名指しする**。英語だけなら英語だけと書く（受賞論文でも約半数が書いていないが、これは弱点）。多言語なら言語コード・語族・資源の量を表にする。（`style.md` 6）
7. **Limitations は「限界 → 影響の向きや大きさの証拠 → 次の一手」で、論文に固有の仮定と設計を名指しする**。結果が過大か過小のどちらに偏りうるかまで書くと最も強い。防御だけで終えない。（`structure.md` 7）
8. **人のデータ・人手評価・LLM による注釈を丁寧に書く**：注釈者の資格・手順・一致度、LLM-as-judge は人手との一致で検証してから使う、モデルの版と推論設定、プロンプトは付録、汚染（contamination）への対処。（`structure.md` 6）
9. **統計は受賞論文より丁寧に**：有意差検定は 24%、seed・CI はさらに少ない。検定なしの "significant(ly)" を使わない（受賞論文にも多いが真似しない）。（`style.md` 3）
10. **倫理の節は、人からデータを集めたとき・悪用されうるときに必ず書く**：同意・撤回・匿名化・報酬（基準の賃金と比べて）・IRB・ライセンス・用途の制限・AI 利用の開示。（`structure.md` 7）

## 点検表（書き上げた後）

- [ ] 事実の台帳にない数値・比較・データセット・文献・注釈の情報（人数・一致度・報酬）が本文に無い（無いものは `\TODO{}`）
- [ ] 実在を確かめていない文献を `\citet` / `\citep` していない（`todo_` の仮キーか `\TODO{cite: …}`）
- [ ] **Limitations の節が結論の後・参考文献の前にあり**、論文に固有の限界を 2 点以上、理由か影響の向きと一緒に書いている。Limitations に新しい結果を入れていない
- [ ] 対象の言語を本文（少なくとも実験の設定か Limitations）で名指ししている
- [ ] 人からデータを集めた・人手評価をした・悪用されうるなら、倫理の節がある
- [ ] LLM の版・推論設定・プロンプトの場所が書かれ、LLM-as-judge を使うなら人手との一致がある
- [ ] "significant(ly)" を使う所には検定がある。比較の差が小さければ seed・ばらつきがある
- [ ] 要旨が 120–200 語・4–9 文。*framework / we propose / enhance / strategy / state-of-the-art* の型に頼っていない
- [ ] 引用が著者・年で、括弧の引用を名詞として使っていない（"following (X, 2024)" は誤用。`\citet` か `\citealp` を使う）
- [ ] 参照は Figure / Table / Section（`Figure~\ref{}`）
- [ ] 序論に論文構成の段落と数式が無い。結果を予告している
- [ ] 関連研究を付録だけに置いていない（即不採択の対象）
- [ ] 匿名性：身元の分かる URL・"our previous work"・謝辞が無い。AI 利用の詳細は採択後の Acknowledgements に書くよう notes で伝える
- [ ] 8 ページ（long）/ 4 ページ（short）に収まる（long なら散文で約 3,700–5,100 語が目安）
- [ ] `scripts/corpus.py check … --stats references/venues/acl/stats.json` の結果を見て、外れ値に理由がある
