# claude-skills

研究・論文執筆向けの Claude スキル集です。

## 収録スキル

| スキル | 内容 | ダウンロード |
| --- | --- | --- |
| [paper-review-loop](skills/paper-review-loop) | 論文 PDF を査読し、指摘に沿った改訂 → 再査読を制限時間内で繰り返す | [zip](dist/paper-review-loop.zip) |
| [deep-review-modoki](skills/deep-review-modoki) | Google の Deep Review（旧 Paper Assistant Tool）を模した深い検証レビュー。セグメント分割 → 並列検証 → 反証検証 → 統合で、誤りを Major / Minor / Suggestions にまとめる（スコアなし） | [zip](dist/deep-review-modoki.zip) |
| [review2revise-loop](skills/review2revise-loop) | Review2Revise-loop。`/review2revise-loop <投稿先>` で、投稿先の aims & scope を調べ、deep-review-modoki の査読 → 自動改訂 → 追加実験（事前登録）と Figure/Table/本文への反映 → 再査読を、Major がなくなるか収束するまで反復する。scientific core（研究課題・中心アイデア・主要手法）の変更は人間に確認する。**deep-review-modoki が必要** | [zip](dist/review2revise-loop.zip) |
| [nature-figure-composer](skills/nature-figure-composer) | 分析結果（グラフ画像・CSV/NPZ・解析スクリプト）を Nature 系ジャーナル水準の多パネル Figure / Table / Caption にまとめる。起動後に「どの結果を1枚にまとめるか」を確認し、おまかせなら What → How → Why → Performance → Impact のストーリーで結果の取捨選択・配置・配色まで設計する。89/183 mm 幅・Arial 5–7 pt・意味を固定した配色のベクター PDF/SVG を作り、自動 QA（文字サイズ・重なり・余白・色覚シミュレーション）まで行う。**Python（matplotlib, PyMuPDF）が必要** | [zip](dist/nature-figure-composer.zip) |
| [academic-writing-loop](skills/academic-writing-loop) | 英語論文 PDF の英文校正。Olson『Guide to Academic and Scientific Publication』に基づくチェックリストで、修正案つきレポートと赤入れ PDF を作る。`/academic-writing-loop 1回校正 <PDF>` で1回校正、`/academic-writing-loop loop <PDF>` で校正 → 原稿（LaTeX）に反映して PDF を再生成 → 再校正を、指摘が無くなるまで繰り返す。**Python（PyMuPDF）、loop は LaTeX が必要** | [zip](dist/academic-writing-loop.zip) |
| [venue-style-writer](skills/venue-style-writer) | 日本語メモや英文草稿、LaTeX 原稿を、投稿先の学会で最高評価を受けた論文（Oral・Highlight・Spotlight・受賞論文）の文体・論理構成・表現に基づいて執筆・改稿する。数値・実験結果・引用の捏造は行わず、不足情報は `\TODO{}` で明示する。対応学会：CVPR、ICCV、ECCV、ICML、ICLR、NeurIPS、AISTATS、UAI、COLT、KDD、PAKDD、ACL、EMNLP、NAACL、EACL、AAAI、IJCAI（IJCAI と PAKDD は生成 AI の規定により、著者が書いた英文の推敲（PAKDD は文法の修正）と点検のみ）。その他の学会もプロファイルの追加により対応可能。**Python が必要** | [zip](dist/venue-style-writer.zip) |
| [rebuttal-phrasebook](skills/rebuttal-phrasebook) | 査読への返信（rebuttal）の Opening Statement・General Response・個別返信の書き出しと結び・期間中の追加メッセージを、OpenReview で公開された実際の査読対応（General Response 約 1.7 万件・個別返信約 12.5 万件）から集計したフレーズ集で提案し、手元の査読と改訂内容に合わせて下書きを作る。各フレーズに使用頻度と、採択・スコア上昇との関係（相関）を添える。投稿先・年度ごとの形式（General Response の有無、文字数制限）に合わせて構成を変える | [zip](dist/rebuttal-phrasebook.zip) |
| [early-check-review](skills/early-check-review) | v1.0。原稿（LaTeX・Markdown・Word・PDF）を「論文執筆ルール（汎用版）」で点検し、ルール番号つきの指摘と修正案のレポートを作る。文の構造（TEEL、主語と述語の距離、文末に要点、we、接続語、利点→しかし問題、Method は目的→解決策→詳細）、英文の整形（セミコロン・コロンを使わない、口語、並列、長文）、主張の強さと証拠の対応（show / demonstrate / suggest / prove / may を本文の実験・定理と照合）、セクションのルール（Abstract の提案1文・主結果1文、研究課題と図表の対応、Contributions に限界を書かない、表の手法名の直後に引用、図表を実験ごとにまとめる）を見る。修正案の数値を原稿と照合して捏造を防ぎ、頼まれれば原稿のコピーに反映する。`/early-check-review <原稿>`。**Python が必要（PDF は PyMuPDF も）** | [zip](dist/early-check-review.zip) |

## インストール

- **claude.ai**: zip をダウンロードし、「設定 → 機能 → スキル」からアップロード
- **Claude Code**: `skills/<スキル名>` フォルダを `~/.claude/skills/` にコピー

## 構成

```
├── skills/            # スキル本体（1フォルダ = 1スキル）
│   └── _template/     # ひな形（_ 始まりはパッケージ対象外）
│       ├── SKILL.md   # 必須: frontmatter の name / description
│       ├── scripts/   # 任意
│       ├── references/# 任意
│       └── assets/    # 任意
├── dist/              # 配布用 zip
└── package.ps1        # skills/ → dist/*.zip
```

## スキルの追加

1. `skills/_template` をコピーして `skills/<スキル名>` にリネーム（小文字・ハイフン区切り）
2. `SKILL.md` の `name` をフォルダ名と同じにし、`description` と本文を書く
3. パッケージ化（引数なしで全スキル）
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\package.ps1 <スキル名>
   ```

## ライセンス

[MIT](LICENSE)
