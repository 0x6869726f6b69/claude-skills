# findings.json の形式と書き方

チェックの結果は `<ws>/findings.json` に書く。`ecr.py verify` で検査し、`ecr.py report` で `report.md` にする。

## 形式

```json
{
  "draft": "paper/main.tex",
  "summary": "総評。日本語で3〜5文。全体の傾向、最も直すべき点（上位3つ）、良い点があれば1つ。",
  "skipped_rules": ["A10（日本語の原稿のため）"],
  "checks": [
    {"rule": "B1", "status": "fail", "note": "提案の紹介が3文に分かれ、達成することが書かれていない（F002）"},
    {"rule": "B2", "status": "fail", "note": "主結果の文に比較対象との差が無い（F004）"},
    {"rule": "B3", "status": "warn", "note": "..."},
    {"rule": "B4", "status": "na",   "note": "研究課題（Q1 など）を立てていない"},
    {"rule": "B5", "status": "pass", "note": "..."},
    {"rule": "B6", "status": "fail", "note": "..."},
    {"rule": "B7", "status": "warn", "note": "..."}
  ],
  "claims": [
    {"location": "main.tex:45", "claim": "GateKV consistently outperforms the baselines.",
     "evidence": "measured", "source": "Table 1（LongBench のみ）", "verb": "consistently outperforms",
     "verdict": "too_strong"}
  ],
  "findings": [
    {
      "id": "F001",
      "rule": "A10",
      "also": ["A14"],
      "severity": "must",
      "section": "Introduction",
      "location": "sections/intro.tex:9",
      "original": "They utilize attention scores to rank tokens; tokens with low scores are dropped.",
      "problem": "セミコロンで2つの文をつないでいる。utilize は use で足りる。",
      "suggestion": "They use attention scores to rank tokens. The method then drops the tokens with low scores.",
      "fix_type": "rewrite",
      "note": ""
    }
  ]
}
```

| フィールド | 必須 | 内容 |
|---|---|---|
| `summary` | ○ | 総評（日本語） |
| `skipped_rules` | | 適用しなかったルールと理由 |
| `checks` | ○ | B1–B7 の7件すべて。`status` は `pass`（適合）/ `fail`（違反）/ `warn`（要改善）/ `na`（該当なし）。`note` に根拠と関係する指摘の id |
| `claims` | 主張がある論文では ○ | 主張の台帳（rules.md の最後）。`evidence` は `measured` / `replicated` / `interpretation` / `theory` / `untested` / `none`、`verdict` は `ok` / `too_strong` / `too_weak` / `missing_scope` / `missing_conditions` / `no_evidence` |
| `findings[].id` | ○ | `F001` から連番 |
| `findings[].rule` | ○ | 主なルール（A1–A20、B1–B7） |
| `findings[].also` | | 同じ修正案で一緒に直るほかのルール |
| `findings[].severity` | ○ | `must`（必須）/ `should`（推奨）/ `query`（確認） |
| `findings[].section` | ○ | 節の名前（scan.md の表記） |
| `findings[].location` | ○ | `file:line`（LaTeX・Markdown・テキスト）、`p.N`（PDF）、`¶N`（Word） |
| `findings[].original` | rewrite では ○ | 原稿から**逐語で**写した文（下の「original の写し方」） |
| `findings[].problem` | ○ | 何がどのルールに反するか（日本語、1〜2文） |
| `findings[].suggestion` | ○ | `rewrite`：original をそのまま置き換えられる修正文。`advice`：何をどうするかの指示（日本語） |
| `findings[].fix_type` | ○ | `rewrite` / `advice` |
| `findings[].note` | | 数値の出典（「Table 1 より」）、著者に確かめたいことなど |
| `findings[].apply` | | `false` にすると `apply` で反映しない（複数案を示すときなど） |

## original の写し方

- **原稿のソースの表記のまま**写す。LaTeX なら `\method`、`~\cite{...}`、`$...$` も含めて写す（`plain.txt` や `scan.md` の `[MATH]` `[CITE]` は抽出用の表記なので使わない）。PDF・Word は `plain.txt` の表記で写す。
- 範囲は**直す文全体**（1文、または一緒に直す2〜3文）。部分だけ写すと、置き換えたときに前後の文とつながらなくなる。
- 原稿の中で**一意**になるようにする。同じ文が2回あるなら、前後の語を含めて範囲を広げる。
- 改行・空白の違いは `verify` と `apply` が吸収するので、行をまたいでもよい。
- 1つの文に複数のルールの違反があるときは、**1件の指摘**にまとめ、主なルールを `rule`、残りを `also` に入れる（同じ文に `rewrite` の指摘を重ねると `apply` で後の指摘が当たらなくなる）。
- 例外：同じ文に「直せる違反」と「著者に確かめること」が両方あるときは、2件に分ける。直せる方を `rewrite`（`must` / `should`）にし、確かめる方を `query` の `advice`（`original` は空でよい。`location` は同じ）にする。1件の `query` にまとめると、`apply` が直せる方まで反映しなくなる。

## suggestion の書き方（rewrite）

1. **意味を変えない**。著者の主張・数値・用語・引用を保つ。主張を弱める・強める修正は A15–A20 の判定に基づくときだけ行う。
2. **数値を作らない**。修正案に入れる数値は、original にあるか、原稿の別の場所（本文・表）にあるものだけ。別の場所から取ったら `note` に出典を書く。無い値は `[TODO: difference from the strongest baseline]` のように残し、`severity` を `query` にするか、`note` で著者に頼む（`verify` は原稿に無い数値を ERROR にする）。
   - **原稿の数値からの計算**（B2 の「比較対象との差」、比、相対的な改善率）は使ってよい。ただし `note` に計算を `41.2 - 40.1 = 1.1`、`16.0 / 3.9 = 4.1`、`(41.2 - 40.1) / 40.1 = 2.7%` の形で書く。`verify` が、使った数値が原稿にあるか・結果が丸めの範囲で合うかを確かめる（合わなければ ERROR）。
3. **引用・参照を落とさない**。`\cite{}`、`\ref{}`、`[12]` は修正案にも残す。
4. 原稿と**同じ形式**で書く（LaTeX なら LaTeX のまま。マクロ `\method` もそのまま使う）。
   - **LaTeX の原稿の TODO は英語で書く**（`[TODO: cite H2O]`）。日本語は pdflatex で通らない。原稿に `\TODO{}` や `\todo{}` のマクロが定義されていれば、それを使う。
5. **修正案自体がルールに従う**：セミコロン・コロンを使わない、短縮形を使わない、1文40語以内、提案は we、接続語で関係を示す。`verify` が修正案のセミコロン・コロン・長さも検査する。
6. 手法名・術語は原稿の表記に合わせる。英語は米英の綴りを原稿の多数派に合わせる。
7. 1つに決められないときは、最も無難な案を `suggestion` に書き、別案を `note` に書く。

## rewrite と advice の使い分け

- **原稿の文を置き換えれば済むものは `rewrite`**。`must` の違反は、できるだけ `rewrite` で直せる形にする（`advice` は `apply` で反映されない）。
- 文の置き換えで表せないもの（図表の環境の移動、節の新設、段落の順番の入れ替え）だけを `advice` にし、日本語で具体的に書く。
  - 例（B7）：「Table 1（主結果）と Figure 1（速度）が p.2 に上下に並び、続きに見える。Figure 1 を `[t]` で Efficiency の節の先頭に置くか、`\FloatBarrier` で 3.1 節と 3.2 節を区切る。」
  - `advice` でも、具体的な英文の案を示せる部分は `note` に書いてよい。

## 情報を移す（削る文の中身を別の場所に残す）

B3（Abstract から二次的な数値を外す）や B5（Contributions から限界を外す）では、外す情報が原稿の他の場所に無いことがある。そのまま削ると論文から消える。`verify` は、修正案から消える数値が原稿の他の場所に無いと WARN を出す。

- 移す先の文があれば、**削る指摘**（例：B5 の項目から限界を外す `rewrite`）と、**移す先の指摘**（例：Conclusion の文に限界の1文を足す `rewrite`。`note` に「F015 から移した」）の2件にする。
- 移す先の節が無ければ（Limitations の節が無い、など）、削る指摘の `note` に移す先の案を英文で書き、節の新設を `advice` で別に立てる。
- 本文に入れるべき結果（Abstract にしか無い数値）は、`query` で著者に頼む（「RULER の結果を Experiments に表と本文で足してください」）。勝手に本文の段落を作らない。

例（B5）：
- `rewrite`：`\item Although \method currently only supports decoder-only models, it reduces memory by 4.1$\times$.` → `\item \method reduces the KV-cache memory by 4.1$\times$ on LongBench.`（`note`：限界の部分は F030 で Conclusion に移した）
- `rewrite`（F030、A19 など）：Conclusion の文に `\method currently supports only decoder-only models.` を加える。

## problem の書き方

- 日本語で、**何が**（どの語・どの構造が）**なぜ**（どのルールのどの判定に当たるか）を1〜2文で。
- ルールの番号と名前は `report` が付けるので、problem には繰り返さなくてよい。
- 主張の強さ（A15–A20）では、証拠の種類と場所を必ず書く：「Table 1 の LongBench 1つだけの結果（measured）に consistently を使っている。評価の範囲が1条件なので A16 に反する。」

## 優先順位と量

- 指摘は網羅する。ただし `should` の語の置き換え（A5、A12）が同じ語で何度も出るときは、最初の1件に「同じ置き換えが原稿全体で N か所（行番号）」と `note` に書き、残りは省いてよい。
- `must` → `query` → `should` の順に重要。総評ではまず `must` の傾向を書く。
