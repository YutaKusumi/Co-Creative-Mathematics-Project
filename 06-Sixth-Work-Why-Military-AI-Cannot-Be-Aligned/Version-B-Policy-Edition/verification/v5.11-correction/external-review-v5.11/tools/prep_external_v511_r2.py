# -*- coding: utf-8 -*-
"""論文 v5.11 の系統外の検分の二巡目に渡す資料を組む（上書きしない）。座長・2026-11-26（事前登録 §5——一巡目の後に直した所だけ）。
資料 1：一巡目の後に替えた行——一巡目に見せた字（materials\\01-changes.md の「直した後」）と今の字（staging）が違う行と、一巡目に見せていない新しく替えた行。
        各行に、直す前（v5.10）・一巡目の字（あれば）・今の字を並べる。
資料 2：今の版の注記（日英）と CHANGELOG の v5.11 の項。
資料 3：一巡目の所見の扱い（座長の採否の表——`50-adoption.md` の §1・§2）。
伏せは一巡目と同じ（著者の名・著者の公開の置き場の名・内部の呼び名——残り 0 を器で確かめる）。
使い方: python -I -X utf8 prep_external_v511_r2.py [--measure]
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V511 = os.path.dirname(BASE)
MAT2, DS = os.path.join(BASE, "materials-r2"), os.path.join(BASE, "deepseek")
REPO = r"C:\Users\PC\Desktop\GitHub-Repositories\Co-Creative-Mathematics-Project"
SIX = "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition"
PJ, PE, PC = SIX + "/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md", SIX + "/EN/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md", SIX + "/CHANGELOG.md"
NAME = "".join(chr(c) for c in (0x6960, 0x898B, 0x512A, 0x592A))
INNER = "".join(chr(c) for c in (0x89B3, 0x6148))
CHECK = [NAME, NAME[:2], NAME[2:], "kusumi", "yutakusumi", "@gmail", "gmail.com", INNER, "".join(chr(c) for c in (0x5982, 0x6765))]
MEASURE = "--measure" in sys.argv
sys.path.insert(0, os.path.join(V511, "instruments"))
import v5_11_changes as C  # noqa: E402


def sha(b):
    return hashlib.sha256(b).hexdigest().upper()


def write_x(path, text):
    with io.open(path, "x", encoding="utf-8", newline="\n") as f:
        f.write(text)
    b = open(path, "rb").read()
    assert b.decode("utf-8") == text
    return sha(b), len(text), len(b)


def redact(t, what):
    n = t.count(NAME)
    t = t.replace(NAME, "〔著者〕")
    pat = re.compile("yutakusumi", re.IGNORECASE)
    n2 = len(pat.findall(t))
    t = pat.sub("〔著者〕", t)
    n3 = t.count(INNER + "（座長）") + t.count(INNER)
    t = t.replace(INNER + "（座長）", "座長").replace(INNER, "座長")
    left = [w for w in CHECK if w.lower() in t.lower()]
    assert not left, (what, "伏せの残り", left)
    return t, n + n2 + n3


base = {"JA": subprocess.run(["git", "-C", REPO, "show", "850fbf0:" + PJ], capture_output=True, check=True).stdout.decode("utf-8").split("\n"),
        "EN": subprocess.run(["git", "-C", REPO, "show", "850fbf0:" + PE], capture_output=True, check=True).stdout.decode("utf-8").split("\n")}
stage = {"JA": io.open(os.path.join(V511, "staging", *PJ.split("/")), encoding="utf-8").read().split("\n"),
         "EN": io.open(os.path.join(V511, "staging", *PE.split("/")), encoding="utf-8").read().split("\n")}
at = {k: next(i for i, s in enumerate(base[k], 1) if s.endswith((C.JA_NOTE_ANCHOR if k == "JA" else C.EN_NOTE_ANCHOR).rstrip("\n"))) for k in ("JA", "EN")}


def nl(k, n):
    return n if n <= at[k] else n + 2


# 一巡目に見せた字（materials\01-changes.md の「直した後（v5.11）」）
r1 = io.open(os.path.join(BASE, "materials", "01-changes.md"), encoding="utf-8").read()
R1 = {}
cur = None
for ln in r1.split("\n"):
    m = re.match(r"^### \[(日|英) (\d{4})\]$", ln)
    if m:
        cur = ("JA" if m.group(1) == "日" else "EN", int(m.group(2)))
        continue
    if cur and ln.startswith("- **直した後（v5.11）**："):
        R1[cur] = ln[len("- **直した後（v5.11）**："):]
lines = {}
for label, lang, line, a, b in C.ALL_LINE_EDITS + [(l, g, n, None, None) for l, g, n, _x, _y in C.K_OPTIONAL]:
    lines.setdefault((lang, line), set()).add(label.split(" ")[0])
changed, new = [], []
for (lang, line), ks in sorted(lines.items(), key=lambda x: (x[0][0] != "JA", x[0][1])):
    now, _ = redact(stage[lang][nl(lang, line) - 1].strip(), "staging")
    if (lang, line) not in R1:
        new.append((lang, line, ks, now))
    elif R1[(lang, line)] != now:
        changed.append((lang, line, ks, R1[(lang, line)], now))
m1 = ["# 資料 1：一巡目の後に替えた行（日英）\n",
      "- [日 NNNN]／[英 NNNN] は v5.10 の行の番号。印 K は直しの候補の番号。\n",
      "- 「一巡目の字」は一巡目の資料 1 に載せた字、「今の字」は二巡目の版の字。\n",
      "- 一巡目に替えた行のうち、ここに無い行は、一巡目の字のまま替えていない。\n",
      "\n## A　一巡目の字から替えた行（%d）\n" % len(changed)]
for lang, line, ks, a, b in changed:
    m1.append("\n### [%s %04d]（%s）\n" % ("日" if lang == "JA" else "英", line, "・".join(sorted(ks))))
    m1.append("- 直す前（v5.10）：%s\n" % redact(base[lang][line - 1].strip(), "base")[0])
    m1.append("- **一巡目の字**：%s\n" % a)
    m1.append("- **今の字**：%s\n" % b)
m1.append("\n## B　一巡目の後に新しく替えた行（%d）\n" % len(new))
for lang, line, ks, b in new:
    m1.append("\n### [%s %04d]（%s）\n" % ("日" if lang == "JA" else "英", line, "・".join(sorted(ks))))
    m1.append("- 直す前（v5.10）：%s\n" % redact(base[lang][line - 1].strip(), "base")[0])
    m1.append("- **今の字**：%s\n" % b)
cl = io.open(os.path.join(V511, "staging", *PC.split("/")), encoding="utf-8").read()
m2 = ["# 資料 2：今の版の注記（日英）と CHANGELOG の v5.11 の項\n\n## 版の注記（日本語版）\n\n", C.JA_NOTE.strip("\n"), "\n\n## 版の注記（英語版）\n\n",
      C.EN_NOTE.strip("\n"), "\n\n## CHANGELOG の v5.11 の項\n\n", cl[cl.index("## v5.11（"):]]
ad = io.open(os.path.join(BASE, "50-adoption.md"), encoding="utf-8").read()
m3 = ["# 資料 3：一巡目の所見の扱い（座長の採否の表——①直した ②直さない〔理由〕③著者に伺った）\n\n",
      ad[ad.index("## 1　Gemini"):ad.index("## 3　直した後")],
      "\n## 著者のご判断（一巡目の ③ の四つ）\n\n- K28：書誌の題と住所を頁に合わせる。\n- K21 [1092]：[0736] と同じ読みの足場の断りを足す。\n"
      "- [0661] の git の項：以前の版・まれな事例の限定を足す。\n- β > 1 だけで崩れを引く要約の行：台帳の前書きの ◐ の定めだけ v5.11 で広げ、要約の行は次の版でそろえる。\n"]
rq = io.open(os.path.join(BASE, "request-r2-src.md"), encoding="utf-8").read() if os.path.exists(os.path.join(BASE, "request-r2-src.md")) else "（頼みの文はまだ）"
texts = {"01-r2-changes.md": "".join(m1), "02-note-and-changelog.md": "".join(m2), "03-r1-adoption.md": "".join(m3), "request-r2.md": rq}
red, counts = {}, {}
for k, t in texts.items():
    red[k], counts[k] = redact(t, k)
msg = "以下に、資料が三つあり、その後に検分のお願いがあります。\n\n"
for i, k in enumerate(["01-r2-changes.md", "02-note-and-changelog.md", "03-r1-adoption.md"], 1):
    msg += "===== 資料 %d ここから =====\n\n%s\n===== 資料 %d ここまで =====\n\n" % (i, red[k], i)
msg += "===== 検分のお願い ここから =====\n\n" + red["request-r2.md"] + "\n===== 検分のお願い ここまで =====\n"
print(json.dumps({"changed": len(changed), "new": len(new), "chars": {k: len(v) for k, v in red.items()}, "message_chars": len(msg), "redaction": counts}, ensure_ascii=False))
if MEASURE:
    sys.exit(0)
os.makedirs(MAT2, exist_ok=True)
out = {k: write_x(os.path.join(MAT2, k), red[k]) for k in texts}
mm = write_x(os.path.join(DS, "message-v2.txt"), msg)
man = {"staging_ja_sha256": sha("\n".join(stage["JA"]).encode("utf-8")), "staging_en_sha256": sha("\n".join(stage["EN"]).encode("utf-8")),
       "changed_after_r1": len(changed), "new_after_r1": len(new), "redaction": counts,
       "files": {k: {"sha256": v[0], "chars": v[1], "bytes": v[2]} for k, v in out.items()},
       "deepseek/message-v2.txt": {"sha256": mm[0], "chars": mm[1], "bytes": mm[2]}}
with io.open(os.path.join(MAT2, "manifest.json"), "x", encoding="utf-8", newline="\n") as f:
    json.dump(man, f, ensure_ascii=False, indent=1)
print(json.dumps({k: man[k] for k in ("changed_after_r1", "new_after_r1", "deepseek/message-v2.txt")}, ensure_ascii=False, indent=1))
