# 学会を追加する（COLING・WSDM など）

ICCV・CVPR・ECCV・ICML・ICLR・NeurIPS・AISTATS・UAI・COLT・KDD・PAKDD・ACL・EMNLP・NAACL・EACL・AAAI・IJCAI のプロファイルを作ったのと同じ手順で、ほかの学会のプロファイル `references/venues/<venue>/` を作る。所要時間の目安は、論文 70–130 本の取得に 15–30 分、精読エージェント 5 体の分析に 15–30 分、統合に 30–60 分。

## 0. 先に決めること

- **「最高評価」の定義**：学会ごとに名前が違う。公式の採択区分を使う（区分の名前は年度で変わるので、その年の公式サイトで確かめる）。
  - ICCV / CVPR：Oral、Highlight
  - ECCV：Oral、Spotlight（2026。発表枠で決まる。2024 は Oral だけ）
  - NeurIPS / ICML / ICLR：Oral、Spotlight（ICML は spotlight poster と呼ぶ年がある）
  - ACL / EMNLP / NAACL：受賞論文。
    - 賞の種類：Best / Outstanding / Best Resource / Best Theme / Best Social Impact。EMNLP にはさらに SAC Highlight と People's Choice がある。
    - ACL Anthology の XML の `<award>` に入っている。
    - Oral は Anthology に記録されないので使わない。公式プログラムと照合すれば足せるが、受賞だけでも本数は足りる（ACL 2025・2026 で 68 本、EMNLP 2025・2026 の main で 96 本）。
  - AAAI：Outstanding Paper（毎年 3–5 本。特別トラックの賞を足しても 4–8 本）と Oral（2025 は約 600 本、2026 は約 1,050 本。採択の 2–3 割）。Oral は公式の発表スケジュールの PDF にしか載っていない。
  - IJCAI：Oral・Spotlight の区分が無く、本会議の賞は Distinguished Paper（毎年 3 本）だけ。3 年分の 9 本では足りないので、Main Track の採択論文から無作為に足し（`fetch … --award all --poster 51 --seed 0`）、統計は「採択論文の標準」として書き、受賞との違いは精読から傾向として書く。
  - KDD：Oral の区分が無く、各トラック（Research・Applied Data Science・Datasets and Benchmarks・2026 年からの AI for Sciences）の論文賞（Best Paper・Runner-up・Honorable Mention、Research の Best Student Paper）が最高評価。2025・2026 で 25 本あるが、arXiv で KDD の書式の版が見つかったのは 13 本だけなので、Research Track の採択論文を足して 60 本にした（統計は採択論文の標準）。
  - AISTATS：Oral（2024 年 40 本、2025 年 37 本、2026 年は 8 本）と論文賞。賞の形は年で違う（2024 は Best Paper が無く Oral から学生論文 7 本の Outstanding Student Paper Highlights、2025・2026 は Best Paper と Best Student Paper）。2026 年の受賞は公式ページに賞の名前が無いので、受賞者の大学の発表から取った。受賞と Oral の全部で 87 本。
  - UAI：採択論文はすべて Spotlight と Poster で、選ばれた論文だけが Oral（2024 年 27 本、2025 年 19 本、2026 年 24 本）。賞の名前は年で違う（Outstanding Paper → Best Paper、Runner-up、Honorable Mention）。2024 年の Outstanding Paper の 1 本は Oral でなく Spotlight だった。受賞と Oral の全部で 71 本。
  - COLT：Oral の区分が無く、論文賞（Best Paper・Best Student Paper）は毎年 2–3 本。2025 年は公式サイトに受賞のページが無いので、受賞者の大学の発表から取った。採択論文を無作為に足して 60 本にした。
  - PAKDD：意味のある Oral の区分が無く（2024 年は採択の約 75% が Oral）、論文賞は毎年 2–4 本。2024–2026 の 8 本（Survey を除く）のうち、arXiv に LNCS の版があったのは 3 本だけなので、採択論文を足した。受賞の一覧は pakdd.org/awards.html にあるが、写し間違い（2026 年の Best Student Paper に 2025 年の題名）があったので、採択一覧の著者で確かめた。
- **学会の生成 AI の方針**：Call for Papers と学会の方針のページで、AI に本文を書かせてよいかを確かめる。多くの学会は著者の責任で使ってよい（開示が要る学会もある）が、**IJCAI は自分で書いた文を磨くことだけを認め、新しい文・アイデア・論証の生成を禁じる**。**PAKDD（2026 年から）はさらに狭く、文法の誤りの修正だけを認める**（`profile.md` に「文法修正モード」を置き、語の選び方・構成の直しは notes の提案にする。評価は `evals/pakdd-grammar-only-own-draft`）。そういう学会では、プロファイルを「推敲と点検だけ」の形にする：`profile.md` の最初に規定と「頼まれたこと → 動き方」の表と推敲モードの手順を置き、`style.md`・`structure.md`・`phrasebook.md` の冒頭に「著者が自分で書くための指針・推敲の基準として使う」と書き、SKILL.md の 0 節に断る条件を足す。評価には「メモから書いてと頼まれて断る」ケースと「著者の草稿を推敲だけする」ケースを入れる（`evals/ijcai-memo-policy-refusal`、`evals/ijcai-polish-own-draft`）。
- **年度**：直近 2 回。隔年開催（ICCV は奇数年、ECCV は偶数年）や、毎年は開かれない会議（NAACL は 2024・2025 の後、2026 年が無く次は 2027 年）に注意し、存在しない年度を探さない。Anthology の XML が 404 なら、その年の回は無いか、まだ出ていない。
- **ダウンロードの許可**：PDF を 70–130 本取得するので、件数・取得元・合計サイズの見込み（1 本 2–10 MB。ACL は 1 本 1–5 MB）をユーザーに伝えて許可を得る。PDF はテキスト化した後に消す（`--keep-pdf` を付けない）。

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
    - **区分が miniconf JSON に無い年**（CVPR）：2025 年は `decision` が空で、Highlight は公式の Accepted Papers のページのアイコンでしか分からない。2026 年は miniconf JSON に 200 本しか入っていない。そこで `marks` を使う。公式ページから区分ごとにタイトルを拾い、一覧の `decision` を付ける仕組み。
      - `marks` の各項目は `url`・`regex`・`decision` を持つ。`regex` のグループが 1 つならタイトル、2 つなら（ラベル, タイトル）で、`label` が一致する行だけを使う。
      - 照合はタイトルの正規化で行い、合った本数を stderr に出す。公式の本数と比べて確かめる。
      - 正規表現は行をまたがないように tempered で書く（`(?:(?!<strong>).)*?`）。素朴な `.*?` は隣の行のアイコンまで伸び、CVPR 2025 の Highlight が 388 本中 19 本しか合わなかった。
      - 実例は `VENUES` の `cvpr2025`（Accepted Papers のアイコン + `oral_event`）と `cvpr2026`（受賞ページの "Highlight" と Oral セッションのページ）。
    - **miniconf が無い年**：`miniconf` を書かなければ、CVF Open Access の一覧ページのタイトルから名簿を作る（`load_openaccess`。区分は poster、要旨は空）。区分は `marks` で付ける。要旨が無いので、`abstracts` の比較にはその年を入れない。
  - `pmlr`：PMLR の巻のページ（`https://proceedings.mlr.press/v<番号>/`）とタイトルで照合（ICML。2025 は v267、2026 は v306）。PDF の実体は GitHub の mlresearch にある（2024 年の巻は proceedings.mlr.press の直下）。
    - **miniconf と PMLR の組み合わせ**（AISTATS。2024 は v238、2025 は v258、2026 は v300）：miniconf は `https://virtual.aistats.org/static/virtual/data/aistats-<年>-orals-posters.json`。2026 年は Oral の 2 本が先に Poster の枠で載っているので、`oral_event: True`（Oral の発表枠で区分を決める）を付ける。タイトルの照合では LaTeX の命令を無視する（片方が `$\mu$P`、もう片方が `$μ$P` だった。`norm_title`）。照合できないのは Poster だけで、上位はすべて合った。
    - **見出しの誤認**（AISTATS で足した）：序論の番号つきの箇条書きの項目（"2 Negative feedback. The user …"、"3 Empirical Validation (Section 5): We conduct …"）が節の見出しになった。`pdf_to_struct` は、文が続く見出し・ハイフンで切れた見出し・談話の副詞（However, Moreover, …）で始まる見出し・5 語以上でピリオドで終わる節の見出しを退ける。さらに、節の見出しを大文字で書く論文で大文字でない節の見出しが混じったら、それを退けてもう一度読み、同じ番号の大文字の見出しが現れたときだけ採る（本物の小文字の見出しは残る）。参考文献の見出しが "Bibliography" の論文もあるので、そこでも止める。新しい学会では、取得の後に節の見出しの一覧を点検し、怪しい論文だけを `--keep-pdf` で取り直して確かめる。
    - **文字の無いページ**：PDF のページが画像だと、そのページの本文が抜ける（AISTATS の 1 本は 5–8 ページに文字が無く、実験と結論が読めなかった）。語数が他より極端に少ない論文を点検し、集計から外して `corpus.md` に書く。
    - **miniconf が無く、Oral がプログラムにだけある会議**（UAI。2024 は v244、2025 は v286、2026 は v337）：`load_pmlr_volume` で巻のページを名簿にし、Oral は公式の Schedule のページから `marks` の正規表現で付ける。2025・2026 年は OpenReview へのリンクの「題 (番号)」が Oral だけに出る。2024 年は Spotlight の枠も同じ形のリンクを持つので、`marks` の `block`（ページのうち、この正規表現に合う部分だけから拾う。ここでは `<b>Oral Session \d+:.*?</table>`）で Oral の表に絞った。受賞は `titles` に書き写す。
    - **要旨が名簿に無い会議**（UAI）：`abstracts_page` と `abstracts_regex`（グループが (タイトル, 要旨) の 2 つ）を書くと、公式の Accepted Papers のページの要旨をタイトルの照合で名簿に付ける。これで `abstracts` の比較ができる。
    - **miniconf が無い会議**（COLT。2024 は v247、2025 は v291、2026 は v336）：`miniconf` を書かなければ、`load_pmlr_volume` が巻のページそのものを名簿にする（区分は poster、受賞は `marks`）。各論文のページ範囲（"PMLR 336:75-105"）からページ数を取り、`min_pages` 未満（著者が proceedings を辞退した 1–3 ページの要旨）を `short`、"(Invited) Open Problem" を `open_problem`、序文を `front` にして標本から外す。
    - 受賞が要旨だけのとき（COLT 2024・2025 の Best Paper）は、`award_abstract_only` になる。その行を別の一覧にして `arxiv` で探し、`fetch … --check colt`（1 ページ目に COLT か PMLR の表示、参考文献が 25 ページ目まで、1 段組）で COLT の書式の版だけを使う。
    - 長い理論の論文は 2 ページ目に目次があり（"1 Introduction 3"）、その行が節の見出しになっていた。`pdf_to_struct` は、最初の 4 ページで「番号 + 題 + ページ番号」のブロック（行が分かれていても、つないで見る）が 5 つ以上あるページを目次とみなして落とす。番号つきの箇条書きの項目（"2. The adversary replies with … satisfying"）が見出しになって本当の "2. Main results" が落ちていたので、見出しの候補が機能語（the、with、satisfying など）で終わるものは退ける。
    - PDF の抽出で数式は崩れる（記号・添字が欠ける）。精読の依頼文には「数式の中身ではなく、数式の前後の文を読む」と書く。
  - `anthology`：ACL Anthology（ACL。EMNLP・NAACL・EACL も同じ形）。miniconf の代わりに、GitHub の `acl-org/acl-anthology` にある会議ごとの XML（`data/xml/<year>.<venue>.xml`）を `anthology_xml` に指定する。`anthology_prefix`（例 `2025.acl`）と `volumes`（`["long"]` など。Findings・Demo・SRW は別の巻なので入れない）で範囲を決める。`<award>` がある論文が `decision = "award"`、それ以外が `poster` になり、賞の名前は `session` に入る。PDF は `https://aclanthology.org/<id>.pdf`。

    ```python
    "emnlp2025": {"name": "EMNLP 2025",
      "anthology_xml": "https://raw.githubusercontent.com/acl-org/acl-anthology/master/data/xml/2025.emnlp.xml",
      "anthology_prefix": "2025.emnlp", "volumes": ["main"], "pdf_from": "anthology",
      "top": ["award"], "verified": "<確認した日>"},
    ```

    巻の名前（`long` / `main` など）は会議と年で違うので、XML の `<volume id=…>` で確かめる（ACL は `long` と `short` が別の巻、EMNLP は `main` に両方が入る）。受賞の印が XML に入るのは会議の後しばらくしてから。入っていなければ公式サイトの受賞一覧と照合する。取得は `fetch … --award all`。
    - 受賞の種類で本数を変えたいとき（EMNLP では SAC Highlight Award が受賞の半数近くを占める）は、`list` の出力から論文を選んだ一覧を自分で作り、それを `fetch … --award all` に渡す。賞の名前は各論文の `session` に入っている。
    - **XML の `<award>` に賞の名前が無い会議**（EACL 2023・2024）：`load_anthology` は名前が無ければ "Award" とする。賞の名前は公式の Best Paper Awards のページから `marks` の `titles` で付ける（照合だけなので、本数が XML と合うかを確かめる）。EACL 2026 の XML は `name` 属性に賞の名前を持つが、`<award>` の本文は選考理由の文なので、名前は `name` から取る。EACL は毎年ではない（2025 年の回は無い）ので、XML が 404 なら年を飛ばす。
    - **XML に受賞の印が無い会議**（NAACL 2024・2025）：公式の発表（ブログ、発表スライド）から本会議の賞を書き写し、`marks` に `{"url": 出典, "decision": "award", "titles": [(賞の名前, タイトル), …]}` として書く。`titles` はページを取得せずに照合し、賞の名前を `session` に入れる。照合できなかったタイトルは stderr に出る。LaTeX の残り（`	exttt{}`）でタイトルの末尾が食い違うときは、正規化した先頭 40 字が一意に合えば同じ論文とみなす。Demo・Industry・SRW の賞は本会議の論文ではないので入れない。
  - `neurips`：proceedings.neurips.cc の巻のページ（`.../paper_files/paper/<year>/vol<NN>-main-conference`）とタイトルで照合（NeurIPS。main・Datasets & Benchmarks・Position の 3 track が同じページにある）。
    - miniconf JSON の `sourceurl`（OpenReview の group）から track が分かる。`list --track Conference` のように track ごとに一覧を作る。
    - `fetch` を track ごとに本数を変えて、同じ `--out` に何回か実行する（manifest は足し合わされる）。
    - proceedings は会議の後に出るので、開催前の年（2026-12-01 時点の NeurIPS 2026）は取れない。
    - **ICLR も同じ形**（proceedings.iclr.cc の `.../paper_files/paper/<year>`。2024 年の回から）なので `pdf_from: "neurips"` を使う。
      - miniconf JSON には TMLR（journal-to-conference）と Blog Posts の発表も入っている。`list` と `abstracts` で `--track Conference` を付けて外す。
      - ICLR 2026 は Spotlight の区分が無い（Oral と Poster だけ）。要旨は `iclr-2026-abstracts.json` にある。
      - **OpenReview はスクリプトからの PDF の取得を 403 で拒む。回避しない**。proceedings が出る前の年は取れない。
  - `miniconf`：miniconf JSON の `paper_pdf_url` をそのまま使う（ECCV）。
    - ECCV 2024 は ecva.net の公式公開版、2026 は公式バーチャルサイトのメディアサーバー（media.eventhosts.cc）を指す。
    - ECCV の `decision` は空（2024）か全部 "Accept Poster"（2026）。Oral と Spotlight は発表枠で決まるので、`oral_event: True` と `spotlight_event: True` を付ける。
    - 2026 年の要旨は `eccv-2026-abstracts.json` にある。
  - `arxiv`（AAAI）：proceedings（ojs.aaai.org）はボット判定のページ（Anubis）で守られていて、スクリプトでは取れない。**回避しない**。代わりに次の 3 段で作る。
    1. `list`：`schedule_pdfs` に Oral の発表スケジュールの PDF（2025 は罫線のある表なので `mode: "table"`、2026 は罫線が無いので `mode: "words"`）を書き、名簿を作る。2025 の PDF はタイトルがセルの高さで切れているので、照合は先頭一致でも行う。受賞は `marks` の `titles` に書き、名簿に無い論文（特別トラック、Oral でない年）は `add_missing: True` で行を足す。`list` は PDF を引かない。
    2. `arxiv`：名簿から論文を選び（受賞は全部、Oral はセッションから決めた分野の大きさに比例させ、各分野 2 本以上）、arXiv の API でタイトルから探す。API の求めに従い 3 秒以上あける。
    3. `fetch … --workers 1 --sleep 15 --check aaai`：arXiv の robots.txt の Crawl-delay（15 秒）を守る。arXiv の版には拡張版（付録つき、参考文献が 10 ページ目以降）や別の書式の版があるので、US レター判で、参考文献が 9 ページ目までに始まり、AAAI の著作権表示か AAAI の記載（arXiv のコメントか 1 ページ目）があるものだけを残す。外した論文は `json/<id>.skip` に理由を書き、取り直さない。2024–2026 年の受賞 16 本のうち arXiv にあったのは 13 本、そのうち書式の点検を通ったのは 8 本だった。
    - aaai.sty の既定では節に番号が無い（`\setcounter{secnumdepth}{0}`）。VENUES に `font_heads: True` を書くと、`pdf_to_struct` が、全部が太字で本文より大きい字の行を見出しとみなす（本文より 1.5pt 以上大きければ節、それ未満なら小節）。見出しと段落が 1 つのブロックに入っていても、行ごとの字の情報で切り分ける。文字と字の情報は PyMuPDF の同じ `dict` から作る（`get_text("blocks")` と `dict` ではブロックの番号がずれて、見出しが二重に出た）。
    - AAAI の 1 ページ目の著作権表示と、arXiv の版の左余白の識別子（`arXiv:2412.08457v2 [cs.AI] …`）は `BOILER` が消す。
  - `arxiv`（KDD）：ACM Digital Library（dl.acm.org）と acm.org は Cloudflare のボット判定で 403 を返す。**回避しない**。AAAI と同じ 3 段で作る。
    1. `list`：`roster_pages` に採択論文の一覧のページを書く（`{"url", "regex", "track"}`。KDD 2025 の Research Track は `<td><strong>タイトル</strong><br/>DOI:` の形で 552 本）。`load_roster` がタイトルを `decision = "poster"` の行にする。受賞は公式の Awards のページから `marks` の `titles`（賞の名前とトラック、例 "Best Paper Runner-up, ADS"）に書き、名簿に無いトラックの論文は `add_missing: True` で足す。KDD 2026 は名簿を作らず、受賞だけを使った。
    2. `arxiv … --poster N`：受賞は全部、採択は名簿から N 本を無作為に選んで arXiv の API で探す（KDD は 146 本を引いて 75 本が見つかった）。
    3. `fetch … --workers 1 --sleep 15 --check kdd`：US レター判で、参考文献が 10 ページ目までに始まり、KDD の年の記載（`KDD '25` など、SIGKDD の会議名、または arXiv のコメント）と、1 ページ目に ACM Reference Format か CCS Concepts があるものだけを残す。外した理由は `json/<id>.skip` に書かれる（KDD では、KDD の記載が無い 8 本、ACM の書式でない 4 本、拡張版・別の書式 3 本）。
    - ACM の 1 ページ目の囲み（CCS Concepts の `• Computing methodologies → …`、Keywords、ACM Reference Format、著作権・ライセンス・ISBN・DOI の行、`KDD '25, August …` の会議の行、所属・共同第一著者の脚注）は `ACM_BOILER` が消し、Keywords のような語の列挙の行（文の終わりが無く、カンマ・セミコロンで 3 項目以上、1 項目 5 語以下）は `is_keyword_list` が消す。これが無いと、要旨の節にこれらが混ざって語数が倍になった。
  - `arxiv`（PAKDD）：proceedings は Springer の LNAI で、PDF は有料。著者の arXiv の版を使う。KDD と同じ 3 段。
    1. `list --decisions award,poster`：`roster_pages` の各項目に `start` / `end` を書くと、1 ページに並ぶトラック（Main Track と Special Track on LLMs）の部分だけを読む。2024 年はタブの表（`<td align="left">タイトル</td>`）、2025 年は `<p class="font-medium">#番号 タイトル</p>`、2026 年は表の行。
    2. `arxiv … --award all --poster N`：年ごとに見つかりやすさが違い、採択論文は約 4 割しか見つからなかった。足りなければ、試したタイトルを名簿から除いた一覧を作って、もう一度引く。
    3. `fetch … --workers 1 --sleep 15 --check pakdd`：参考文献が 13 ページ目までに始まり、1 ページ目に Keywords があり（LNCS）、2–4 ページ目が 2 段組でない版だけを残す。PAKDD の論文でも、arXiv には ACL 形式などの別の原稿を置いていることがある（2024 年の Best Paper）。
    - LNCS の偶数ページの柱は、著者名の一覧や "Authors Suppressed Due to Excessive Length" のこともあり、ECCV 用の正規表現（頭文字か "et al."）では落ちなかった。`pdf_to_struct` は、2 ページ以上の上端で同じ文字列（ページ番号を除く）の行を柱として落とす。ページ下の脚注（本文より 1pt 以上小さい字で、番号から始まるブロック）も、番号つきの見出しと取り違えていたので落とす（URL を含むものは番号を外して残す）。要旨の後の Keywords の行は `BOILER` が消す。
  - `ijcai`：ijcai.org の proceedings のページ（`https://www.ijcai.org/proceedings/<year>/`）から名簿を作る（`load_ijcai`）。各論文は `paper_wrapper` の行で、タイトル・PDF・節（`section_title`：Main Track、Special Track、Survey Track など）・分野（`subsection_title`）が取れる。`tracks` で使う節を選ぶ（2024・2025 は `["Main Track"]`。2026 は Main Track の中の Search と Uncertainty in AI が別の節に分かれていたので足した）。区分はすべて poster で、Distinguished Paper は公式の発表（AIhub の記事など）から `marks` の `titles` で付ける。要旨は proceedings のページに無いので、`abstracts` の比較は使わない（本文から抽出した Abstract の節で数える）。
- `decision` の名前が学会・年度で違うので、最初に `collections.Counter` で中身を確かめる。
  - `decision_map` で区分名をそろえる（例：ICML 2025 の `accept (spotlight poster)` → `spotlight`、2026 の `accept (regular)` → `poster`）。
  - **decision に Oral が無く、Oral の発表枠（`eventtype == "Oral"`）で決まる年** がある（ICML 2026、ECCV）。そのときは `oral_event: True`。Spotlight も発表枠で決まるなら `spotlight_event: True`（ECCV 2026）。
  - 要旨が orals-posters JSON に無い年は、同じページにある `…-abstracts.json`（`{id: 要旨}`）を `abstracts` に指定する（ICML 2026）。
- 複数年を合わせるときは、`list` を年ごとに実行し、`fetch` に一覧を並べて渡す（年ごとに同じ本数を抽出する）。`abstracts` も `--venue icml2025 icml2026` のように並べられる。

## 2. 取得してテキスト化する（`fetch`）

```bash
python -P <skill_dir>/scripts/corpus.py list  --venue cvpr2025 -o <work>/papers.json
python -P <skill_dir>/scripts/corpus.py fetch <work>/papers.json --out <work>/corpus --oral all --highlight 64 --seed 0
```

- `pdf_to_struct` はページごとに 1 段組か 2 段組かを判定する（左右の段に 15 語を超える段落がそれぞれ 2 つ以上あれば 2 段組）。2 段組（ICCV・CVPR・ICML・ACL）は左段 → 右段の順、1 段組（NeurIPS・ICLR）は上から順に読む。NeurIPS を作るまでは 2 段組の並べ方だけで、1 段組のページでは幅の狭い見出しが段落より先に並び、段落が隣の節に入っていた。ACL の PDF は節番号と題が別の行に分かれることがある（`1` / `Introduction`）が、`pdf_to_struct` はこれを 1 つの見出しにつなぐ。1 ページ目の下にある会議の脚注（`Proceedings of the … Annual Meeting …`）は `scrub()` が消す。ICLR の各ページの上にある "Published as a conference paper at ICLR 2025" は `BOILER` と `FOOTER_RE` が消す。LNCS（ECCV）の 2 ページ目以降の柱（奇数ページは「短いタイトル + ページ番号」、偶数ページは「ページ番号 + 著者名 et al.」）は、`pdf_to_struct` がページ上端の短い行として落とす。これを落とさないと、"2 Kim et al." が節の見出しとして切り出され、節番号の判定も狂う。LNCS の箇条書きの記号（–）は、`intro_features` が段落の頭の "- " として数える。ほかの学会で同様の脚注・ヘッダが本文に混ざったら `FOOTER_RE` に足す。番号なしの節（ICLR の Reproducibility Statement、LLM 利用の開示など）は `UNNUM_HEADS` と `CANON` に足すと、見出しとして切り出され、`check` でコーパスの 80% 以上にある節が欠けていれば知らせる。
- 3–5 本を `--keep-pdf` で取り、`json/` の節の切れ方を目で確かめてから全件を取る。数式番号を見出しと誤認していないか（`next_ok` の判定）を見る。
- NeurIPS / ICLR / ICML は付録（NeurIPS はチェックリストも）が本文の後ろに続く。`References` で止めているので付録は入らない（それでよい）。
- CVF の PDF 名はタイトルを含むので長く、Windows ではパスが 260 字を超えて保存に失敗した。`fetch` は 80 字を超える名前を「先頭 60 字 + ハッシュ 8 字」に縮める。
- IJCAI の PDF 名は通し番号だけ（`0225.pdf`）で、年が違うと同じ名前になる（60 本が 59 個の JSON になった）。`fetch` は数字だけの名前に URL の年を付ける（`2025_0225`）。
- `fetch` の `--poster N` で、受賞などの最高評価に加えて通常の採択論文を N 本無作為に取れる（IJCAI）。
- 2 段組の判定（IJCAI で直した）：1 ページ目は要旨が左段を占め、右段は序論の長い段落が 1–2 個しか無いことがあり、「左右に 2 つ以上」の条件では 1 段組と誤認して右段を要旨より先に読んでいた（要旨が 600 語になった）。左段だけ（ページ幅の 55% より左で終わる）・右段だけ（45% より右で始まる）の段落の語数がどちらも 100 語以上あれば、段落の数が少なくても 2 段組とみなす。x の位置で絞っているので、LNCS の中央寄せの 1 段組は誤認しない。
- IJCAI の各ページの上の柱（`Proceedings of the Thirty-Fourth International Joint Conference on Artificial Intelligence (IJCAI-25)`、2026 は IJCAI-ECAI と Special Track の名前つき）は `FOOTER_RE` が消す。直した後で、段落にこの文字列が残っていないことを数えて確かめた。

## 3. 集計する（`stats`、`abstracts`）

```bash
python -P <skill_dir>/scripts/corpus.py abstracts --venue cvpr2025 -o <work>/abstract_stats.json
python -P <skill_dir>/scripts/corpus.py families <work>/corpus -o <work>/families.json
python -P <skill_dir>/scripts/corpus.py stats <work>/corpus -o <work>/stats.json \
  --venue-name "CVPR 2025 + 2026 (Oral + Highlight)" \
  --abstracts <work>/abstract_stats.json --families <work>/families.json
```

`stats` は最後に回し、`--venue-name`・`--abstracts`・`--families` を必ず付ける。付けないと、`check` の見出しに学会名が出ず、要旨の比較（最高評価で少ない語）も使われない（NAACL で一度付け忘れた）。

公式の要旨が無い論文（CVPR 2026 など）は、`stats` が本文から抽出した Abstract の節で要旨の語数・文数を数える。

`stats.json` は `references/venues/<venue>/stats.json` にコピーする（`check` が使う）。ただし `per_paper` と `ngrams` の長いリストはそのまま残してよい（数百 KB 程度）。

## 4. 精読する（エージェント 5 体）

`references/analyst_brief.md` の依頼文を使う。Oral から会場のセッション（分野）ごとに 2 本ずつ 24 本、Highlight / Spotlight から 16 本、計 40 本を選び、8 本ずつ 5 体に割り当てる。分野が偏らないように、1 体に同じセッションの論文を集めない。受賞論文で作るとき（ACL）は、特別賞（Best / Resource / Theme / Social Impact）をすべてと、Outstanding から年ごとに同数を選び、1 体に論文の種類（分析・資源・手法）が混ざるようにする。依頼文の「学会に固有の項目」に、その学会の必須の節（ACL なら Limitations・倫理・言語の明示・注釈・LLM の評価）を足す。各エージェントには、担当する論文のファイル名をそのまま並べて渡す。「deep_batches.json の 1 番目の配列（要素 1）」のような指し方は、1 から数えるか 0 から数えるかで読みが割れる。CVPR では、5 体中 2 体が 1 から数えて、8 本を 2 回読み、別の 8 本を誰も読まなかった。

## 5. プロファイルを書く

ICCV・ICML・ACL のファイルと同じ構成にする（ほかの学会とも比べやすいように、見出しもそろえる）。

| ファイル | 中身 |
| --- | --- |
| `profile.md` | 形式（ページ数・テンプレート・匿名性・補足資料・LLM の方針）、数字の要約、最重要の原則、査読基準の要点 |
| `structure.md` | タイトル・要旨・序論・関連研究・手法・実験・結論・キャプションの型（論文の種類別） |
| `style.md` | 語の選び方・論証の運び・リズム・時制・相互参照の書式 |
| `phrasebook.md` | 節と働きごとの定型句（件数つき） |
| `corpus.md` | 対象論文の一覧、集計の方法と限界 |
| `stats.json` | `check` が読む数値 |

最後に SKILL.md の「対応している学会」の表（分野・学会・状態・プロファイルのパスだけ）と、`references/venues/overview.md`（元になった論文の年度・区分・本数と学会ごとの注意）を更新する。

## 学会ごとの違いで特に気をつける点（調べる項目）

- ページ数（本文の上限、参考文献・付録・Limitations・Broader Impact・Checklist の扱い）
- 必須の節（ICML の Impact Statement、NeurIPS の Paper Checklist、ICLR の Reproducibility / Ethics Statement（任意）と 2026 年からの LLM 利用の開示、ACL の Limitations は必須でページ数に数えない、など）
- 生成 AI の方針（使ってよいか、開示が要るか、生成を禁じるか。IJCAI は推敲だけ。AAAI は 2025 年は LLM の生成した文を禁じていたが、2027 年は「慎重に使ってよい」に変わった。KDD など ACM の会議は ACM の Policy on Authorship に従い、AI に生成させた文・図・コードを論文の中で申告する。年ごとに確かめる）
- 書式（1 段組か 2 段組か、`\paragraph` の多さ、図表の位置）
- 相互参照の書式（CVF 系は `Fig.` `Tab.` `Sec.` `Eq.` の省略形が多い。ACL は `Figure` `Table` `Section` が多い）
- 文化（理論の比重、定理・命題の書き方、統計的な有意性の書き方、ACL の "we" の使い方など）
