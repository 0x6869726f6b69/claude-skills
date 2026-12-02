# 学会プロファイルの一覧：元になった論文と注意

SKILL.md の「対応している学会」の表の補足。各プロファイルが、どの年度・区分の論文を何本読んで作ったかと、学会ごとの注意をまとめる。対象論文の一覧・集計の方法・限界の詳細は、各学会のフォルダの `corpus.md` にある。

## CV 系

| 学会 | 元になった論文と注意 |
| --- | --- |
| **ICCV**（`iccv/`） | ICCV 2025 の Oral 64 本・Highlight 63 本の本文、うち 40 本を精読、全採択 2,701 本の要旨。ICCV は奇数年のみ開催で 2026 年の回は無い |
| **CVPR**（`cvpr/`） | CVPR 2025・2026 の Oral 30 本・Highlight 30 本の本文、うち 40 本を精読、2025 年の採択 2,871 本の要旨（2026 年は要旨の公開データが無い）と 2 年分のタイトル。ICCV と同じ CVF の 2 段組・8 ページ |
| **ECCV**（`eccv/`） | ECCV 2026 の Oral 28 本すべてと Spotlight 32 本の本文、うち 40 本を精読、採択 2,834 本の要旨。ECCV は偶数年のみ開催で 2025 年の回は無い。LNCS の 1 段組・14 ページ |

## ML・データマイニング系

| 学会 | 元になった論文と注意 |
| --- | --- |
| **ICML**（`icml/`） | ICML 2025・2026 の Oral 40 本・Spotlight 40 本の本文、うち 40 本を精読、採択 9,982 本の要旨。Position 論文の型を含む |
| **ICLR**（`iclr/`） | ICLR 2025 の Oral 20 本・Spotlight 15 本と ICLR 2026 の Oral 25 本の本文（2026 年は Spotlight の区分が無い）、うち 40 本を精読、採択 9,061 本の要旨。PDF は proceedings.iclr.cc から |
| **NeurIPS**（`neurips/`） | NeurIPS 2025 の Oral・Spotlight 60 本（main track 48、Datasets & Benchmarks 4、Position 8）の本文、うち 40 本を精読、採択 5,849 本の要旨。2026 年は proceedings が未刊行のため含めていない |
| **AISTATS**（`aistats/`） | AISTATS 2024・2025・2026 の論文賞 11 本（2025・2026 の Best Paper・Best Student Paper と、2024 の Outstanding Student Paper Highlights 7 本）と Oral 76 本の全部（87 本）の本文、うち 40 本を精読。統計は、PDF の 4 ページが画像で読めなかった 1 本を除く 86 本。区分は virtual.aistats.org の miniconf JSON、本文は PMLR（オープンアクセス）。最高評価 85 本とそれ以外の採択 1,061 本の要旨を比べた。定理と実験の両方を持つ論文が 7 割で、統計と ML の両方の読者に向けて書く。AISTATS 2027 は生成 AI を使ってよいが、参考文献の直前の AI Use Statement が必須（無いと desk reject）で、全投稿に事実の正しさを点検する AI の査読が付く。2027 年（モントリオール）の締め切りは 2026 年 10 月 6 日で、2026-12-02 の時点で過ぎている |
| **UAI**（`uai/`） | UAI 2024・2025・2026 の論文賞 8 本（Outstanding Paper・Best Paper・Best Student Paper と、その Runner-up・Honorable Mention）と Oral 63 本の全部（71 本）の本文、うち 40 本を精読。Oral は公式の Schedule の発表枠、受賞は Best Papers のページ（2026 年は Schedule の印）から取った。本文は PMLR（オープンアクセス）。最高評価 71 本とそれ以外の採択 687 本の要旨を、公式の Accepted Papers のページで比べた。定理を持つ論文が 9 割近く、強調語は 17 学会で最も少ない。引用は著者・年の角括弧。UAI 2026 は LLM を執筆を助ける道具として使ってよく、本文に証明か概略を求める。2027 年の規定は 2026-12-02 の時点で未公開（2026 年の締め切りは 2 月 25 日） |
| **COLT**（`colt/`） | COLT 2024・2025・2026 の論文賞 7 本（Best Paper・Best Student Paper〔Mark Fulk Award〕。8 本のうち、proceedings を辞退して要旨だけの 1 本は arXiv の版も長すぎて外した）と、採択論文 53 本の本文、うち 40 本を精読。Oral の区分が無いので、統計は採択論文の標準を表す。本文は PMLR（オープンアクセス）。ほぼすべての論文が定理と証明を中心にし、図はほとんど無い。COLT 2026 の LLM の規定は、執筆・数学・研究に使ってよい（モデルの変わった貢献は書くよう勧める）。2027 年（東京）の規定は未公開で、締め切りは 2027 年 1 月 29 日 |
| **KDD**（`kdd/`） | KDD 2025・2026 の論文賞 13 本（Research・ADS・Datasets and Benchmarks・AI for Sciences の各トラックの Best Paper・Runner-up・Honorable Mention など）と、KDD 2025 の Research Track の採択 47 本の本文、うち 40 本を精読。Oral の区分が無いので、統計は Research Track の採択論文の標準を表す。ACM Digital Library はボット判定で守られていて取らなかったので、本文は著者が arXiv に置いた ACM の sigconf の版。ACM の方針で、生成 AI に文などを作らせたら論文の中で申告する。2027 年は締め切りが年 2 回で、第 1 回は終わり、第 2 回は 2027 年 2 月 |
| **PAKDD**（`pakdd/`） | PAKDD 2024・2025・2026 の論文賞 3 本（Best Paper・Runner-up・Best Student Paper。Survey Track の賞を除く 8 本のうち、arXiv に LNCS の版があったもの）と、Research Track と LLM の特別トラックの採択 36 本の本文、すべて精読。意味のある Oral の区分が無いので、統計は採択論文の標準を表す。Springer の PDF は有料なので、本文は著者が arXiv に置いた LNCS の版。**PAKDD 2026・2027 の規定では、生成 AI は文法の誤りの修正にだけ使えるので、著者が書いた英文の文法の修正と点検だけを行い、本文は書かない**（SKILL.md の 0 節）。2027 年（ウェリントン）の締め切りは 2026 年 12 月 4 日 |

## AI 全般

| 学会 | 元になった論文と注意 |
| --- | --- |
| **AAAI**（`aaai/`） | AAAI-25・26 の Oral 52 本と、2024–2026 の受賞 8 本（Outstanding Paper と特別トラックの賞）の本文、うち 40 本を精読。公式の PDF はボット判定で守られていて取らなかったので、本文は著者が arXiv に置いた AAAI の書式の版。Oral は分野の比率を名簿に合わせた。AAAI-27 は生成 AI を「慎重に使ってよい」とする。AAAI-27 の締め切りは 2026-12-01 の時点で過ぎている |
| **IJCAI**（`ijcai/`） | IJCAI 2024・2025・2026 の Distinguished Paper 9 本すべてと、Main Track の採択論文 51 本の本文、うち 35 本を精読。Oral・Spotlight の区分が無く、最高評価は毎年 3 本の Distinguished Paper だけなので、統計は採択論文の標準を表す。**IJCAI の生成 AI ポリシーにより、著者が自分で書いた英文の推敲と点検だけを行い、本文は書かない**（SKILL.md の 0 節） |

## NLP 系

| 学会 | 元になった論文と注意 |
| --- | --- |
| **ACL**（`acl/`） | ACL 2025・2026 の受賞論文 68 本（Best / Outstanding / Resource / Theme / Social Impact）の本文、うち 40 本を精読、long paper 3,824 本の要旨。ACL Anthology は Oral を記録しないので、最高評価 = 受賞とした |
| **EMNLP**（`emnlp/`） | EMNLP 2025・2026 の受賞論文 60 本（Best・Outstanding・特別賞をすべてと SAC Highlight の一部）の本文、うち 40 本を精読、main の巻の 4,513 本の要旨。ACL と同じく ACL Rolling Review を通る |
| **NAACL**（`naacl/`） | NAACL 2024・2025 の本会議の受賞論文 35 本すべて（Best・Outstanding・Theme・Social Impact・Resource・SAC）の本文と精読、long・short 1,280 本の要旨とタイトル。NAACL は 2026 年の回が無く、次は 2027 年。ACL と同じく ACL Rolling Review を通る |
| **EACL**（`eacl/`） | EACL 2023・2024・2026 の本会議の受賞論文 29 本すべて（Best・Outstanding・Resource・Low-Resource・Social Impact・Evaluation and Model Insight・Non-Publicized）の本文と精読、long・short 947 本の要旨。EACL は毎年ではなく、2025 年の回は無い。次は 2027 年（アテネ）で、その締め切りは 2026-12-01 の時点で過ぎている。ACL と同じく ACL Rolling Review を通る |

## その他の学会

未作成。`references/adding_a_venue.md` の手順で作る。
