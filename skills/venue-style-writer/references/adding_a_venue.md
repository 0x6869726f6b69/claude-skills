# 学会を追加する（ICML / ICLR / NeurIPS / ACL / CVPR / ECCV など）

ICCV のプロファイルを作ったのと同じ手順で、ほかの学会のプロファイル `references/venues/<venue>/` を作る。所要時間の目安は、論文 100–130 本の取得に 20–30 分、精読エージェント 5 体の分析に 15–30 分、統合に 30–60 分。

## 0. 先に決めること

- **「最高評価」の定義**：学会ごとに名前が違う。公式の採択区分を使う（区分の名前は年度で変わるので、その年の公式サイトで確かめる）。
  - ICCV / CVPR：Oral、Highlight
  - ECCV：Oral（ECVA の一覧）
  - NeurIPS / ICML / ICLR：Oral、Spotlight（ICML は spotlight poster と呼ぶ年がある）
  - ACL：Best / Outstanding paper と Oral（ACL Anthology と公式プログラム）
- **年度**：直近 2 回。隔年開催（ICCV は奇数年、ECCV は偶数年）に注意し、存在しない年度を探さない。
- **ダウンロードの許可**：PDF を 100 本以上取得するので、件数・取得元・合計サイズの見込み（1 本 2–10 MB）をユーザーに伝えて許可を得る。PDF はテキスト化した後に消す（`--keep-pdf` を付けない）。

## 1. 一覧を作る（`scripts/corpus.py list`）

`scripts/corpus.py` の `VENUES` に 1 行足す。

```python
"cvpr2025": {
    "name": "CVPR 2025",
    "miniconf": "https://cvpr.thecvf.com/static/virtual/data/cvpr-2025-orals-posters.json",
    "index": "https://openaccess.thecvf.com/CVPR2025?day=all",
    "pdf_from": "cvf",
    "top": ["oral", "highlight"],
    "verified": "<確認した日>",
},
```

- `miniconf`：公式バーチャルサイト（ICCV / CVPR / NeurIPS / ICML / ICLR は同じ仕組み）のページ `.../virtual/<year>/papers.html` のソースに出てくる `orals-posters.json`。各論文の `decision`（oral / highlight / spotlight / poster）が入っている。**URL は推測で書かず、ページのソースで確かめる。**
- `pdf_from`（実装済みのもの）：
  - `cvf`：CVF Open Access の一覧ページとタイトルで照合（ICCV・CVPR）。
  - `pmlr`：PMLR の巻のページ（`https://proceedings.mlr.press/v<番号>/`）とタイトルで照合（ICML。2025 は v267、2026 は v306）。PDF の実体は GitHub の mlresearch にある。
- まだ実装していないもの：
  - NeurIPS / ICLR は PMLR に載らない。JSON の `paper_url`（OpenReview の forum id）から PDF を引くか、NeurIPS は proceedings.neurips.cc を照合する。**OpenReview がボット判定をかけてきたら回避しない**。代わりに arXiv 版（タイトル検索）か、ユーザーに PDF を用意してもらう。
  - ECCV（ECVA）と ACL（ACL Anthology）は miniconf JSON が無い。公式の一覧ページ（ecva.net の papers.php、aclanthology.org の会議ページ）と公式プログラムの区分を照合するアダプタを書く。
- `decision` の名前が学会・年度で違うので、最初に `collections.Counter` で中身を確かめる。
  - `decision_map` で区分名をそろえる（例：ICML 2025 の `accept (spotlight poster)` → `spotlight`、2026 の `accept (regular)` → `poster`）。
  - **decision に Oral が無く、Oral の発表枠（`eventtype == "Oral"`）で決まる年** がある（ICML 2026）。そのときは `oral_event: True`。
  - 要旨が orals-posters JSON に無い年は、同じページにある `…-abstracts.json`（`{id: 要旨}`）を `abstracts` に指定する（ICML 2026）。
- 複数年を合わせるときは、`list` を年ごとに実行し、`fetch` に一覧を並べて渡す（年ごとに同じ本数を抽出する）。`abstracts` も `--venue icml2025 icml2026` のように並べられる。

## 2. 取得してテキスト化する（`fetch`）

```bash
python -P <skill_dir>/scripts/corpus.py list  --venue cvpr2025 -o <work>/papers.json
python -P <skill_dir>/scripts/corpus.py fetch <work>/papers.json --out <work>/corpus --oral all --highlight 64 --seed 0
```

- 既定の抽出は CVF の 2 段組を想定している。1 段組（ICLR / NeurIPS / ICML の多く）では、`pdf_to_struct` の段の判定が全ブロックを左段とみなすだけなので、そのまま動く。ACL の 2 段組も動くが、節番号の書式（`1 Introduction`）は `HEAD_RE` で拾える。
- 3–5 本を `--keep-pdf` で取り、`json/` の節の切れ方を目で確かめてから全件を取る。数式番号を見出しと誤認していないか（`next_ok` の判定）を見る。
- ICLR / NeurIPS / ICML は付録が本文の後ろに続く。`References` で止めているので付録は入らない（それでよい）。

## 3. 集計する（`stats`、`abstracts`）

```bash
python -P <skill_dir>/scripts/corpus.py stats <work>/corpus -o <work>/stats.json
python -P <skill_dir>/scripts/corpus.py abstracts --venue cvpr2025 -o <work>/abstract_stats.json
```

`stats.json` は `references/venues/<venue>/stats.json` にコピーする（`check` が使う）。ただし `per_paper` と `ngrams` の長いリストはそのまま残してよい（数百 KB 程度）。

## 4. 精読する（エージェント 5 体）

`references/analyst_brief.md` の依頼文を使う。Oral から会場のセッション（分野）ごとに 2 本ずつ 24 本、Highlight / Spotlight から 16 本、計 40 本を選び、8 本ずつ 5 体に割り当てる。分野が偏らないように、1 体に同じセッションの論文を集めない。

## 5. プロファイルを書く

ICCV のファイルと同じ構成にする（ほかの学会とも比べやすいように、見出しもそろえる）。

| ファイル | 中身 |
| --- | --- |
| `profile.md` | 形式（ページ数・テンプレート・匿名性・補足資料・LLM の方針）、数字の要約、最重要の原則、査読基準の要点 |
| `structure.md` | タイトル・要旨・序論・関連研究・手法・実験・結論・キャプションの型（論文の種類別） |
| `style.md` | 語の選び方・論証の運び・リズム・時制・相互参照の書式 |
| `phrasebook.md` | 節と働きごとの定型句（件数つき） |
| `corpus.md` | 対象論文の一覧、集計の方法と限界 |
| `stats.json` | `check` が読む数値 |

最後に SKILL.md の「対応している学会」の表を更新する。

## 学会ごとの違いで特に気をつける点（調べる項目）

- ページ数（本文の上限、参考文献・付録・Limitations・Broader Impact・Checklist の扱い）
- 必須の節（NeurIPS / ICML / ICLR の Impact Statement、ACL の Limitations は必須でページ数に数えない、など）
- 書式（1 段組か 2 段組か、`\paragraph` の多さ、図表の位置）
- 相互参照の書式（CVF 系は `Fig.` `Tab.` `Sec.` `Eq.` の省略形が多い。ACL は `Figure` `Table` `Section` が多い）
- 文化（理論の比重、定理・命題の書き方、統計的な有意性の書き方、ACL の "we" の使い方など）
