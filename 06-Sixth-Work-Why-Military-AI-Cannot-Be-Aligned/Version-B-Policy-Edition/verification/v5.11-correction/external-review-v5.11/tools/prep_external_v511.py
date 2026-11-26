# -*- coding: utf-8 -*-
"""論文 v5.11 の系統外の検分に渡す資料を組む（上書きしない——S4 の prep_external_s4.py の型）。座長・2026-11-26（ご裁定 #224 ②）。
資料 1：直した行の、直す前（v5.10——公開の置き場の 850fbf0）と直した後（v5.11——paper-v5.11\\staging\\）の字（日英）と、その行の前後の一行（替えていない行）。
資料 2：v5.11 の版の注記（日英）と CHANGELOG の v5.11 の項。
資料 3：確信度台帳（日 v5.11 の [0113]〜[0130] にあたる塊）と、条件付き制御不能性定理の文（日英——替えていない）。
資料 4：一次の足場の要約（71 の §1 の表と、K28・K33 の頁の照らしの記録）。
著者の名（字で書かず符号で持つ）と著者の公開の置き場の名を「〔著者〕」に、内部の呼び名を「座長」に替え、残りが 0 であることを器で確かめる。
--measure を付けると、書かずに大きさだけを出す。
使い方: python -I -X utf8 prep_external_v511.py [--measure]
"""
import hashlib
import io
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # paper-v5.11\external-review-v5.11
V511 = os.path.dirname(BASE)
ROOT = os.path.dirname(V511)
MAT, DS = os.path.join(BASE, "materials"), os.path.join(BASE, "deepseek")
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


def git_show(p):
    return subprocess.run(["git", "-C", REPO, "show", "850fbf0:" + p], capture_output=True, check=True).stdout.decode("utf-8")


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


base = {"JA": git_show(PJ).split("\n"), "EN": git_show(PE).split("\n")}
stage = {"JA": io.open(os.path.join(V511, "staging", *PJ.split("/")), encoding="utf-8").read().split("\n"),
         "EN": io.open(os.path.join(V511, "staging", *PE.split("/")), encoding="utf-8").read().split("\n")}
assert sha("\n".join(base["JA"]).encode("utf-8")).startswith("EBB10FF5BA1C6D62")
at = {k: next(i for i, s in enumerate(base[k], 1) if s.endswith((C.JA_NOTE_ANCHOR if k == "JA" else C.EN_NOTE_ANCHOR).rstrip("\n"))) for k in ("JA", "EN")}


def nl(k, n):
    return n if n <= at[k] else n + 2


# 直した行（K ごと）——v5.10 の行の番号
pairs = {}
for label, lang, line, a, b in C.ALL_LINE_EDITS + [(l, g, n, None, None) for l, g, n, _x, _y in C.K_OPTIONAL]:
    k = label.split(" ")[0]
    pairs.setdefault(k, {"JA": set(), "EN": set()})[lang].add(line)
order = sorted(pairs, key=lambda x: int(re.match(r"K(\d+)", x).group(1)))
m1 = ["# 資料 1：v5.11 の直し——直す前（v5.10）と直した後（v5.11）の字（日英）\n",
      "- 印 K は直しの候補の番号（資料 2 の CHANGELOG の項の番号と同じ）。[日 NNNN]／[英 NNNN] は v5.10 の行の番号。\n",
      "- 各行の前後の一行（「前の行」「次の行」）は、替えていない行（文脈のため）。直した行が続く時は、前後の行を省く。\n"]
for k in order:
    m1.append("\n## %s\n" % k)
    for lang, tag in (("JA", "日"), ("EN", "英")):
        lines = sorted(pairs[k][lang])
        for n in lines:
            m1.append("\n### [%s %04d]\n" % (tag, n))
            if n - 1 not in lines and n > 1 and base[lang][n - 2].strip():
                m1.append("- 前の行（替えていない）：%s\n" % base[lang][n - 2].strip())
            m1.append("- **直す前（v5.10）**：%s\n" % base[lang][n - 1].strip())
            m1.append("- **直した後（v5.11）**：%s\n" % stage[lang][nl(lang, n) - 1].strip())
            if n + 1 not in lines and n < len(base[lang]) and base[lang][n].strip():
                m1.append("- 次の行（替えていない）：%s\n" % base[lang][n].strip())
cl = io.open(os.path.join(V511, "staging", *PC.split("/")), encoding="utf-8").read()
m2 = ["# 資料 2：v5.11 の版の注記（日英）と CHANGELOG の v5.11 の項\n\n## 版の注記（日本語版）\n\n", C.JA_NOTE.strip("\n"), "\n\n## 版の注記（英語版）\n\n",
      C.EN_NOTE.strip("\n"), "\n\n## CHANGELOG の v5.11 の項\n\n", cl[cl.index("## v5.11（"):]]
TH = {"JA": next(i for i, s in enumerate(base["JA"], 1) if s.startswith("> **条件付き制御不能性定理：**")),
      "EN": next(i for i, s in enumerate(base["EN"], 1) if s.startswith("> **Conditional Uncontrollability Theorem:**"))}
m3 = ["# 資料 3：確信度台帳（日本語版 v5.11）と、条件付き制御不能性定理の文（日英——v5.11 で替えていない）\n\n## 確信度台帳（v5.10 の [0113]〜[0130]・v5.11 の同じ行）\n\n"]
m3 += ["[%04d] %s\n" % (i, stage["JA"][nl("JA", i) - 1]) for i in range(113, 131)]
m3 += ["\n## 定理の文（日 [%04d]）\n\n%s\n\n## 定理の文（英 [%04d]）\n\n%s\n" % (TH["JA"], base["JA"][TH["JA"] - 1], TH["EN"], base["EN"][TH["EN"] - 1])]
k71 = io.open(os.path.join(ROOT, "71-paper-K21-K24-proposals.md"), encoding="utf-8").read()
t71 = k71[k71.index("## 1　一次の足場（要の字だけ）"):k71.index("## 2　直しの案（行ごと）")]
pc = io.open(os.path.join(V511, "02-primary-checks.md"), encoding="utf-8").read()
pc = pc[pc.index("## K28"):pc.rindex("本記録のいかなる記述も")]
m4 = ["# 資料 4：一次の足場の要約（座長が一次の資料を開いて書いた要約——一次の資料そのものではない）\n\n", t71, "\n", pc]
rq = io.open(os.path.join(BASE, "request-src.md"), encoding="utf-8").read() if os.path.exists(os.path.join(BASE, "request-src.md")) else "（頼みの文はまだ）"
texts = {"01-changes.md": "".join(m1), "02-note-and-changelog.md": "".join(m2), "03-ledger-and-theorem.md": "".join(m3), "04-primary-basis.md": "".join(m4), "request.md": rq}
red, counts = {}, {}
for k, t in texts.items():
    red[k], counts[k] = redact(t, k)
msg = "以下に、資料が四つあり、その後に検分のお願いがあります。\n\n"
for i, k in enumerate(["01-changes.md", "02-note-and-changelog.md", "03-ledger-and-theorem.md", "04-primary-basis.md"], 1):
    msg += "===== 資料 %d ここから =====\n\n%s\n===== 資料 %d ここまで =====\n\n" % (i, red[k], i)
msg += "===== 検分のお願い ここから =====\n\n" + red["request.md"] + "\n===== 検分のお願い ここまで =====\n"
print(json.dumps({"chars": {k: len(v) for k, v in red.items()}, "message_chars": len(msg), "redaction": counts, "K": len(order)}, ensure_ascii=False))
if MEASURE:
    sys.exit(0)
assert counts["request.md"] == 0
os.makedirs(MAT, exist_ok=True)
os.makedirs(DS, exist_ok=True)
out = {k: write_x(os.path.join(MAT, k), red[k]) for k in texts}
mm = write_x(os.path.join(DS, "message-v1.txt"), msg)
man = {"base": "850fbf0", "staging_ja_sha256": sha("\n".join(stage["JA"]).encode("utf-8")), "staging_en_sha256": sha("\n".join(stage["EN"]).encode("utf-8")),
       "redaction": counts, "files": {k: {"sha256": v[0], "chars": v[1], "bytes": v[2]} for k, v in out.items()},
       "deepseek/message-v1.txt": {"sha256": mm[0], "chars": mm[1], "bytes": mm[2]}}
with io.open(os.path.join(MAT, "manifest.json"), "x", encoding="utf-8", newline="\n") as f:
    json.dump(man, f, ensure_ascii=False, indent=1)
print(json.dumps({k: man[k] for k in ("redaction", "deepseek/message-v1.txt")}, ensure_ascii=False, indent=1))
