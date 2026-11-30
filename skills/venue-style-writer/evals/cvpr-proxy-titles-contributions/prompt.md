---
tags: [venue-style-writer]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

CVPR に出したい論文のタイトル案と、Introduction の最後に置く貢献の箇条書きだけ作ってほしい。内容は次のとおり。

- 長時間の動画（1 時間以上）に対する質問応答で、マルチモーダル LLM はフレームを均等に間引くので、答えに必要な数秒の場面を落とす。
- 提案：質問文から「どの時間帯を見るべきか」を粗い要約から推定し、その区間だけ高いフレームレートで読み直す 2 段階の読み方（名前は SkimScan にしたい）。学習なしで既存の MLLM に後付けできる。
- 結果：LongVideoBench で 3 つの MLLM すべてで正解率が上がった（+4.1、+3.6、+5.2 ポイント）。入力トークン数は均等サンプリングと同じ。
- 分析：答えに必要な場面が短いほど改善が大きい。
