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
| [venue-style-writer](skills/venue-style-writer) | 論文の原案（日本語メモ・下書き・英語草稿・LaTeX）を、投稿先の学会で最高評価を受けた論文の書き方で英語の本文に書き上げる。`/venue-style-writer <学会> <原稿>` で起動。学会プロファイル（語の選び方・論証の運び・文のリズム・定型句・節ごとの型・形式の規定）に沿って書き、数値・実験・文献は事実の台帳で管理して捏造せず `\TODO{}` で残す。対応学会：**ICCV**（ICCV 2025 の Oral・Highlight 127 本の本文、うち 40 本を精読、全採択 2,701 本の要旨）、**ICML**（ICML 2025・2026 の Oral・Spotlight 80 本の本文、うち 40 本を精読、採択 9,982 本の要旨。著者・年の引用、定理の書き方、Impact Statement、Position 論文の型を含む）、**NeurIPS**（NeurIPS 2025 の Oral・Spotlight 60 本の本文——main・Datasets & Benchmarks・Position——、うち 40 本を精読、採択 5,849 本の要旨。番号の引用、定理と限界の置き方、Paper Checklist を含む）、**ACL**（ACL 2025・2026 の受賞論文 68 本の本文、うち 40 本を精読、long paper 3,824 本の要旨。必須の Limitations、倫理の節、言語・注釈・LLM の評価の書き方を含む）。CVPR / ECCV は ICCV、ICLR は ICML、EMNLP / NAACL は ACL で代用可。ほかの学会は手順書と `scripts/corpus.py` でプロファイルを追加できる。**Python（PyMuPDF はプロファイル作成時のみ）** | [zip](dist/venue-style-writer.zip) |
| [rebuttal-phrasebook](skills/rebuttal-phrasebook) | 査読への返信（rebuttal）の Opening Statement・General Response・個別返信の書き出しと結び・期間中の追加メッセージを、OpenReview で公開された実際の査読対応（General Response 約 1.7 万件・個別返信約 12.5 万件）から集計したフレーズ集で提案し、手元の査読と改訂内容に合わせて下書きを作る。各フレーズに使用頻度と、採択・スコア上昇との関係（相関）を添える。投稿先・年度ごとの形式（General Response の有無、文字数制限）に合わせて構成を変える | [zip](dist/rebuttal-phrasebook.zip) |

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
