#!/usr/bin/env python3
"""early-check-review の補助スクリプト（標準ライブラリのみ。PDF は PyMuPDF があれば使う）。

  python ecr.py scan    <draft> --ws <dir>                 機械的な候補の抽出 → scan.md / scan.json / plain.txt
  python ecr.py verify  <findings.json> --draft <draft>    引用の実在・数値と引用キーの保持・修正案自体のルール違反を検査
  python ecr.py report  <findings.json> --draft <draft> -o report.md [--scan scan.json]
  python ecr.py apply   <findings.json> --draft <draft> --out-dir <dir> [--include-query]
  python ecr.py render  <pdf> --pages 3,5 -o <dir>         PDF のページを PNG にする（図表の確認用）

対応する原稿：.tex（\\input / \\include をたどる）、.md、.txt、.docx、.pdf
"""
import argparse
import bisect
import datetime
import difflib
import json
import os
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

VERSION = "1.0"

RULES = {
    "A1": "トピックセンテンスと TEEL・1文1メッセージ",
    "A2": "主語と述語を近づける",
    "A3": "重要な動作は動詞で",
    "A4": "伝えたい情報を文末に",
    "A5": "単純な語を選ぶ",
    "A6": "提案は we で書く",
    "A7": "接続語で関係を示す",
    "A8": "利点 → しかし問題",
    "A9": "Method は目的 → 解決策 → 詳細",
    "A10": "セミコロンを使わない",
    "A11": "コロンを使わない",
    "A12": "口語的な表現を避ける",
    "A13": "並列構造と主述関係",
    "A14": "長い文を短く",
    "A15": "確かめた事実は明確に",
    "A16": "再現した結果は範囲を書いて",
    "A17": "解釈は suggest / indicate",
    "A18": "証明は成立条件を書いて",
    "A19": "未検証は may / might",
    "A20": "断定しすぎ・過度な一般化",
    "B1": "Abstract：提案を1文で",
    "B2": "Abstract：主結果を1文で",
    "B3": "Abstract：中心の主張に絞る",
    "B4": "Introduction：研究課題と図表・節の対応",
    "B5": "Contributions：できるようになったことだけ",
    "B6": "表の手法名の直後に引用",
    "B7": "図表を実験ごとにまとめる",
}
SEVERITIES = {"must": "必須", "should": "推奨", "query": "確認"}
STATUS = {"pass": "✅ 適合", "fail": "❌ 違反", "warn": "⚠️ 要改善", "na": "— 該当なし"}

# --------------------------------------------------------------------------- 共通

SEP = "\x01"      # 段落の区切り
ITEM = "\x04"     # リスト項目の先頭
HEAD = "\x05"     # 見出し  \x05<level>|<title>\x05
CAP = "\x06"      # キャプション  \x06<float id>\x06
FOOT = "\x07"     # 脚注


def read_text(path):
    data = Path(path).read_bytes()
    for enc in ("utf-8-sig", "utf-8", "cp932", "latin-1"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def nl(s):
    return "\n" * s.count("\n")


FILL = "\x02"  # 置き換えた範囲の改行の前に置き、空行（段落の区切り）を作らないようにする


def nlf(s):
    """文中の置き換え用：改行があるときだけ、空行を作らない形で改行の数を保つ。"""
    k = s.count("\n")
    return FILL + ("\n" + FILL) * k if k else ""


def nlb(s):
    """環境（図表・数式など）の置き換え用：1行の環境でも前後の行をつなげたままにする。"""
    return FILL + ("\n" + FILL) * s.count("\n")


def is_japanese(text):
    cjk = len(re.findall(r"[\u3040-\u30ff\u4e00-\u9fff]", text))
    letters = len(re.findall(r"[A-Za-z]", text))
    return cjk > 0.3 * max(1, cjk + letters)


ABBREV = re.compile(
    r"\b(?:e\.g|i\.e|et al|etc|vs|cf|Figs?|Eqs?|Secs?|Tabs?|Nos?|approx|resp|Refs?|Thm|Def|Prop|Lem|Cor|Alg|App|Ch|Vol|pp|ca|w\.r\.t|a\.k\.a)\.",
    re.I)
INITIAL = re.compile(r"\b[A-Z]\.(?=\s?[A-Z][a-z])")
SENT_BOUND_EN = re.compile(r"(?<=[.!?])[\"')\]”’]?\s+(?=[\[(\"'“‘]?[A-Z0-9\\])")
SENT_BOUND_JA = re.compile(r"(?<=[。！？])\s*")


def protect(text):
    def rep(m):
        return m.group(0).replace(".", "\u2024")
    text = ABBREV.sub(rep, text)
    text = INITIAL.sub(rep, text)
    return text


def split_sentences(text, lang="en"):
    """(start, end, sentence) を返す。start/end は text の中の位置。"""
    if lang == "ja":
        prot, bound = text, SENT_BOUND_JA
    else:
        prot, bound = protect(text), SENT_BOUND_EN
    out, start = [], 0
    for m in bound.finditer(prot):
        if m.start() <= start:
            continue
        out.append((start, m.start()))
        start = m.end()
    out.append((start, len(text)))
    res = []
    for s, e in out:
        seg = text[s:e]
        if seg.strip():
            lead = len(seg) - len(seg.lstrip())
            res.append((s + lead, e, re.sub(r"\s+", " ", seg.strip())))
    return res


WORD = re.compile(r"[A-Za-z][A-Za-z'’\-]*|\d+(?:[.,]\d+)*%?")


def count_words(sentence):
    s = sentence.replace("[CITE]", " ")
    return len(WORD.findall(s))


def norm_ws(s):
    return re.sub(r"\s+", " ", s).strip()


LIGATURES = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl", "\u00ad": ""}


def fix_ligatures(s):
    for k, v in LIGATURES.items():
        s = s.replace(k, v)
    return s


# --------------------------------------------------------------------------- LaTeX

INPUT_RE = re.compile(r"\\(?:input|include|subfile)\s*\{([^}]+)\}")
COMMENT_RE = re.compile(r"(?<!\\)%.*$")

SKIP_ENVS = ("equation|align|gather|multline|eqnarray|displaymath|math|flalign|alignat|split|"
             "verbatim|lstlisting|minted|algorithm|algorithmic|algorithm2e|algorithmicx|tikzpicture|"
             "thebibliography|filecontents|comment|lemma|theorem|proof|proposition|corollary|definition|"
             "assumption|remark|example")
# 定理系の環境は中身が数式中心なので本文の文のチェックから外す（主張の強さは台帳で見る）
FLOAT_ENVS = "figure|table|wrapfigure|wraptable|sidewaysfigure|sidewaystable|SCfigure|SCtable"
SECTION_LEVEL = {"part": 1, "chapter": 1, "section": 1, "subsection": 2, "subsubsection": 3,
                 "paragraph": 4, "subparagraph": 4}


def strip_comment(line):
    return COMMENT_RE.sub("", line)


def flatten_tex(path, base, seen, out_lines, out_locs, files):
    path = Path(path).resolve()
    files.append(path)
    text = read_text(path)
    try:
        rel = os.path.relpath(path, base)
    except ValueError:
        rel = str(path)
    rel = rel.replace("\\", "/")
    for i, line in enumerate(text.splitlines(), 1):
        stripped = strip_comment(line)
        pos = 0
        for m in INPUT_RE.finditer(stripped):
            out_lines.append(stripped[pos:m.start()])
            out_locs.append(f"{rel}:{i}")
            name = m.group(1).strip()
            cand = [Path(path).parent / name, base / name]
            sub = None
            for c in cand:
                for cc in (c, c.with_name(c.name + ".tex")):
                    if cc.is_file():
                        sub = cc.resolve()
                        break
                if sub:
                    break
            if sub and sub not in seen:
                seen.add(sub)
                flatten_tex(sub, base, seen, out_lines, out_locs, files)
            pos = m.end()
        out_lines.append(stripped[pos:])
        out_locs.append(f"{rel}:{i}")


def find_group(s, i, open_c="{", close_c="}"):
    """s[i] が開き括弧のとき、対応する閉じ括弧の位置を返す。"""
    depth, j = 0, i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == open_c:
            depth += 1
        elif c == close_c:
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


def replace_cmd(text, names, handler, nargs=1):
    """\\name*[opt]{arg}... を handler(name, opt, args, start) の戻り値で置き換える（改行の数は保つ）。"""
    pat = re.compile(r"\\(" + names + r")(\*?)(?![A-Za-z@])")
    out, pos = [], 0
    while True:
        m = pat.search(text, pos)
        if not m:
            break
        j = m.end()
        while j < len(text) and text[j] in " \t":
            j += 1
        opt = None
        if j < len(text) and text[j] == "[":
            k = find_group(text, j, "[", "]")
            if k < 0:
                pos = m.end()
                continue
            opt = text[j + 1:k]
            j = k + 1
        args, ok = [], True
        for _ in range(nargs):
            while j < len(text) and text[j] in " \t\n":
                j += 1
            if j < len(text) and text[j] == "{":
                k = find_group(text, j)
                if k < 0:
                    ok = False
                    break
                args.append(text[j + 1:k])
                j = k + 1
            else:
                ok = False
                break
        if not ok:
            out.append(text[pos:m.end()])
            pos = m.end()
            continue
        span = text[m.start():j]
        rep = handler(m.group(1), opt, args, m.start())
        out.append(text[pos:m.start()])
        out.append(rep + nlf(span) if rep.count("\n") == 0 else rep)
        pos = j
    out.append(text[pos:])
    return "".join(out)


def collect_macros(text):
    """引数なしの \\newcommand / \\def を集める（\\method → 手法名 など）。"""
    macros = {}
    for m in re.finditer(r"\\(?:re)?newcommand\*?\s*\{?\\([A-Za-z@]+)\}?\s*(\[\d\])?\s*\{", text):
        if m.group(2):
            continue
        k = find_group(text, m.end() - 1)
        if k > 0:
            macros[m.group(1)] = text[m.end():k]
    for m in re.finditer(r"\\def\s*\\([A-Za-z@]+)\s*\{", text):
        k = find_group(text, m.end() - 1)
        if k > 0:
            macros.setdefault(m.group(1), text[m.end():k])
    builtin = {"eg": "e.g.", "ie": "i.e.", "etal": "et al.", "wrt": "w.r.t.", "vs": "vs.", "cf": "cf.",
               "etc": "etc.", "Eg": "E.g.", "Ie": "I.e.", "aka": "a.k.a.", "iid": "i.i.d."}
    for k, v in builtin.items():
        macros.setdefault(k, v)
    # 数式用・書式用のマクロは展開しない（中身が \mathbf{...} などのもの）
    return {k: v.replace("\\xspace", "") for k, v in macros.items()
            if len(v) < 80 and "#" not in v and not re.search(r"\\(math|operatorname|boldsymbol|mathcal|mathbb|bm|color|textcolor|ensuremath|hat|tilde|bar)", v)
            and not re.match(r"^(begin|end|item|section|label|cite|ref)$", k)}


def detex_inline(s, macros=None):
    if macros:
        for _ in range(2):
            names = sorted(macros, key=len, reverse=True)
            if not names:
                break
            pat = re.compile(r"\\(" + "|".join(map(re.escape, names)) + r")(?![A-Za-z@])(\{\})?")
            s = pat.sub(lambda m: macros[m.group(1)], s)
    s = re.sub(r"\\[,;:!> ]", " ", s)
    s = re.sub(r"\$\$.*?\$\$", lambda m: " [EQ] " + nlf(m.group(0)), s, flags=re.S)
    s = re.sub(r"\\\[.*?\\\]", lambda m: " [EQ] " + nlf(m.group(0)), s, flags=re.S)
    s = re.sub(r"(?<!\\)\$(?:\\.|[^$\\])+\$", lambda m: "[MATH]" + nlf(m.group(0)), s)
    s = re.sub(r"\\\(.*?\\\)", lambda m: "[MATH]" + nlf(m.group(0)), s, flags=re.S)
    s = re.sub(r"\\(?:[A-Za-z]*cite[A-Za-z]*|citep?|citet|citealp|citeauthor|citeyear)\*?\s*(?:\[[^\]]*\]\s*){0,2}\{[^}]*\}",
               lambda m: "[CITE]" + nlf(m.group(0)), s)
    s = re.sub(r"\\(?:ref|cref|Cref|autoref|eqref|pageref|vref|nameref|subref|Autoref|cpageref)\*?\{[^}]*\}", "[REF]", s)
    s = re.sub(r"\\url\{[^}]*\}", "[URL]", s)
    s = re.sub(r"\\href\{[^}]*\}", "", s)
    s = replace_cmd(s, "label|vspace|hspace|includegraphics|bibliographystyle|bibliography|addbibresource|setlength|"
                       "addtolength|setcounter|thispagestyle|pagestyle|todo|TODO|fixme|FIXME|color|definecolor|"
                       "title|author|date|affiliation|institute|thanks|email|address|icmlauthor|icmlaffiliation|"
                       "icmlcorrespondingauthor|icmlkeywords|keywords|newcommand|renewcommand|usepackage|"
                       "documentclass|newtheorem|DeclareMathOperator|captionsetup|resizebox|scalebox|textcolor",
                    lambda *a: "", nargs=1)
    s = s.replace("~", " ").replace("\\%", "%").replace("\\&", "&").replace("\\_", "_").replace("\\#", "#")
    s = s.replace("\\\\", " ").replace("``", '"').replace("''", '"').replace("---", "—").replace("--", "–")
    s = re.sub(r"\\[A-Za-z@]+\*?(?:\[[^\]\n]*\])?", "", s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"[ \t]+", " ", s)
    return s


def load_tex(path):
    path = Path(path).resolve()
    base = path.parent
    lines, locs, files = [], [], []
    flatten_tex(path, base, {path}, lines, locs, files)
    text = "\n".join(lines)
    raw_all = "\n".join(read_text(f) for f in files)
    macros = collect_macros(raw_all)

    def line_of(offset, t):
        return t.count("\n", 0, offset)

    # 本文の範囲
    b = re.search(r"\\begin\{document\}", text)
    if b:
        text = nl(text[:b.end()]) + text[b.end():]
    e = re.search(r"\\end\{document\}", text)
    if e:
        text = text[:e.start()] + nl(text[e.start():])

    floats, tables = [], []

    # 図表（float）を取り出す
    fpat = re.compile(r"\\begin\{(" + FLOAT_ENVS + r")(\*?)\}")
    out, pos = [], 0
    while True:
        m = fpat.search(text, pos)
        if not m:
            break
        env = m.group(1) + m.group(2)
        endm = re.compile(r"\\end\{" + re.escape(env) + r"\}").search(text, m.end())
        if not endm:
            break
        body = text[m.end():endm.start()]
        li = line_of(m.start(), text)
        place = re.match(r"\s*\[([^\]]*)\]", body)
        labels = re.findall(r"\\label\{([^}]+)\}", body)
        caps, cap_pos = [], []
        replace_cmd(body, "caption|subcaption", lambda n, o, a, st: caps.append(a[0]) or cap_pos.append(st) or "", nargs=1)
        kind = "table" if env.startswith(("table", "wraptable", "sidewaystable", "SCtable")) else "figure"
        fid = f"{kind}:{labels[0] if labels else len(floats) + 1}"
        cap_text = norm_ws(detex_inline(" ".join(caps), macros)) if caps else ""
        cap_line = li + body.count("\n", 0, cap_pos[-1]) if cap_pos else li  # 主キャプション（最後の \caption）の行
        floats.append({"id": fid, "kind": kind, "env": env, "labels": labels, "caption": cap_text, "pending": bool(cap_text),
                       "line": li, "loc": locs[li] if li < len(locs) else "", "placement": place.group(1) if place else "",
                       "cap_loc": locs[min(cap_line, len(locs) - 1)] if locs else ""})
        for t in re.finditer(r"\\begin\{(tabular[x*]?|tabularx|longtable|tblr)\}", body):
            tend = re.search(r"\\end\{" + re.escape(t.group(1)) + r"\}", body[t.end():])
            if tend:
                tbody = body[t.end():t.end() + tend.start()]
                tables.append(parse_tex_table(tbody, fid, li + body.count("\n", 0, t.start()), locs, macros))
        span = text[m.start():endm.end()]
        repl = nlb(span)
        out.append(text[pos:m.start()])
        out.append(repl)
        pos = endm.end()
    out.append(text[pos:])
    text = "".join(out)

    # 本文の参照（\ref）を記録（図表の最初の参照の場所を決めるため）
    refs = []
    for m in re.finditer(r"\\(?:ref|cref|Cref|autoref|subref|Autoref|vref)\*?\{([^}]+)\}", text):
        for lab in m.group(1).split(","):
            refs.append({"label": lab.strip(), "line": line_of(m.start(), text)})

    # 数式・コード・文献などの環境を外す
    text = re.sub(r"\\begin\{(" + SKIP_ENVS + r")(\*?)\}.*?\\end\{\1\2\}",
                  lambda m: (" [EQ] " if m.group(1) not in ("thebibliography", "filecontents", "comment") else "") + nlb(m.group(0)),
                  text, flags=re.S)
    # 表の外の tabular
    text = re.sub(r"\\begin\{(tabular[x*]?)\}.*?\\end\{\1\}", lambda m: nlb(m.group(0)), text, flags=re.S)

    # 脚注
    foots = []

    def foot(n, o, a, st):
        foots.append((st, a[0]))
        return ""
    text = replace_cmd(text, "footnote", foot)
    # 脚注は位置を保ったまま、別の段落として本文の後に回す
    foot_items = [(line_of(st, text), norm_ws(detex_inline(a, macros))) for st, a in foots]

    # 見出し
    def head(n, o, a, st):
        return SEP + HEAD + f"{SECTION_LEVEL[n]}|{norm_ws(detex_inline(a[0], macros))}" + HEAD + SEP
    text = replace_cmd(text, "|".join(SECTION_LEVEL), head)
    text = re.sub(r"\\appendix\b", SEP + HEAD + "1|Appendix" + HEAD + SEP, text)
    text = re.sub(r"\\begin\{abstract\}", SEP + HEAD + "1|Abstract" + HEAD + SEP, text)
    text = re.sub(r"\\end\{abstract\}", SEP + HEAD + "1|(front matter)" + HEAD + SEP, text)
    # リスト
    text = re.sub(r"\\(?:begin|end)\{(?:itemize|enumerate|description|compactitem|compactenum|inparaenum|enumerate\*|itemize\*)\}(?:\[[^\]]*\])?",
                  SEP, text)
    text = re.sub(r"\\item\s*\[([^\]]*)\]", lambda m: SEP + ITEM + m.group(1) + " ", text)
    text = re.sub(r"\\item\b", SEP + ITEM, text)
    text = re.sub(r"\\(?:begin|end)\{[^}]*\}(?:\[[^\]]*\])?", "", text)
    text = detex_inline(text, macros)

    raw = {str(f): read_text(f) for f in files}
    return {"format": "tex", "body": text, "locs": locs, "floats": floats, "tables": tables, "refs": refs,
            "footnotes": foot_items, "raw": raw, "files": [str(f) for f in files], "base": str(base),
            "macros": macros}


def parse_tex_table(tbody, fid, line, locs, macros):
    rows = []
    cur_line = line
    for chunk in re.split(r"\\\\", tbody):
        ln = cur_line
        cur_line += chunk.count("\n")
        c = re.sub(r"\\(?:hline|toprule|midrule|bottomrule|cline\{[^}]*\}|cmidrule(?:\([^)]*\))?\{[^}]*\}|rowcolor(?:\[[^\]]*\])?\{[^}]*\}|addlinespace(?:\[[^\]]*\])?)", "", chunk)
        if not c.strip():
            continue
        cells_raw = re.split(r"(?<!\\)&", c)
        cells = [norm_ws(detex_inline(x, macros)) for x in cells_raw]
        has_cite = [bool(re.search(r"\\[A-Za-z]*cite", x)) for x in cells_raw]
        first_line = ln + c[:len(c) - len(c.lstrip())].count("\n")  # \midrule などを除いた後の最初の行
        rows.append({"cells": cells, "cite": has_cite, "loc": locs[min(first_line, len(locs) - 1)] if locs else ""})
    return {"float": fid, "rows": rows}


# --------------------------------------------------------------------------- Markdown / テキスト

MD_HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
LIST_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
CAPTION_RE = re.compile(r"^\W{0,3}(Figure|Fig\.|Table|Tab\.|図|表)\s*(\d+)\s*[.:：|]", re.I)
HEADING_WORDS = r"(Abstract|Introduction|Related Work|Background|Preliminar(?:y|ies)|Problem (?:Setting|Formulation|Statement)|Methods?|Methodology|Approach|Proposed Method|Our Method|Model|Framework|Experiments?|Experimental (?:Setup|Settings|Results)|Results?|Evaluation|Analysis|Discussion|Ablation Stud(?:y|ies)|Conclusions?|Limitations?|Broader Impacts?|Ethics Statement|Acknowledge?ments?|References|Appendix|Supplementary Material|Contributions)"


def md_inline(s):
    s = re.sub(r"`[^`]*`", "[CODE]", s)
    s = re.sub(r"\$\$.*?\$\$", "[EQ]", s)
    s = re.sub(r"(?<!\\)\$(?:\\.|[^$\\])+\$", "[MATH]", s)
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    s = re.sub(r"\[([^\]]+)\]\((?:https?://|#|\.?/)[^)]*\)", r"\1", s)
    s = re.sub(r"https?://\S+", "[URL]", s)
    s = re.sub(r"(\*\*|__)(.+?)\1", r"\2", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", s)
    return s


def md_heading_level(title, md_level, base):
    """Markdown の見出しの階層を、番号（3.2 → 2）か節の名前（Introduction → 1）で決める。どちらも無ければ # の数を base で補正する。"""
    num = re.match(r"^(\d+(?:\.\d+)*)\.?\s+\S", title)
    if num:
        return min(num.group(1).count(".") + 1, 3)
    if re.fullmatch(HEADING_WORDS + r"\.?", title, re.I):
        return 1
    return max(1, min(md_level - base + 1, 3))


def load_md_or_txt(path, is_md):
    path = Path(path).resolve()
    raw = read_text(path)
    lines = raw.splitlines()
    md_base = 1
    if is_md:
        known = [len(m.group(1)) for m in (MD_HEAD.match(x) for x in lines) if m and (
            re.match(r"^\d+\.?\s", m.group(2).strip()) or re.fullmatch(HEADING_WORDS + r"\.?", m.group(2).strip(), re.I))]
        heads = [len(m.group(1)) for m in (MD_HEAD.match(x) for x in lines) if m]
        md_base = min(known) if known else (min(heads) if heads else 1)
    rel = path.name
    locs = [f"{rel}:{i}" for i in range(1, len(lines) + 1)]
    out, tables, cur_table, in_code, in_math = [], [], None, False, False
    for i, line in enumerate(lines):
        st = line.strip()
        if st.startswith("```") or st.startswith("~~~"):
            in_code = not in_code
            out.append("")
            continue
        if in_code:
            out.append("")
            continue
        if st == "$$":
            in_math = not in_math
            out.append(" [EQ] " if in_math else "")
            continue
        if in_math:
            out.append("")
            continue
        if st.startswith("|"):
            cells = [norm_ws(md_inline(c)) for c in st.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c):
                out.append("")
                continue
            if cur_table is None:
                cur_table = {"float": f"table:{len(tables) + 1}", "rows": []}
                tables.append(cur_table)
            cur_table["rows"].append({"cells": cells, "cite": [bool(re.search(r"\[[\d,\s–-]+\]|\[@|\(\w[^)]*\d{4}\w?\)", c)) for c in cells], "loc": locs[i]})
            out.append("")
            continue
        cur_table = None
        m = MD_HEAD.match(line) if is_md else None
        if m:
            title = md_inline(m.group(2)).strip()
            out.append(SEP + HEAD + f"{md_heading_level(title, len(m.group(1)), md_base)}|{title}" + HEAD + SEP)
            continue
        if not is_md and st and len(st.split()) <= 10 and not st.endswith((".", ",", ";")) and (
                re.match(r"^(\d+(\.\d+)*\.?|[IVX]+\.)\s+[A-Z]", st) or re.fullmatch(HEADING_WORDS + r"\.?", st, re.I)):
            lvl = st.split()[0].rstrip(".").count(".") + 1 if re.match(r"^\d", st) else 1
            out.append(SEP + HEAD + f"{min(lvl, 3)}|{st}" + HEAD + SEP)
            continue
        if LIST_RE.match(line):
            out.append(SEP + ITEM + md_inline(LIST_RE.sub("", line)))
            continue
        if CAPTION_RE.match(st) and (i == 0 or not lines[i - 1].strip()):
            out.append(SEP + CAP + "inline" + CAP + md_inline(st))
            continue
        out.append(md_inline(line) if is_md else line)
    body = "\n".join(out)
    return {"format": "md" if is_md else "txt", "body": body, "locs": locs, "floats": [], "tables": tables,
            "refs": [], "footnotes": [], "raw": {str(path): raw}, "files": [str(path)], "base": str(path.parent),
            "macros": {}}


# --------------------------------------------------------------------------- docx

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def load_docx(path):
    path = Path(path).resolve()
    style_names = {}
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
        if "word/styles.xml" in z.namelist():
            for st in ET.fromstring(z.read("word/styles.xml")).iter(W + "style"):
                nm = st.find(W + "name")
                if nm is not None:
                    style_names[st.get(W + "styleId")] = nm.get(W + "val") or ""
    body = root.find(W + "body")
    lines, locs, tables = [], [], []
    plain_parts = []
    pno = 0

    def ptext(p):
        parts = []
        for el in p.iter():
            if el.tag == W + "t" and el.text:
                parts.append(el.text)
            elif el.tag in (W + "tab", W + "br"):
                parts.append(" ")
        return "".join(parts)

    for child in body:
        if child.tag == W + "p":
            pno += 1
            t = ptext(child)
            plain_parts.append(t)
            style = child.find(f"{W}pPr/{W}pStyle")
            sval = style.get(W + "val") if style is not None else ""
            sval = style_names.get(sval, sval) or ""
            numpr = child.find(f"{W}pPr/{W}numPr")
            loc = f"¶{pno}"
            if not t.strip():
                continue
            if re.match(r"(?i)(heading|title|見出し)\s*(\d?)", sval or ""):
                lv = re.search(r"\d", sval or "")
                lines.append(SEP + HEAD + f"{int(lv.group(0)) if lv else 1}|{norm_ws(t)}" + HEAD + SEP)
            elif (sval or "").lower().startswith("caption") or CAPTION_RE.match(t.strip()):
                lines.append(SEP + CAP + "inline" + CAP + t)
            elif numpr is not None or (sval or "").lower().startswith("list"):
                lines.append(SEP + ITEM + t)
            elif len(t.split()) <= 10 and re.fullmatch(r"(\d+(\.\d+)*\.?\s+)?" + HEADING_WORDS + r"\.?", t.strip(), re.I):
                lines.append(SEP + HEAD + f"1|{norm_ws(t)}" + HEAD + SEP)
            else:
                lines.append(t)
            locs.append(loc)
            lines.append("")
            locs.append(loc)
        elif child.tag == W + "tbl":
            tid = f"table:{len(tables) + 1}"
            rows = []
            for tr in child.iter(W + "tr"):
                cells = [norm_ws("".join(x.text or "" for x in tc.iter(W + "t"))) for tc in tr.iter(W + "tc")]
                plain_parts.append(" ".join(cells))
                rows.append({"cells": cells, "cite": [bool(re.search(r"\[[\d,\s–-]+\]|\(\w[^)]*\d{4}\w?\)", c)) for c in cells],
                             "loc": f"表{len(tables) + 1}"})
            tables.append({"float": tid, "rows": rows})
    return {"format": "docx", "body": "\n".join(lines), "locs": locs, "floats": [], "tables": tables, "refs": [],
            "footnotes": [], "raw": {str(path): "\n".join(plain_parts)}, "files": [str(path)],
            "base": str(path.parent), "macros": {}}


# --------------------------------------------------------------------------- PDF

# 箇条書きの記号（pdflatex の \bullet は \x88 などの制御文字として取り出されることがある）
BULLET = r"^(?:[\x80-\x9f-•◦▪●■–∙·]|\(\w{1,4}\)|\d{1,2}\.)\s+(?=\S)"

def load_pdf(path):
    try:
        import fitz  # PyMuPDF
    except ImportError:
        sys.exit("PyMuPDF が必要です：python -m pip install pymupdf")
    path = Path(path).resolve()
    doc = fitz.open(str(path))
    pages = []
    freq = {}
    for page in doc:
        bl = []
        for b in page.get_text("blocks"):
            if b[6] != 0:
                continue
            t = fix_ligatures(b[4])
            t = re.sub(r"(\w)-\n(?=[a-z])", r"\1", t)
            t = norm_ws(t.replace("\n", " "))
            if t:
                bl.append(t)
                freq[t] = freq.get(t, 0) + 1
        pages.append(bl)
    lines, locs, in_refs, seen_abs = [], [], False, False
    plain_parts = []
    for pno, bl in enumerate(pages, 1):
        for t in bl:
            plain_parts.append(t)
            loc = f"p.{pno}"
            if re.fullmatch(r"\d{1,3}", t) or (freq.get(t, 0) >= 3 and len(t.split()) <= 12):
                continue
            words = t.split()
            m_abs = re.match(r"^(Abstract)\s*[—–.:-]?\s*(.*)$", t)
            is_head = (len(words) <= 10 and not t.endswith((".", ",", ";")) and (
                re.match(r"^(\d+(\.\d+)*\.?|[IVX]+\.|[A-H](\.\d+)*\.?)\s+[A-Z][A-Za-z]", t) or re.fullmatch(HEADING_WORDS + r"\.?", t, re.I)))
            if m_abs and not seen_abs and pno <= 2 and (not m_abs.group(2) or len(words) > 10):
                seen_abs = True
                lines.append(SEP + HEAD + "1|Abstract" + HEAD + SEP)
                locs.append(loc)
                if m_abs.group(2):
                    lines.append(m_abs.group(2))
                    locs.append(loc)
                in_refs = False
            elif is_head:
                title = re.sub(r"^(\d+(\.\d+)*\.?|[IVX]+\.|[A-H](\.\d+)*\.?)\s+", "", t)
                num = re.match(r"^(\d+(?:\.\d+)*)", t)
                lvl = num.group(1).count(".") + 1 if num else 1
                in_refs = bool(re.fullmatch(r"(References|Bibliography)", title, re.I))
                if re.match(r"(?i)appendix|supplementary", title) or re.match(r"^[A-H](\.\d+)*\.?\s", t):
                    in_refs = False
                lines.append(SEP + HEAD + f"{min(lvl, 3)}|{t}" + HEAD + SEP)
                locs.append(loc)
            elif in_refs:
                continue
            elif CAPTION_RE.match(t):
                lines.append(SEP + CAP + "inline" + CAP + t)
                locs.append(loc)
            elif re.match(BULLET, t):
                lines.append(SEP + ITEM + re.sub(BULLET, "", t))
                locs.append(loc)
            else:
                digits = len(re.findall(r"\d", t))
                letters = len(re.findall(r"[A-Za-z]", t))
                if digits > 0.5 * max(1, letters) and len(words) < 40:
                    continue  # 表の中身らしいブロック
                lines.append(t)
                locs.append(loc)
            lines.append("")
            locs.append(loc)
    return {"format": "pdf", "body": "\n".join(lines), "locs": locs, "floats": [], "tables": [], "refs": [],
            "footnotes": [], "raw": {str(path): "\n".join(plain_parts)}, "files": [str(path)],
            "base": str(path.parent), "macros": {}, "pages": len(pages)}


# --------------------------------------------------------------------------- 文書の構造

def load_draft(path):
    p = Path(path)
    if not p.exists():
        sys.exit(f"原稿が見つかりません：{path}")
    ext = p.suffix.lower()
    if ext == ".tex":
        d = load_tex(p)
    elif ext in (".md", ".markdown"):
        d = load_md_or_txt(p, True)
    elif ext == ".docx":
        d = load_docx(p)
    elif ext == ".pdf":
        d = load_pdf(p)
    else:
        d = load_md_or_txt(p, False)
    d["lang"] = "ja" if is_japanese(d["body"]) else "en"
    build_segments(d)
    return d


def build_segments(d):
    body, locs, lang = d["body"], d["locs"], d["lang"]
    nlpos = [i for i, c in enumerate(body) if c == "\n"]

    def line_at(off):
        return bisect.bisect_right(nlpos, off - 1) if nlpos else 0

    def loc_at(off):
        li = line_at(off)
        return locs[min(li, len(locs) - 1)] if locs else ""

    segs, headings = [], []
    path = []
    sep = re.compile(r"\n[ \t]*(?:\n[ \t]*)+|" + SEP)
    pos = 0
    pieces = []
    for m in sep.finditer(body):
        pieces.append((pos, body[pos:m.start()]))
        pos = m.end()
    pieces.append((pos, body[pos:]))
    float_by_id = {f["id"]: f for f in d["floats"]}
    cap_n = 0
    for start, txt in pieces:
        txt = txt.replace(FILL, " ")
        if not txt.strip():
            continue
        lead = len(txt) - len(txt.lstrip())
        start += lead
        txt = txt.strip()
        if txt.startswith(HEAD):
            lvl_s, title = txt.strip(HEAD).split("|", 1)
            lvl = int(lvl_s)
            line = line_at(start)
            if lvl <= 3:
                path = path[:lvl - 1] + [""] * max(0, lvl - 1 - len(path)) + [title]
                path = [x for x in path if x != ""] if lvl == 1 else path
                headings.append({"line": line, "level": lvl, "title": title, "loc": loc_at(start), "path": " > ".join(path)})
            else:
                segs.append({"kind": "runin", "section": " > ".join(path), "loc": loc_at(start), "line": line,
                             "text": title, "sentences": [{"text": title, "loc": loc_at(start), "words": count_words(title)}]})
            continue
        kind = "body"
        if txt.startswith(ITEM):
            kind, txt, start = "item", txt[1:].lstrip(), start + 1
        elif txt.startswith(CAP):
            fid = txt[1:].split(CAP, 1)[0]
            rest = txt[1:].split(CAP, 1)[1] if CAP in txt[1:] else ""
            kind = "caption"
            if fid in float_by_id:
                f = float_by_id[fid]
                txt = f["caption"]
                f["section"] = " > ".join(path)
                segs.append({"kind": kind, "section": " > ".join(path), "loc": f["loc"], "line": f["line"],
                             "text": txt, "float": fid, "sentences": [
                                 {"text": s, "loc": f["loc"], "words": count_words(s)} for _, _, s in split_sentences(txt, lang)]})
                continue
            cap_n += 1
            txt = rest
            m = CAPTION_RE.match(txt.strip())
            fid = f"{'table' if m and m.group(1).lower().startswith(('tab', '表')) else 'figure'}:{m.group(2) if m else cap_n}"
            d["floats"].append({"id": fid, "kind": fid.split(":")[0], "labels": [], "caption": norm_ws(txt),
                                "line": line_at(start), "loc": loc_at(start), "placement": "", "section": " > ".join(path),
                                "number": m.group(2) if m else None})
        sents = []
        for s, e, sent in split_sentences(txt, lang):
            sents.append({"text": sent, "loc": loc_at(start + s), "words": count_words(sent)})
        if not sents:
            continue
        seg = {"kind": kind, "section": " > ".join(path), "loc": loc_at(start), "line": line_at(start),
               "text": norm_ws(txt), "sentences": sents}
        if kind == "caption":
            seg["float"] = fid
        segs.append(seg)

    def sec_of(line):
        sec = ""
        for h in headings:
            if h["line"] <= line:
                sec = h["path"]
        return sec
    # LaTeX の図表のキャプション（段落を分けないよう、本文とは別に足す）
    for f in d["floats"]:
        if f.pop("pending", False):
            f["section"] = sec_of(f["line"])
            cl = f.get("cap_loc") or f["loc"]
            segs.append({"kind": "caption", "section": f["section"], "loc": cl, "line": f["line"], "text": f["caption"],
                         "float": f["id"], "sentences": [{"text": s, "loc": cl, "words": count_words(s)}
                                                        for _, _, s in split_sentences(f["caption"], lang)]})
    # 脚注
    for line, text in d.get("footnotes", []):
        sec = ""
        for h in headings:
            if h["line"] <= line:
                sec = h["path"]
        loc = locs[min(line, len(locs) - 1)] if locs else ""
        segs.append({"kind": "footnote", "section": sec, "loc": loc, "line": line, "text": text,
                     "sentences": [{"text": s, "loc": loc, "words": count_words(s)} for _, _, s in split_sentences(text, lang)]})
    segs.sort(key=lambda s: s["line"])
    d["segments"] = segs
    d["headings"] = headings

    def section_at_line(line):
        sec = ""
        for h in headings:
            if h["line"] <= line:
                sec = h["path"]
            else:
                break
        return sec
    d["section_at_line"] = section_at_line
    for f in d["floats"]:
        f.setdefault("section", section_at_line(f["line"]))
    for r in d["refs"]:
        r["section"] = section_at_line(r["line"])
        r["loc"] = locs[min(r["line"], len(locs) - 1)] if locs else ""


def iter_sentences(d, kinds=("body", "item", "caption", "footnote")):
    for seg in d["segments"]:
        if seg["kind"] not in kinds:
            continue
        for s in seg["sentences"]:
            yield seg, s


def top_section(sec):
    return sec.split(" > ")[0] if sec else ""


def sec_is(sec, pattern):
    return bool(re.search(pattern, top_section(sec), re.I))


ABSTRACT_SEC = r"^abstract$|要旨|概要"
INTRO_SEC = r"introduction|はじめに|序論"
RELATED_SEC = r"related|background|prior work|関連研究"
METHOD_SEC = r"method|approach|model\b|framework|proposed|our |architecture|algorithm|提案|手法"
EXP_SEC = r"experiment|evaluation|results|empirical|実験|評価"

# --------------------------------------------------------------------------- 候補の抽出

A5_WORDS = [
    (r"\butili[sz](?:e|es|ed|ing|ation)\b", "use"), (r"\bmake use of\b", "use"), (r"\bleverag(?:e|es|ed|ing)\b", "use（単に使う意味なら）"),
    (r"\bin order to\b", "to"), (r"\b(?:due|owing) to the fact that\b", "because"),
    (r"\b(?:in spite|despite) (?:of )?the fact that\b", "although"), (r"\ba (?:large|great) number of\b", "many"),
    (r"\ba majority of\b", "most"), (r"\bha(?:s|ve) the (?:ability|capability) to\b", "can"),
    (r"\b(?:is|are) (?:able|capable) (?:to|of)\b", "can"), (r"\bit is possible to\b", "we can ..."),
    (r"\bprior to\b", "before"), (r"\bsubsequent(?:ly)?\b", "after / then"), (r"\bcommenc(?:e|es|ed|ing)\b", "start"),
    (r"\binitiat(?:e|es|ed|ing)\b", "start / begin"), (r"\bfacilitat(?:e|es|ed|ing)\b", "help / enable"),
    (r"\bmethodolog(?:y|ies)\b", "method（手法そのものなら）"), (r"\bin the case of\b", "for / in"),
    (r"\bfor the purpose of\b", "to / for"), (r"\bwith the exception of\b", "except"),
    (r"\b(?:demonstrat|verif|validat|confirm|prov|show)(?:e|es|ed|ing|y|ies|ied|s)? the (?:effectiveness|efficacy|superiority|usefulness|validity|advantages?) of\b",
     "show that X improves Y（指標を具体的に）"),
    (r"\bin terms of\b", "（多用なら）on / for / in"), (r"\bin an? \w+ (?:manner|fashion)\b", "副詞（efficiently など）"),
]
A12_WORDS = [
    (r"\b\w+(?:n['’]t|['’]re|['’]ll|['’]ve|['’]d)\b|\b(?:it|that|there|let|what|here)['’]s\b", "短縮形", "must"),
    (r"!", "感嘆符", "must"),
    (r"\b(?:a lot of|lots of|tons of|loads of)\b", "口語（many / much / substantial）", "should"),
    (r"\b(?:big|huge)\b", "口語（large / substantial）", "should"),
    (r"\bpretty (?=\w)", "口語（fairly / relatively）", "should"),
    (r"\breally\b", "口語", "should"), (r"\b(?:kind|sort) of\b", "口語", "should"),
    (r"\bstuff\b", "口語", "should"), (r"\b(?:get|gets|got|getting|gotten)\b", "口語（obtain / become / reach）", "should"),
    (r"\b(?:figure|figured|figuring) out\b", "口語（determine / identify）", "should"),
    (r"\bcome up with\b", "口語（propose / devise）", "should"), (r"\bnowadays\b", "口語（currently / recently）", "should"),
    (r"\bbasically\b", "口語", "should"), (r"\bactually\b", "口語", "should"), (r"\ba bit\b", "口語（slightly）", "should"),
    (r"\b(?:OK|okay)\b", "口語", "should"), (r"\bthings?\b", "曖昧な語（具体的な名詞に）", "should"),
    (r"^(?:So|And|But)\b", "文頭の So / And / But", "should"),
    (r"\b(?:methods|models|approaches|techniques|tasks|datasets) like\b", "like → such as", "should"),
]
A3_RE = re.compile(r"\b(?:perform(?:s|ed|ing)?|conduct(?:s|ed|ing)?|carr(?:y|ies|ied|ying) out|mak(?:e|es|ing)|made|achiev(?:e|es|ed|ing)|provid(?:e|es|ed|ing)|giv(?:e|es|ing)|gave|obtain(?:s|ed|ing)?|bring(?:s|ing)? about)\s+(?:an?\s+|the\s+|\w+\s+)?(?:\w+(?:tion|ment|sis|ance|ence|ison|al))\b(?:\s+(?:of|in|on|for|between))?", re.I)
A3_RE2 = re.compile(r"\b(?:the|a|an)\s+\w+(?:tion|ment|ance|ence)\s+of\b.{0,60}?\b(?:is|are|was|were|can be|is being)\s+(?:achieved|performed|conducted|obtained|made|carried out)\b", re.I)
A6_RE = re.compile(r"\b(?:is|are|was|were|has been|have been|will be|can be|is being)\s+(?:newly\s+)?(?:proposed|introduced|presented|developed|designed|devised|constructed|formulated|established|adopted|employed|described|demonstrated|investigated|explored|studied|addressed)\b|\b(?:is|are|was|were|has been|have been|can be)\s+shown\b(?!\s+(?:in|below|above|by)\b)|\bit (?:is|was|can be) (?:shown|demonstrated|proposed|found|observed|proven|argued|concluded|noted)\b|\bthis (?:paper|work|study|article) (?:proposes|presents|introduces|shows|demonstrates)\b", re.I)
CONNECTORS = r"(?:However|Therefore|Thus|Hence|Consequently|Accordingly|As a result|In contrast|By contrast|Conversely|Nevertheless|Nonetheless|Still|Yet|Although|Though|While|Whereas|Despite|In spite of|Specifically|In particular|Particularly|Namely|For example|For instance|First(?:ly)?|Second(?:ly)?|Third(?:ly)?|Finally|Lastly|Next|Then|Furthermore|Moreover|In addition|Additionally|Also|Similarly|Likewise|Instead|Rather|Meanwhile|In summary|To summarize|Overall|In other words|That is|To this end|To address this|To do so|To this aim|Notably|Importantly|Indeed|Because|Since|As|Unlike|Compared (?:to|with)|On the other hand|At the same time|Otherwise|Accordingly)\b"
CONN_RE = re.compile(r"^(?:\W*)" + CONNECTORS, re.I)
ADDITIVE = re.compile(r"^(?:Furthermore|Moreover|In addition|Additionally|Also)\b", re.I)
CONTRAST = re.compile(r"^(?:However|But|Although|Though|While|Whereas|Despite|Unfortunately|Nevertheless|Nonetheless|Yet|In contrast|By contrast|Still)\b|\bhowever\b", re.I)
PROBLEM = re.compile(r"\b(?:suffer|fail|limitation|drawback|struggle|cannot|unable|costly|expensive|bottleneck|challenge|difficult|problem|issue|shortcoming|insufficient|inaccurate|degrad)", re.I)
CLAIM_CATS = [
    ("measured", r"\b(?:show(?:s|ed|n)?|achiev(?:e|es|ed|ing)|outperform(?:s|ed|ing)?|improv(?:e|es|ed|ing)|reduc(?:e|es|ed|ing)|surpass(?:es|ed)?|exceed(?:s|ed)?|beat(?:s)?)\b"),
    ("replicated", r"\b(?:consistent(?:ly)?|demonstrat(?:e|es|ed|ing)|robust(?:ly)?|across (?:all|\w+ (?:datasets|benchmarks|tasks|settings|models|domains|languages)))\b"),
    ("interpretation", r"\b(?:suggest(?:s|ed|ing)?|indicat(?:e|es|ed|ing)|impl(?:y|ies|ied)|implicat|reveal(?:s|ed)?|confirm(?:s|ed)?|verif(?:y|ies|ied)|evidence that|because|due to|attribut(?:e|ed) to|learns?|captur(?:e|es|ed)|understand(?:s)?)\b"),
    ("theory", r"\b(?:prov(?:e|es|ed|en|ably)|guarantee(?:s|d)?|ensur(?:e|es|ed)|theorem|lemma|bound(?:s|ed)? by|converge(?:s|nce)?|optimal(?:ly)?)\b"),
    ("hedge", r"\b(?:may|might|could|potentially|possibly|likely|perhaps|seem(?:s|ed)? to|appear(?:s|ed)? to)\b"),
    ("absolute", r"\b(?:always|never|completely|perfectly|fully|universally|entirely|solv(?:e|es|ed)|significant(?:ly)?|dramatic(?:ally)?|remarkabl[ey]|unprecedented|revolutionary|state[- ]of[- ]the[- ]art|SOTA|the first|clearly|obviously|undoubtedly|in all cases|generaliz(?:e|es|ed|ation)|all (?:datasets|benchmarks|tasks|settings|cases|domains|baselines|methods|models|languages|scenarios|conditions)|any (?:dataset|task|domain|model|setting|architecture|modality|language|scenario)|will (?:improve|benefit|enable|generalize|work|be useful|help|apply))\b"),
]
LIMIT_WORDS = re.compile(r"\b(?:although|though|however|but|limitation|limited|cannot|can not|fail|only (?:support|work|handle|appl)|currently|future work|leave .* for future|not yet|remains? (?:an? )?(?:open|challenge)|drawback|weakness|unable)\b", re.I)
ACTIVITY = re.compile(r"^(?:We\s+)?(?:conduct|perform|carry out|run|provide|present|release|evaluate|test|implement|collect|build|construct|introduce|describe|analy[sz]e|discuss|compare|study)\b|^(?:Extensive|Comprehensive|Thorough)\s+(?:experiments|evaluations|analyses)", re.I)
NUM_RE = re.compile(r"(?<![\w.])[-+]?\d+(?:[.,]\d+)*(?:\s?%|×|x\b)?")
RQ_RE = re.compile(r"\b(R?Q\s?\d+)\b")
FLOATREF_RE = re.compile(r"\b(Figure|Fig\.|Table|Tab\.|Section|Sec\.|§|Appendix)\s*~?\s*(\d+(?:\.\d+)*|[A-H](?:\.\d+)*)|\[REF\]|図\s*\d+|表\s*\d+")
WEAK_WORDS = re.compile(r"\b(?:although|though|but|slightly|worse|underperform|fail|limitation|cannot|lower than|inferior|except)\b", re.I)


def strip_citation_parens(s):
    s = re.sub(r"\([^()]*\d{4}[a-z]?[^()]*\)", "", s)
    s = re.sub(r"\[[\d,;\s–-]+\]", "", s)
    s = re.sub(r"\[(?:CITE|REF|MATH|EQ|URL|CODE)\]", "", s)
    return s


def colon_hits(s):
    s2 = strip_citation_parens(s)
    s2 = re.sub(r"\d\s?:\s?\d", "", s2)
    s2 = re.sub(r"https?:", "", s2)
    return [m.start() for m in re.finditer(r":", s2)], s2


def scan(d):
    cands = {k: [] for k in RULES}
    lang = d["lang"]
    en = lang == "en"

    def add(rule, seg, s, note="", sev=None):
        cands[rule].append({"section": seg["section"], "loc": s["loc"], "kind": seg["kind"], "text": s["text"],
                            "note": note, **({"severity": sev} if sev else {})})

    sentences = list(iter_sentences(d))
    if en:
        for seg in d["segments"]:
            if seg["kind"] == "runin" and ":" in seg["text"]:
                add("A11", seg, seg["sentences"][0], "見出し（\\paragraph など）のコロン", "should")
        for seg, s in sentences:
            t = s["text"]
            # A10 セミコロン
            if ";" in strip_citation_parens(t):
                add("A10", seg, s, "セミコロン")
            # A11 コロン
            hits, s2 = colon_hits(t)
            if seg["kind"] == "caption":
                s2c = re.sub(r"^\W{0,3}(Figure|Fig\.|Table|Tab\.)\s*\d+\s*[:.]", "", s2)
                hits = [m.start() for m in re.finditer(":", s2c)]
            if hits:
                prefix = s2.split(":")[0].strip(" *")
                label = seg["kind"] != "caption" and (
                    re.fullmatch(r"\(?(?:R?Q|H|C|Step|Case|Stage)\s?\d+\)?", prefix) or
                    (seg["sentences"][0] is s and len(prefix.split()) <= 3 and re.match(r"^[A-Z(]", prefix or "x")
                     and not re.search(r"\b(?:is|are|was|were|has|have|we|consider|use|follows?)\b", prefix)))
                add("A11", seg, s, "見出し風ラベルのコロン" if label else "文中のコロン", "should" if label else "must")
            # A14 長さ
            if s["words"] > 30:
                add("A14", seg, s, f"{s['words']} 語", "should")
            # A5
            for pat, rep in A5_WORDS:
                m = re.search(pat, t, re.I)
                if m:
                    add("A5", seg, s, f"「{m.group(0)}」→ {rep}")
            # A12
            for pat, note, sev in A12_WORDS:
                flags = 0 if pat.startswith("^") or "OK" in pat else re.I
                tt = strip_citation_parens(t) if pat == "!" else t
                m = re.search(pat, tt, flags)
                if m:
                    if pat == r"\bthings?\b" and re.search(r"\bInternet of Things\b", t):
                        continue
                    add("A12", seg, s, f"「{m.group(0)}」{note}", sev)
            # A3
            m = A3_RE.search(t) or A3_RE2.search(t)
            if m:
                add("A3", seg, s, f"「{m.group(0)}」")
            # A6
            m = A6_RE.search(t)
            if m and not sec_is(seg["section"], RELATED_SEC):
                add("A6", seg, s, f"「{m.group(0)}」")
            # A2（粗い判定）
            if re.match(r"^[^,]{3,80},\s*(?:which|who|whose)\b[^,]{15,},", t) and s["words"] > 20:
                add("A2", seg, s, "主語の後に長い関係節（粗い判定）")
            if re.match(r"^(?:Using|Based on|By using|Given|Compared (?:to|with)|Trained on|Applied to)\b[^,]{3,60},\s*(?:the|this|it|our|these|its)\b(?!\s+(?:we|our method|our model))", t):
                add("A2", seg, s, "文頭の分詞・前置詞句の主語のずれの可能性（粗い判定）")
            # A13
            if re.search(r"\bnot only\b", t, re.I) and not re.search(r"\bbut\b", t, re.I):
                add("A13", seg, s, "not only に but (also) が無い")
            if re.search(r"\bThe\s+(?:accuracy|performance|error|cost|speed|quality|results?|score)\s+of\b.{1,80}\b(?:higher|lower|better|worse|greater|larger|smaller|faster|slower)\s+than\s+(?!that|those)", t, re.I):
                add("A13", seg, s, "比較の対象がそろっていない可能性（than that of）")
    # A1：段落の構成とトピックセンテンス
    outline = []
    all_segs = d["segments"]
    for si, seg in enumerate(all_segs):
        if seg["kind"] != "body":
            continue
        n = len(seg["sentences"])
        first = seg["sentences"][0]
        outline.append({"section": seg["section"], "loc": seg["loc"], "n": n, "first": first["text"]})
        lead_in = si + 1 < len(all_segs) and all_segs[si + 1]["kind"] == "item"  # 箇条書きの導入の1文
        if n == 1 and not lead_in and not sec_is(seg["section"], ABSTRACT_SEC) and first["words"] >= 5:
            add("A1", seg, first, "1文だけの段落", "should")
        if n >= 10:
            add("A1", seg, first, f"{n} 文の長い段落（複数の話題が混ざっていないか）", "should")
    # A7：接続語
    conn_count = {}
    for seg in d["segments"]:
        if seg["kind"] != "body" or not en:
            continue
        sents = seg["sentences"]
        starts = [bool(CONN_RE.match(x["text"])) for x in sents]
        for x in sents:
            m = CONN_RE.match(x["text"])
            if m:
                w = m.group(0).strip(" ,").lower()
                conn_count[w] = conn_count.get(w, 0) + 1
        if len(sents) >= 4 and sum(starts[1:]) == 0:
            add("A7", seg, sents[0], f"{len(sents)} 文の段落で、2文目以降に接続語が無い（関係を読者が推測する必要がないか）")
        for a, b in zip(sents, sents[1:]):
            if ADDITIVE.match(a["text"]) and ADDITIVE.match(b["text"]):
                add("A7", seg, b, "追加の接続語の連続")
    overused = {k: v for k, v in conn_count.items() if v >= 6}
    # A8：Introduction / Related Work の対比
    for seg in d["segments"]:
        if seg["kind"] != "body" or not (sec_is(seg["section"], INTRO_SEC) or sec_is(seg["section"], RELATED_SEC)):
            continue
        txt = seg["text"]
        if PROBLEM.search(txt) and not any(CONTRAST.search(x["text"]) for x in seg["sentences"]):
            add("A8", seg, seg["sentences"][0], "問題を述べる段落に、利点との対比（However など）が無い")
    # A9：Method の小節の冒頭
    method_starts = []
    seen_sec = set()
    for seg in d["segments"]:
        if seg["kind"] != "body" or not sec_is(seg["section"], METHOD_SEC) or sec_is(seg["section"], EXP_SEC):
            continue
        if seg["section"] in seen_sec:
            continue
        seen_sec.add(seg["section"])
        first = seg["sentences"][0]
        purpose = bool(re.search(r"\b(?:to |goal|aim|in order to|address|tackle|handle|overcome|so that|enable|allow|purpose|motivat|we want|we need|the key idea|our idea|intuition)\b", " ".join(x["text"] for x in seg["sentences"][:2]), re.I))
        detail = bool(re.match(r"^(?:Let|Given|Denote|We denote|Formally|We define|Define|Suppose|Consider|Assume)\b|^\[(?:MATH|EQ)\]", first["text"])) or "[EQ]" in first["text"]
        method_starts.append({"section": seg["section"], "loc": first["loc"], "first": first["text"], "purpose": purpose, "detail_first": detail})
        if detail or not purpose:
            add("A9", seg, first, ("詳細（記号・数式）から始まる" if detail else "") + ("" if purpose else (" / " if detail else "") + "冒頭2文に目的を表す語が無い"))
    # A15–A20：主張の語
    claims = []
    if en:
        for seg, s in sentences:
            if sec_is(seg["section"], RELATED_SEC):
                continue
            cats = [c for c, pat in CLAIM_CATS if re.search(pat, s["text"], re.I)]
            if not cats:
                continue
            if cats == ["measured"] and not re.search(r"\b(?:our|we|proposed)\b", s["text"], re.I):
                continue
            words = sorted({m.group(0) for c, pat in CLAIM_CATS for m in re.finditer(pat, s["text"], re.I)})
            claims.append({"section": seg["section"], "loc": s["loc"], "text": s["text"], "categories": cats, "words": words})
    # B1–B3：Abstract
    abs_sents = [(seg, s) for seg, s in iter_sentences(d, ("body",)) if sec_is(seg["section"], ABSTRACT_SEC)]
    abstract = {"found": bool(abs_sents), "sentences": []}
    for i, (seg, s) in enumerate(abs_sents, 1):
        t = strip_citation_parens(s["text"])
        nums = [n.strip() for n in NUM_RE.findall(t) if not re.fullmatch(r"\d{4}", n.strip()) or float(n.strip()) < 1900]
        abstract["sentences"].append({"i": i, "loc": s["loc"], "text": s["text"], "words": s["words"], "numbers": nums,
                                      "propose": bool(re.search(r"\b(?:propose|present|introduce|develop)\w*\b", t, re.I)),
                                      "weak": [m.group(0) for m in WEAK_WORDS.finditer(t)]})
    abstract["numbers_total"] = sum(len(x["numbers"]) for x in abstract["sentences"])
    abstract["words_total"] = sum(x["words"] for x in abstract["sentences"])
    # B4：研究課題
    rq = {}
    for seg, s in iter_sentences(d, ("body", "item", "caption", "runin")):
        for m in RQ_RE.finditer(s["text"]):
            q = m.group(1).replace(" ", "")
            r = rq.setdefault(q, {"mentions": []})
            r["mentions"].append({"section": seg["section"], "loc": s["loc"], "text": s["text"],
                                  "has_ref": bool(FLOATREF_RE.search(s["text"]))})
    # B5：Contributions
    contrib = {"found": False, "items": [], "paragraphs": []}
    segs = d["segments"]
    for i, seg in enumerate(segs):
        if seg["kind"] == "body" and re.search(r"\bcontributions?\b|貢献", seg["text"], re.I) and (
                sec_is(seg["section"], INTRO_SEC) or not contrib["paragraphs"]):
            contrib["paragraphs"].append({"loc": seg["loc"], "text": seg["text"]})
            j = i + 1
            while j < len(segs) and segs[j]["kind"] == "item":
                it = segs[j]
                contrib["items"].append({"loc": it["loc"], "text": it["text"],
                                         "limit_words": sorted({m.group(0) for m in LIMIT_WORDS.finditer(it["text"])}),
                                         "activity_only": bool(ACTIVITY.match(it["text"]))})
                j += 1
            if contrib["items"]:
                contrib["found"] = True
                break
    for p in contrib["paragraphs"]:
        if not contrib["items"]:
            p["limit_words"] = sorted({m.group(0) for m in LIMIT_WORDS.finditer(p["text"])})
    # B6：表の手法名の引用
    table_rows = []
    exempt = re.compile(r"\b(?:ours|our|proposed|random|oracle|human|majority|upper|lower|bound|chance|w/o|w/|without|ablation|variant|full model|average|avg|mean|total|dataset|method|model|baseline|setting|metric)\b|\(ours\)|†|‡", re.I)
    header_first = re.compile(r"^(?:dataset|data|task|benchmark|setting|metric|domain|language)s?$", re.I)
    for tb in d["tables"]:
        rows = tb["rows"]
        if not rows:
            continue
        hdr = rows[0]
        if hdr["cells"] and header_first.match(hdr["cells"][0] or ""):
            for c, has in zip(hdr["cells"][1:], hdr["cite"][1:]):
                if c and re.search(r"[A-Za-z]", c) and not has and not exempt.search(c):
                    table_rows.append({"table": tb["float"], "loc": hdr["loc"], "name": c, "where": "列見出し"})
        for r in rows[1:]:
            if not r["cells"]:
                continue
            c0 = r["cells"][0]
            if not c0 or not re.search(r"[A-Za-z]", c0) or re.fullmatch(r"[\d.\s±%]+", c0):
                continue
            if len([c for c in r["cells"] if c]) <= 1:
                continue  # 区切りの行（\multicolumn のグループ名など）
            if r["cite"][0] or re.search(r"\[[\d,\s–-]+\]|\(\w[^)]*\d{4}\w?\)", c0):
                continue
            table_rows.append({"table": tb["float"], "loc": r["loc"], "name": c0, "where": "行",
                               "exempt_like": bool(exempt.search(c0))})
    # B7：図表の配置
    floats = d["floats"]
    label_to_float = {}
    for f in floats:
        for lab in f.get("labels", []):
            label_to_float[lab] = f
    first_ref = {}
    for r in d["refs"]:
        f = label_to_float.get(r["label"])
        if f and f["id"] not in first_ref:
            first_ref[f["id"]] = r
    if d["format"] != "tex":
        for seg, s in iter_sentences(d, ("body", "item", "footnote")):
            for m in re.finditer(r"\b(Figure|Fig\.|Table|Tab\.)\s*(\d+)", s["text"]):
                kind = "table" if m.group(1).lower().startswith("tab") else "figure"
                fid = f"{kind}:{m.group(2)}"
                first_ref.setdefault(fid, {"section": seg["section"], "loc": s["loc"]})
    float_info = []
    for f in floats:
        r = first_ref.get(f["id"])
        float_info.append({"id": f["id"], "loc": f["loc"], "placement": f.get("placement", ""),
                           "caption": f["caption"][:160], "defined_in": f.get("section", ""),
                           "first_ref_section": r["section"] if r else None, "first_ref_loc": r["loc"] if r else None})
    b7_flags = []
    for f in float_info:
        if f["first_ref_section"] is None:
            b7_flags.append({"id": f["id"], "loc": f["loc"], "note": "本文で参照されていない"})
    if d["format"] == "pdf":
        pages = {}
        for f in float_info:
            pages.setdefault(f["loc"], []).append(f)
        for p, fs in pages.items():
            secs = {x["first_ref_section"] for x in fs if x["first_ref_section"]}
            if len(fs) >= 2 and len(secs) >= 2:
                b7_flags.append({"id": ", ".join(x["id"] for x in fs), "loc": p,
                                 "note": "同じページに、別の節から参照される図表が並ぶ：" + " / ".join(sorted(secs))})
    else:
        for a, b in zip(float_info, float_info[1:]):
            if a["first_ref_section"] and b["first_ref_section"] and a["first_ref_section"] != b["first_ref_section"]:
                b7_flags.append({"id": f"{a['id']}, {b['id']}", "loc": f"{a['loc']} / {b['loc']}",
                                 "note": f"ソース上で隣り合う図表が別の節から参照される（同じページに並ぶ可能性）：{a['first_ref_section']} / {b['first_ref_section']}"})
        for f in float_info:
            if f["first_ref_section"] and f["defined_in"] and top_section(f["first_ref_section"]) != top_section(f["defined_in"]):
                b7_flags.append({"id": f["id"], "loc": f["loc"], "note": f"定義の位置（{f['defined_in']}）と最初の参照（{f['first_ref_section']}）の節が違う"})
    # 統計
    n_sent = sum(1 for _ in iter_sentences(d, ("body", "item")))
    n_words = sum(s["words"] for _, s in iter_sentences(d, ("body", "item")))
    meta = {"version": VERSION, "format": d["format"], "lang": lang, "files": [os.path.relpath(f, d["base"]).replace("\\", "/") for f in d["files"]],
            "sentences": n_sent, "words": n_words, "avg_words": round(n_words / n_sent, 1) if n_sent else 0,
            "sections": [h["path"] for h in d["headings"]], "pages": d.get("pages")}
    seen_locs, loc_order = set(), []
    for x in d["locs"]:
        if x not in seen_locs:
            seen_locs.add(x)
            loc_order.append(x)
    return {"meta": meta, "loc_order": loc_order, "candidates": cands, "outline": outline, "connectors": conn_count, "connectors_overused": overused,
            "method_starts": method_starts, "claims": claims, "abstract": abstract, "rq": rq, "contributions": contrib,
            "table_rows": table_rows, "floats": float_info, "b7_flags": b7_flags}


def plain_text(d):
    out = []
    for seg in d["segments"]:
        tag = {"body": "", "item": "• ", "caption": "[caption] ", "footnote": "[footnote] ", "runin": "[run-in] "}[seg["kind"]]
        out.append(f"[{seg['loc']} | {seg['section']}] {tag}{seg['text']}")
    return "\n\n".join(out) + "\n"


def write_scan_md(res, path, draft):
    m = res["meta"]
    L = [f"# early-check-review v{VERSION}：機械的チェックの候補", "",
         f"- 原稿：`{draft}`（{m['format']}、言語 {m['lang']}）",
         f"- ファイル：{', '.join(m['files'])}",
         f"- 本文：{m['sentences']} 文・{m['words']} 語（平均 {m['avg_words']} 語/文）" + (f"、{m['pages']} ページ" if m.get("pages") else ""),
         f"- 節：{' / '.join(m['sections']) if m['sections'] else '（見出しを検出できず）'}", "",
         "**これは候補の一覧です。** 正規表現による粗い抽出なので、誤検出も見落としもあります。",
         "各候補は本文を読んで判定し、ここに無い違反（特に A1–A4、A7–A9、A13、A15–A20、B 全体）は本文を通読して探してください。", ""]
    if m["lang"] == "ja":
        L += ["> 原稿は日本語と判定しました。英語の語・記号のルール（A3、A5、A6、A10–A12）と主張の語の抽出は行っていません。", ""]
    c = res["candidates"]
    for rule in ["A10", "A11", "A12", "A5", "A3", "A6", "A14", "A2", "A13", "A7", "A8", "A9", "A1"]:
        items = c[rule]
        L.append(f"## {rule} {RULES[rule]}（候補 {len(items)} 件）")
        L.append("")
        if not items:
            L += ["（候補なし）", ""]
            continue
        for x in items[:200]:
            sev = f"〔{SEVERITIES[x['severity']]}〕" if x.get("severity") else ""
            L.append(f"- `{x['loc']}` {x['section'] or '—'} {sev}{x['note']}")
            L.append(f"  > {x['text'][:400]}")
        if len(items) > 200:
            L.append(f"- …ほか {len(items) - 200} 件（scan.json を参照）")
        L.append("")
        if rule == "A7" and res["connectors_overused"]:
            L.append("接続語の多用（6回以上）：" + "、".join(f"{k} ×{v}" for k, v in sorted(res["connectors_overused"].items(), key=lambda x: -x[1])))
            L.append("")
    L += ["## A9 Method の小節の冒頭", ""]
    if res["method_starts"]:
        for x in res["method_starts"]:
            flag = ("目的あり" if x["purpose"] else "目的の語なし") + (" / 詳細から開始" if x["detail_first"] else "")
            L.append(f"- `{x['loc']}` {x['section']}（{flag}）")
            L.append(f"  > {x['first'][:300]}")
    else:
        L.append("（Method にあたる節を検出できず。見出しを見て自分で確認する）")
    L += ["", "## A1 トピックセンテンスの一覧（各段落の最初の文）", "",
          "節ごとに、最初の文だけを上から読んで論旨が追えるかを確認する。", ""]
    cur = None
    for x in res["outline"]:
        if x["section"] != cur:
            cur = x["section"]
            L.append(f"### {cur or '（見出しの前）'}")
        L.append(f"- `{x['loc']}`（{x['n']} 文）{x['first'][:300]}")
    L += ["", "## A15–A20 主張の語を含む文", "",
          "台帳を作る出発点。分類は語だけによる目安で、証拠の種類は本文から決める（rules.md の「主張の台帳の作り方」）。", ""]
    for x in res["claims"][:300]:
        L.append(f"- `{x['loc']}` {x['section'] or '—'} [{', '.join(x['categories'])}] 語：{', '.join(x['words'])}")
        L.append(f"  > {x['text'][:400]}")
    if len(res["claims"]) > 300:
        L.append(f"- …ほか {len(res['claims']) - 300} 件")
    a = res["abstract"]
    L += ["", "## B1–B3 Abstract", ""]
    if not a["found"]:
        L.append("Abstract を検出できず（見出しや環境の形を確認する）。")
    else:
        L.append(f"{len(a['sentences'])} 文・{a['words_total']} 語・数値 {a['numbers_total']} 個")
        L.append("")
        L.append("| # | 場所 | 語 | 提案の語 | 数値 | 弱点・対比の語 | 文 |")
        L.append("|---|---|---|---|---|---|---|")
        for x in a["sentences"]:
            L.append(f"| {x['i']} | `{x['loc']}` | {x['words']} | {'○' if x['propose'] else ''} | {', '.join(x['numbers'])} | {', '.join(x['weak'])} | {x['text'][:200].replace('|', '/')} |")
    L += ["", "## B4 研究課題（Q1, RQ1 など）", ""]
    if not res["rq"]:
        L.append("研究課題の記号（Q1 / RQ1）は見つからず。問いを文で列挙していないかは本文で確認する。")
    for q, r in sorted(res["rq"].items()):
        withref = sum(1 for x in r["mentions"] if x["has_ref"])
        L.append(f"- **{q}**：{len(r['mentions'])} 回（図表・節の参照を同じ文に含むもの {withref} 回）")
        for x in r["mentions"][:8]:
            L.append(f"  - `{x['loc']}` {x['section']} {'［参照あり］' if x['has_ref'] else ''} {x['text'][:200]}")
    cb = res["contributions"]
    L += ["", "## B5 Contributions", ""]
    if cb["items"]:
        for x in cb["items"]:
            flags = []
            if x["limit_words"]:
                flags.append("限界・課題の語：" + ", ".join(x["limit_words"]))
            if x["activity_only"]:
                flags.append("作業の列挙の形")
            L.append(f"- `{x['loc']}` {'〔' + ' / '.join(flags) + '〕' if flags else ''} {x['text'][:300]}")
    elif cb["paragraphs"]:
        L.append("貢献のリストは見つからず。貢献に触れる段落：")
        for p in cb["paragraphs"]:
            L.append(f"- `{p['loc']}` {'〔限界・課題の語：' + ', '.join(p.get('limit_words', [])) + '〕' if p.get('limit_words') else ''} {p['text'][:300]}")
    else:
        L.append("Contributions を検出できず。")
    L += ["", "## B6 表の手法名の引用", ""]
    if m["format"] == "pdf":
        L.append("PDF からは表の行を取り出さない（ここに候補が無いのは「確認していない」という意味）。"
                 "表のあるページを `ecr.py render` で画像にして、手法名の直後に引用があるかを目で確認する。")
    elif res["table_rows"]:
        L.append("| 表 | 場所 | 名前 | 位置 | 対象外らしい |")
        L.append("|---|---|---|---|---|")
        for x in res["table_rows"]:
            L.append(f"| {x['table']} | `{x['loc']}` | {x['name'][:60]} | {x['where']} | {'○' if x.get('exempt_like') else ''} |")
    else:
        L.append("（引用の無い手法名の候補なし。表が無い、または表を取り出せなかった可能性もある）")
    L += ["", "## B7 図表の配置", ""]
    if res["floats"]:
        L.append("| 図表 | 場所 | 配置指定 | 定義の位置の節 | 最初の参照 | キャプション |")
        L.append("|---|---|---|---|---|---|")
        for f in res["floats"]:
            L.append(f"| {f['id']} | `{f['loc']}` | {f['placement']} | {f['defined_in']} | {f['first_ref_section'] or '（参照なし）'} {('`' + f['first_ref_loc'] + '`') if f['first_ref_loc'] else ''} | {f['caption'][:100].replace('|', '/')} |")
        L.append("")
        for x in res["b7_flags"]:
            L.append(f"- ⚠️ {x['id']}（`{x['loc']}`）：{x['note']}")
        if m["format"] == "tex":
            L.append("")
            L.append("LaTeX のソースだけでは実際のページ配置は分からない。PDF があれば `scan` を PDF にも実行するか、`render` でページを見て確認する。")
    else:
        L.append("（図表を検出できず）")
    Path(path).write_text("\n".join(L) + "\n", encoding="utf-8")


def cmd_scan(args):
    d = load_draft(args.draft)
    ws = Path(args.ws)
    ws.mkdir(parents=True, exist_ok=True)
    res = scan(d)
    (ws / "scan.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    write_scan_md(res, ws / "scan.md", args.draft)
    (ws / "plain.txt").write_text(plain_text(d), encoding="utf-8")
    c = res["candidates"]
    print(f"OK: {ws / 'scan.md'}")
    print(f"  {res['meta']['format']} / {res['meta']['lang']} / {res['meta']['sentences']} 文 / {res['meta']['words']} 語 / 節 {len(res['meta']['sections'])}")
    print("  候補: " + "  ".join(f"{k}={len(v)}" for k, v in c.items() if v))
    print(f"  主張の語を含む文 {len(res['claims'])} / Abstract {len(res['abstract']['sentences'])} 文 / RQ {len(res['rq'])} / "
          f"貢献の項目 {len(res['contributions']['items'])} / 表の引用候補 {len(res['table_rows'])} / 図表 {len(res['floats'])}")


# --------------------------------------------------------------------------- verify

def strip_for_numbers(s):
    s = re.sub(r"\\(?:[A-Za-z]*cite[A-Za-z]*|ref|cref|Cref|autoref|eqref|label|includegraphics|url|href|input|include)\*?(?:\[[^\]]*\])*\{[^}]*\}", " ", s)
    s = re.sub(r"\[TODO[^\]]*\]|\\TODO\{[^}]*\}", " ", s)
    s = re.sub(r"\b(?:Q|RQ|Table|Figure|Fig\.|Tab\.|Section|Sec\.|Eq\.|Equation|Theorem|Lemma|Assumption|Appendix|Step|Stage|Phase|Algorithm|Proposition|Corollary|Definition)\s*~?\s*\(?\d+(?:\.\d+)*\)?", " ", s)
    s = re.sub(r"\b(?:First|Second|Third)\b", " ", s)
    return s


def numbers_list(s):
    out = []
    for n in NUM_RE.findall(strip_for_numbers(s)):
        v = n.strip().rstrip("%×x").strip().replace(",", "").lstrip("+-")
        if v:
            out.append(v)
    return out


def numbers_in(s):
    return set(numbers_list(s))


CALC_RE = re.compile(r"(\(?\s*\d+(?:\.\d+)?\s*[-−–+×x*/÷]\s*\d+(?:\.\d+)?\s*\)?(?:\s*[/÷]\s*\d+(?:\.\d+)?)?(?:\s*[×x*]\s*100)?)\s*[=≈]\s*(\d+(?:\.\d+)?)\s*(%?)")


def computed_numbers(note, draft_nums):
    """note に「41.2 - 40.1 = 1.1」「16.0 / 3.9 = 4.1」「(41.2 - 40.1) / 40.1 = 2.7%」の形で書いた計算を確かめる。
    使った数値がすべて原稿にあり、結果が丸めの範囲で合えば、その結果を「原稿から導いた数値」として返す。"""
    ok, bad = set(), []
    for m in CALC_RE.finditer(note or ""):
        expr, res, pct = m.group(1), m.group(2), m.group(3)
        operands = re.findall(r"\d+(?:\.\d+)?", expr)
        if any(o not in draft_nums and o != "100" for o in operands):
            bad.append(m.group(0))
            continue
        py = expr.replace("−", "-").replace("–", "-").replace("×", "*").replace("÷", "/").replace("x", "*")
        try:
            val = eval(py, {"__builtins__": {}}, {})  # 数字と演算子だけ（上の正規表現で限定済み）
        except Exception:
            bad.append(m.group(0))
            continue
        if pct and "100" not in operands:
            val *= 100
        dec = len(res.split(".")[1]) if "." in res else 0
        if abs(abs(val) - float(res)) <= 0.5 * 10 ** (-dec) + 1e-9:
            ok.add(res)
        else:
            bad.append(m.group(0))
    return ok, bad


def cite_keys(s):
    keys = set()
    for m in re.finditer(r"\\[A-Za-z]*cite[A-Za-z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}", s):
        keys |= {k.strip() for k in m.group(1).split(",") if k.strip()}
    return keys


def ws_regex(quote):
    parts = [re.escape(p) for p in quote.split()]
    return re.compile(r"\s+".join(parts)) if parts else None


def find_quote(d, quote):
    """(見つかった場所の種類, ファイル, 件数)。raw = 原稿のソースそのもの、plain = 抽出したテキスト。"""
    q = quote.strip()
    rx = ws_regex(q)
    if rx is None:
        return None, None, 0
    hits = []
    for f, txt in d["raw"].items():
        t = fix_ligatures(txt)
        if d["format"] == "pdf":
            t = re.sub(r"(\w)-\n(?=[a-z])", r"\1", t)
        n = len(rx.findall(t))
        if n:
            hits.append((f, n))
    if hits:
        return "raw", hits[0][0] if len(hits) == 1 else None, sum(n for _, n in hits)
    plain = " ".join(seg["text"] for seg in d["segments"])
    if rx.search(plain) or norm_ws(q) in norm_ws(plain):
        return "plain", None, 1
    return None, None, 0


def prose_only(s):
    s = re.sub(r"\$[^$]*\$|\\\(.*?\\\)", " ", s)
    s = re.sub(r"\\[A-Za-z]*cite[A-Za-z]*\*?(?:\[[^\]]*\])*\{[^}]*\}|\\(?:ref|cref|Cref|label|url)\{[^}]*\}", " ", s)
    s = re.sub(r"\\TODO\{[^}]*\}|\[TODO[^\]]*\]", " ", s)
    s = strip_citation_parens(s)
    s = re.sub(r"\d\s?:\s?\d|https?:", " ", s)
    s = re.sub(r"\\[,;:!]", " ", s)
    return s


def draft_numbers(d):
    nums = set()
    for t in d["raw"].values():
        nums |= numbers_in(t)
    for seg in d["segments"]:
        nums |= numbers_in(seg["text"])
    return nums


def cmd_verify(args):
    data = json.loads(Path(args.findings).read_text(encoding="utf-8"))
    d = load_draft(args.draft)
    errors, warns = [], []
    all_nums = draft_numbers(d)
    num_counts = {}
    for t in d["raw"].values():
        for n in numbers_list(t):
            num_counts[n] = num_counts.get(n, 0) + 1
    if not data.get("summary"):
        warns.append("summary（総評）が空")
    checks = {c.get("rule"): c for c in data.get("checks", [])}
    for r in ["B1", "B2", "B3", "B4", "B5", "B6", "B7"]:
        if r not in checks:
            errors.append(f"checks に {r} の判定が無い（pass / fail / warn / na のどれかを入れる）")
        elif checks[r].get("status") not in STATUS:
            errors.append(f"checks の {r} の status が不正：{checks[r].get('status')}")
    ids = set()
    seen = {}
    findings = data.get("findings", [])
    for i, f in enumerate(findings):
        fid = f.get("id") or f"#{i + 1}"
        tag = f"{fid}"
        if fid in ids:
            errors.append(f"{tag}: id が重複")
        ids.add(fid)
        for k in ("rule", "severity", "location", "problem", "fix_type"):
            if not f.get(k):
                errors.append(f"{tag}: {k} が無い")
        if f.get("fix_type") == "rewrite" and not f.get("original"):
            errors.append(f"{tag}: rewrite なのに original が無い")
        if f.get("rule") not in RULES:
            errors.append(f"{tag}: 不明な rule {f.get('rule')}")
        for r in f.get("also", []) or []:
            if r not in RULES:
                errors.append(f"{tag}: also に不明な rule {r}")
        if f.get("severity") not in SEVERITIES:
            errors.append(f"{tag}: severity は must / should / query のどれか")
        if f.get("fix_type") not in ("rewrite", "advice"):
            errors.append(f"{tag}: fix_type は rewrite / advice のどちらか")
        orig, sug = f.get("original", ""), f.get("suggestion", "") or ""
        if orig:
            kind, _, n = find_quote(d, orig)
            if kind is None:
                errors.append(f"{tag}: original が原稿に見つからない（逐語で写す）：{orig[:80]}")
            elif kind == "plain" and f.get("fix_type") == "rewrite" and d["format"] in ("tex", "md", "txt"):
                warns.append(f"{tag}: original が抽出テキストにしか一致しない（ソースの表記で写さないと apply できない）：{orig[:60]}")
            elif n > 1 and f.get("fix_type") == "rewrite":
                warns.append(f"{tag}: original が原稿に {n} 回ある（apply では置き換えない。前後を含めて一意にする）")
        if f.get("fix_type") == "rewrite":
            if not sug.strip():
                errors.append(f"{tag}: rewrite なのに suggestion が空")
            elif norm_ws(sug) == norm_ws(orig):
                errors.append(f"{tag}: suggestion が original と同じ")
            new_nums = numbers_in(sug) - numbers_in(orig)
            derived, bad_calc = computed_numbers(f.get("note", ""), all_nums)
            for x in bad_calc:
                errors.append(f"{tag}: note の計算が合わないか、原稿に無い数値を使っている：{x}")
            missing_draft = {n for n in new_nums if n not in all_nums and n not in derived}
            if missing_draft:
                errors.append(f"{tag}: 修正案に原稿に無い数値がある（捏造の疑い。[TODO] にするか、原稿の数値からの計算なら note に「41.2 - 40.1 = 1.1」の形で書く）：{', '.join(sorted(missing_draft))}")
            elif new_nums - derived:
                warns.append(f"{tag}: 修正案に original に無い数値（原稿の別の場所にはある。出典を note に書く）：{', '.join(sorted(new_nums - derived))}")
            lost = numbers_in(orig) - numbers_in(sug)
            rules_here = [f.get("rule")] + list(f.get("also") or [])
            only_here = {n for n in lost if num_counts.get(n, 0) <= numbers_list(orig).count(n)}
            if only_here:
                warns.append(f"{tag}: 修正案から消える数値が原稿の他の場所に無い（このままでは論文から消える。本文に移す指摘を別に立てる）：{', '.join(sorted(only_here))}")
            if lost - only_here and "B3" not in rules_here:
                warns.append(f"{tag}: original の数値が修正案から消えている：{', '.join(sorted(lost - only_here))}")
            if d["format"] == "tex" and d["lang"] == "en" and re.search(r"[぀-ヿ一-鿿]", sug):
                warns.append(f"{tag}: LaTeX の修正案に日本語がある（pdflatex では通らない。TODO の中身も英語で書く）")
            lost_c = cite_keys(orig) - cite_keys(sug)
            if lost_c:
                warns.append(f"{tag}: 引用キーが修正案から消えている：{', '.join(sorted(lost_c))}")
            p = prose_only(sug)
            if ";" in p:
                warns.append(f"{tag}: 修正案自体にセミコロンがある（A10）")
            if re.search(r":", p) and d["lang"] == "en":
                warns.append(f"{tag}: 修正案自体にコロンがある（A11）")
            if re.search(r"\b\w+(?:n't|'re|'ll|'ve)\b", sug):
                warns.append(f"{tag}: 修正案に短縮形がある（A12）")
            for _, _, s in split_sentences(re.sub(r"\\[A-Za-z]+\*?(?:\[[^\]]*\])?", "", sug), d["lang"]):
                if count_words(s) > 40:
                    warns.append(f"{tag}: 修正案に {count_words(s)} 語の文がある（A14）")
        key = (norm_ws(orig), f.get("rule"))
        if key in seen:
            warns.append(f"{tag}: {seen[key]} と同じ文・同じルールの指摘（1つにまとめる）")
        seen[key] = tag
    for x in errors:
        print("ERROR", x)
    for x in warns:
        print("WARN ", x)
    n_by = {s: sum(1 for f in findings if f.get("severity") == s) for s in SEVERITIES}
    print(f"{'VALID' if not errors else 'INVALID'}: 指摘 {len(findings)} 件（必須 {n_by['must']} / 推奨 {n_by['should']} / 確認 {n_by['query']}）、"
          f"ERROR {len(errors)}、WARN {len(warns)}")
    sys.exit(1 if errors else 0)


# --------------------------------------------------------------------------- report

def loc_key(loc, file_order):
    order = file_order.get("__loc__") or {}
    if loc in order:
        return (0, order[loc])
    m = re.match(r"^(.*?):(\d+)$", loc or "")
    if m:
        f = m.group(1)
        if f not in file_order:
            file_order[f] = len(file_order)
        return (file_order[f], int(m.group(2)))
    m = re.match(r"^p\.(\d+)", loc or "")
    if m:
        return (0, int(m.group(1)))
    m = re.match(r"^[¶表](\d+)", loc or "")
    if m:
        return (0, int(m.group(1)))
    return (999, 0)


def md_quote(s):
    return "\n".join("> " + line if line.strip() else ">" for line in s.strip().splitlines())


def cmd_report(args):
    data = json.loads(Path(args.findings).read_text(encoding="utf-8"))
    scan_meta = {}
    file_order = {}
    if args.scan and Path(args.scan).exists():
        sj = json.loads(Path(args.scan).read_text(encoding="utf-8"))
        scan_meta = sj.get("meta", {})
        file_order["__loc__"] = {x: i for i, x in enumerate(sj.get("loc_order", []))}
    fs = data.get("findings", [])
    n_by = {s: sum(1 for f in fs if f.get("severity") == s) for s in SEVERITIES}
    today = datetime.date.today().isoformat()
    L = [f"# Early Check Review：論文執筆ルール v{VERSION}", "",
         f"- 対象：`{args.draft}`",
         f"- 日付：{today}"]
    if scan_meta:
        L.append(f"- 規模：{scan_meta.get('sentences')} 文・{scan_meta.get('words')} 語（平均 {scan_meta.get('avg_words')} 語/文）")
    L += [f"- 指摘：**必須 {n_by['must']}** / 推奨 {n_by['should']} / 確認 {n_by['query']}", "",
          "## 総評", "", data.get("summary", "").strip(), ""]
    if data.get("skipped_rules"):
        L += ["適用しなかったルール：" + "、".join(data["skipped_rules"]), ""]
    L += ["## セクションごとのルール（B1–B7）", "", "| ルール | 内容 | 判定 | 根拠 |", "|---|---|---|---|"]
    checks = {c.get("rule"): c for c in data.get("checks", [])}
    for r in ["B1", "B2", "B3", "B4", "B5", "B6", "B7"]:
        c = checks.get(r, {})
        L.append(f"| {r} | {RULES[r]} | {STATUS.get(c.get('status'), '（未判定）')} | {(c.get('note') or '').replace('|', '/')} |")
    L.append("")
    claims = data.get("claims", [])
    if claims:
        verdict = {"ok": "✅ 適切", "too_strong": "❌ 強すぎる", "too_weak": "⚠️ 弱すぎる",
                   "missing_scope": "❌ 範囲が無い", "missing_conditions": "❌ 条件が無い", "no_evidence": "❓ 証拠が見当たらない"}
        ev = {"measured": "直接の測定", "replicated": "複数条件で再現", "interpretation": "結果の解釈", "theory": "証明",
              "untested": "未検証", "none": "見当たらない"}
        L += ["## 主張の強さ（A15–A20）：主張の台帳", "", "| 場所 | 主張 | 証拠（出典） | 語 | 判定 |", "|---|---|---|---|---|"]
        for c in claims:
            L.append(f"| `{c.get('location', '')}` | {(c.get('claim') or '')[:160].replace('|', '/')} | {ev.get(c.get('evidence'), c.get('evidence', ''))}"
                     f"{'（' + c['source'] + '）' if c.get('source') else ''} | {c.get('verb', '')} | {verdict.get(c.get('verdict'), c.get('verdict', ''))} |")
        L.append("")
    L += ["## 指摘（原稿の順）", ""]
    order = sorted(fs, key=lambda f: (loc_key(f.get("location"), file_order), f.get("id", "")))
    cur = None
    for f in order:
        sec = f.get("section") or "（節なし）"
        if sec != cur:
            cur = sec
            L += [f"### {sec}", ""]
        sev = SEVERITIES.get(f.get("severity"), f.get("severity"))
        also = f.get("also") or []
        L.append(f"#### {f.get('id', '')} 〔{sev}〕{f.get('rule')} {RULES.get(f.get('rule'), '')} — `{f.get('location', '')}`")
        L.append("")
        if f.get("original"):
            L += [md_quote(f["original"]), ""]
        L += [f"**問題**：{f.get('problem', '').strip()}", ""]
        if f.get("suggestion"):
            if f.get("fix_type") == "rewrite":
                L += ["**修正案**：", "", md_quote(f["suggestion"]), ""]
            else:
                L += [f"**対応**：{f['suggestion'].strip()}", ""]
        if also:
            also_s = "、".join(a + " " + RULES.get(a, "") for a in also)
            L += [f"（同じ修正で解消：{also_s}）", ""]
        if f.get("note"):
            L += [f"*メモ*：{f['note'].strip()}", ""]
    qs = [f for f in order if f.get("severity") == "query"]
    if qs:
        L += ["## 著者への確認", ""]
        for f in qs:
            L.append(f"- **{f.get('id', '')}**（{f.get('rule')}、`{f.get('location', '')}`）：{f.get('problem', '').strip()}")
        L.append("")
    L += ["## ルール別の件数", "", "「ほかの指摘で解消」は、別のルールの指摘（also）の修正案で一緒に直るもの。", "",
          "| ルール | 内容 | 必須 | 推奨 | 確認 | ほかの指摘で解消 |", "|---|---|---|---|---|---|"]
    for r in RULES:
        cnt = {s: sum(1 for f in fs if f.get("rule") == r and f.get("severity") == s) for s in SEVERITIES}
        also_n = sum(1 for f in fs if r in (f.get("also") or []))
        if sum(cnt.values()) or also_n:
            L.append(f"| {r} | {RULES[r]} | {cnt['must'] or ''} | {cnt['should'] or ''} | {cnt['query'] or ''} | {also_n or ''} |")
    L.append("")
    Path(args.output).write_text("\n".join(L), encoding="utf-8")
    print(f"OK: {args.output}（必須 {n_by['must']} / 推奨 {n_by['should']} / 確認 {n_by['query']}）")


# --------------------------------------------------------------------------- apply

def cmd_apply(args):
    data = json.loads(Path(args.findings).read_text(encoding="utf-8"))
    d = load_draft(args.draft)
    if d["format"] not in ("tex", "md", "txt"):
        sys.exit("apply は .tex / .md / .txt の原稿だけに対応します（PDF・Word はレポートを見て手で反映する）")
    sev_ok = {"must", "should"} | ({"query"} if args.include_query else set())
    texts = {f: t for f, t in d["raw"].items()}
    orig_texts = dict(texts)
    applied, skipped = [], []
    base = Path(d["base"])
    all_nums = draft_numbers(d)
    for f in data.get("findings", []):
        if f.get("fix_type") != "rewrite" or f.get("severity") not in sev_ok or f.get("apply") is False:
            continue
        rx = ws_regex(f.get("original", ""))
        if rx is None:
            continue
        derived, _ = computed_numbers(f.get("note", ""), all_nums)
        invented = {n for n in numbers_in(f.get("suggestion", "")) - numbers_in(f.get("original", ""))
                    if n not in all_nums and n not in derived}
        if invented:
            skipped.append((f.get("id"), "修正案に原稿に無い数値がある：" + ", ".join(sorted(invented))))
            continue
        target = None
        m = re.match(r"^(.*?):\d+$", f.get("location", ""))
        cands = list(texts)
        if m:
            pref = [k for k in texts if Path(k).resolve() == (base / m.group(1)).resolve()]
            cands = pref + [k for k in texts if k not in pref]
        hits = [(k, len(rx.findall(texts[k]))) for k in cands]
        hits = [(k, n) for k, n in hits if n]
        if not hits:
            skipped.append((f.get("id"), "原稿に見つからない（前の修正と重なった可能性）"))
            continue
        if len(hits) > 1 or hits[0][1] > 1:
            skipped.append((f.get("id"), "原稿に複数回ある"))
            continue
        target = hits[0][0]
        sug = f["suggestion"]
        texts[target] = rx.sub(lambda _: sug, texts[target], count=1)
        applied.append(f.get("id"))
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    diffs = []
    for k, t in texts.items():
        if t == orig_texts[k]:
            continue
        rel = os.path.relpath(k, base).replace("\\", "/")
        dst = out / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        with open(dst, "w", encoding="utf-8", newline="") as fh:  # 改行コードは元のまま
            fh.write(t)
        diffs.extend(difflib.unified_diff(orig_texts[k].splitlines(keepends=True), t.splitlines(keepends=True),
                                          fromfile=f"a/{rel}", tofile=f"b/{rel}"))
    (out / "changes.diff").write_text("".join(diffs), encoding="utf-8")
    print(f"OK: 反映 {len(applied)} 件 → {out}（元の原稿は変更していない）")
    for fid, why in skipped:
        print(f"SKIP {fid}: {why}")


# --------------------------------------------------------------------------- render

def cmd_render(args):
    try:
        import fitz
    except ImportError:
        sys.exit("PyMuPDF が必要です：python -m pip install pymupdf")
    doc = fitz.open(args.pdf)
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    pages = []
    for part in args.pages.split(","):
        if "-" in part:
            a, b = part.split("-")
            pages += list(range(int(a), int(b) + 1))
        elif part.strip():
            pages.append(int(part))
    for p in pages:
        if 1 <= p <= len(doc):
            pix = doc[p - 1].get_pixmap(dpi=args.dpi)
            fn = out / f"page{p:02d}.png"
            pix.save(str(fn))
            print(f"OK: {fn}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("scan")
    p.add_argument("draft")
    p.add_argument("--ws", required=True)
    p.set_defaults(func=cmd_scan)
    p = sub.add_parser("verify")
    p.add_argument("findings")
    p.add_argument("--draft", required=True)
    p.set_defaults(func=cmd_verify)
    p = sub.add_parser("report")
    p.add_argument("findings")
    p.add_argument("--draft", required=True)
    p.add_argument("--scan")
    p.add_argument("-o", "--output", required=True)
    p.set_defaults(func=cmd_report)
    p = sub.add_parser("apply")
    p.add_argument("findings")
    p.add_argument("--draft", required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--include-query", action="store_true")
    p.set_defaults(func=cmd_apply)
    p = sub.add_parser("render")
    p.add_argument("pdf")
    p.add_argument("--pages", required=True)
    p.add_argument("-o", "--output", required=True)
    p.add_argument("--dpi", type=int, default=110)
    p.set_defaults(func=cmd_render)
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
