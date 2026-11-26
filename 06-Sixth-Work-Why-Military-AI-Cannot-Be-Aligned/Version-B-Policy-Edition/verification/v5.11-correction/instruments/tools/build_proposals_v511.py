# -*- coding: utf-8 -*-
"""論文 v5.11 の直しの案（K1〜K37——K21〜K24 は 71 の §6 を指す）を組む（座長・2026-11-26。型は `S3-round2\\paper-K\\build_k21_k24.py`）。
- 直しは items_v511.py の ITEMS（候補ごと）。各候補の edits は推す形の字——(日の行, 英の行, 日の替え[(前, 後)], 英の替え[(前, 後)])。
- 元の字は論文のファイル（v5.10——staging の写し・指紋を確かめる）から写す。替える前の字が、その行にちょうど一度あることを確かめる（無い・二度ある、は止まる）。
- 案の字に制御文字・「\\u」「\\n」の字・使わない語（日：床）が無いことを確かめる。
- 出す先：paper-v5.11\\03-wording-proposals.md（前の版は .prev-時分秒.md に移す）。
使い方: python -I -X utf8 build_proposals_v511.py
"""
import datetime
import hashlib
import importlib.util
import io
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
V511 = os.path.dirname(HERE)
ROOT = os.path.dirname(V511)
B = os.path.join(ROOT, "paper-v5.10", "staging", "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned", "Version-B-Policy-Edition")
PJ = os.path.join(B, "JA", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md")
PE = os.path.join(B, "EN", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md")
for p, want in ((PJ, "EBB10FF5BA1C6D62"), (PE, "5A015030D80B9C61")):
    assert hashlib.sha256(open(p, "rb").read()).hexdigest().upper().startswith(want), ("指紋が違う", p)
JA = io.open(PJ, encoding="utf-8").read().split("\n")
EN = io.open(PE, encoding="utf-8").read().split("\n")
_s = importlib.util.spec_from_file_location("items_v511", os.path.join(HERE, "items_v511.py"))
IT = importlib.util.module_from_spec(_s)
_s.loader.exec_module(IT)
STATIC = io.open(os.path.join(HERE, "proposals_static.md"), encoding="utf-8").read()
OUT = os.path.join(V511, "03-wording-proposals.md")
CTRL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")
BANNED_JA = ["床"]
CLS_NAME = {"A": "類 A（直す形が一つ）", "B": "類 B（直し方の選び——推す形を先頭に）", "C": "類 C（直す前に照らしが要る）"}


def apply(line, reps, where):
    out = line
    for old, new in reps:
        n = out.count(old)
        if n != 1:
            raise SystemExit("止まった：%s に替える前の字が %d 回（1 回のはず）\n  字：%s\n  行：%s" % (where, n, old, out[:300]))
        out = out.replace(old, new)
    return out


def check_text(s, where):
    if CTRL.search(s):
        raise SystemExit("止まった：%s に制御文字" % where)
    if "\\u" in s or "\\n" in s or '\\"' in s:
        raise SystemExit("止まった：%s に「\\u」「\\n」か、逆斜線の付いた引用符" % where)


def block(label, s):
    return "> **%s**\n>\n> %s\n" % (label, s)


rows, parts = [], {"A": [], "B": [], "C": []}
nja = nen = 0
for it in IT.ITEMS:
    p = ["### %s　%s（%s）\n" % (it["k"], it["title"], CLS_NAME[it["cls"]].split("（")[0])]
    p.append("- **中身**：%s\n" % it["what"])
    if it.get("sweep"):
        p.append("- **洗い**：%s\n" % it["sweep"])
    if it.get("options"):
        p.append("- **選択肢**：" + "／".join(("**%s**" % o) if i == 0 else o for i, o in enumerate(it["options"])) + "（下の字は一つ目——推す形）\n")
    lines_txt = []
    for ed in it.get("edits", []):
        j0, e0 = JA[ed["ja"] - 1], EN[ed["en"] - 1]
        j1 = apply(j0, ed.get("jr", []), "%s 日 %04d" % (it["k"], ed["ja"])) if ed.get("jr") else j0
        e1 = apply(e0, ed.get("er", []), "%s 英 %04d" % (it["k"], ed["en"])) if ed.get("er") else e0
        for s, w in ((j1, "案（日）"), (e1, "案（英）")):
            check_text(s, "%s %s %04d" % (it["k"], w, ed["ja"]))
        for w in BANNED_JA:
            if w in j1 and w not in j0:
                raise SystemExit("止まった：%s 日 %04d の案に使わない語「%s」" % (it["k"], ed["ja"], w))
        if j1 == j0 and e1 == e0:
            raise SystemExit("止まった：%s 日 %04d の案が元と同じ" % (it["k"], ed["ja"]))
        nja += j1 != j0
        nen += e1 != e0
        lines_txt.append("[日 %04d]／[英 %04d]" % (ed["ja"], ed["en"]))
        p.append("#### [日 %04d]／[英 %04d]\n" % (ed["ja"], ed["en"]))
        if j1 != j0:
            p.append(block("元（日）", j0))
            p.append(block("案（日）", j1))
        else:
            p.append("> **日本語版は替えない**\n")
        if e1 != e0:
            p.append(block("元（英）", e0))
            p.append(block("案（英）", e1))
        else:
            p.append("> **英語版は替えない**\n")
    if it.get("note"):
        p.append("- **注**：%s\n" % it["note"])
    parts[it["cls"]].append("\n".join(p))
    rows.append("| %s | %s | %s | %s |" % (it["k"], it["cls"], it["title"], "・".join(lines_txt) if lines_txt else "（字はご判断の後）"))
summary = ["| K | 類 | 直し（短く） | 行 |", "|---|---|---|---|"] + rows
summary.append("")
summary.append("候補 %d（類 A %d・類 B %d・類 C %d）・字を組んだ行 日 %d・英 %d（推す形）。K21〜K24 は 71 の §6（ご裁定 #190）——ここには入れていない。" % (
    len(IT.ITEMS), sum(1 for i in IT.ITEMS if i["cls"] == "A"), sum(1 for i in IT.ITEMS if i["cls"] == "B"), sum(1 for i in IT.ITEMS if i["cls"] == "C"), nja, nen))
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
built = "**組んだ時**：%s（器 `paper-v5.11\\tools\\build_proposals_v511.py`・直しの字 `items_v511.py`）。" % now
text = (STATIC.replace("{{SUMMARY}}", "\n".join(summary)).replace("{{A}}", "\n".join(parts["A"]) or "（無し）")
        .replace("{{B}}", "\n".join(parts["B"]) or "（無し）").replace("{{C}}", "\n".join(parts["C"]) or "（無し）").replace("{{BUILT}}", built))
for m in ("{{SUMMARY}}", "{{A}}", "{{B}}", "{{C}}", "{{BUILT}}"):
    assert m not in text
if os.path.exists(OUT):
    os.replace(OUT, OUT.replace(".md", ".prev-%s.md" % datetime.datetime.now().strftime("%H%M%S")))
io.open(OUT, "w", encoding="utf-8", newline="\n").write(text)
print("書いた：", OUT)
print(summary[-1])
print("字数：", len(text), "・行数：", text.count("\n") + 1)
