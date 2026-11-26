# -*- coding: utf-8 -*-
"""第六著作 v5.11 を組む——v5.10 の make_sixth_work_v5_10.py の型（中身は v5_11_changes.py）。座長・2026-11-26。
- 元は常に公開の置き場のコミット 850fbf0（v5.10 の本文——読むだけの git show）。何度走らせても同じ結果。
- 行の直しは、v5.10 の行の番号で範囲を限り、替える前の字がその行にちょうど一度あることを確かめてから当てる（同じ行の直しは順に）。
- 任意の二文（ご裁定 #190 の 5）は、行の直しの後に、錨の字の直後か行の末尾に足す。
- 日付の行・版の注記・README・目次の台本・K15 の二つの README は、錨の字が全文でちょうど一度あることを確かめてから当てる。
- **書き出し先は置き場の作業木ではなく、本の作業場の paper-v5.11\\staging\\**（改行 LF・BOM なし）。
使い方: python -I -X utf8 make_sixth_work_v5_11.py
"""
import hashlib
import io
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
REPO = r"C:\Users\PC\Desktop\GitHub-Repositories\Co-Creative-Mathematics-Project"
HERE = os.path.dirname(os.path.abspath(__file__))
STAGE = os.path.join(os.path.dirname(HERE), "staging")
SIX = "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition"
P = {
    "JA": SIX + "/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md",
    "EN": SIX + "/EN/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md",
    "CHANGELOG": SIX + "/CHANGELOG.md",
    "README": "README.md",
    "BUILD": ".github/scripts/build.sh",
    "TOY05": "toy-model-verification/05-second-work-steering-and-watching/README.md",
    "TOY06": "toy-model-verification/06-sixth-work-contradiction-and-collapse/README.md",
}
BASE_COMMIT = "850fbf0"
WANT = {"JA": "EBB10FF5BA1C6D62", "EN": "5A015030D80B9C61", "CHANGELOG": "F32DE067FF041664"}


def git(*args):
    return subprocess.run(["git", "-C", REPO] + list(args), capture_output=True, check=True).stdout


base = {k: git("show", BASE_COMMIT + ":" + p).decode("utf-8") for k, p in P.items()}
for k, t in base.items():
    assert "\r" not in t, k + " に CR がある"
for k, w in WANT.items():
    assert hashlib.sha256(base[k].encode("utf-8")).hexdigest().upper().startswith(w), (k, "元の指紋が違う")

sys.path.insert(0, HERE)
import v5_11_changes as C  # noqa: E402


def once(text, old, new, label):
    n = text.count(old)
    assert n == 1, "%s: 錨の字が %d 回（1 回のはず）" % (label, n)
    return text.replace(old, new)


errors = []
out = {}
edited = {"JA": {}, "EN": {}}   # 言葉 → {v5.10 の行: [印]}
for key in ("JA", "EN"):
    L = base[key].split("\n")
    for label, lang, line, a, b in C.ALL_LINE_EDITS:
        if lang != key:
            continue
        s = L[line - 1]
        n = s.count(a)
        if n != 1:
            errors.append("%s: 行 %d に替える前の字が %d 回" % (label, line, n))
            continue
        L[line - 1] = s.replace(a, b)
        edited[key].setdefault(line, []).append(label)
    for label, lang, line, anchor, add in C.K_OPTIONAL:
        if lang != key:
            continue
        s = L[line - 1]
        sep = "" if key == "JA" else " "
        if anchor is None:
            L[line - 1] = s.rstrip() + sep + add
        else:
            if s.count(anchor) != 1:
                errors.append("%s: 行 %d に任意の一文の錨が %d 回" % (label, line, s.count(anchor)))
                continue
            L[line - 1] = s.replace(anchor, anchor + sep + add)
        edited[key].setdefault(line, []).append(label)
    out[key] = "\n".join(L)
if errors:
    print("止めた——%d:" % len(errors))
    print("\n".join(errors))
    sys.exit(1)

# 日付の行と版の注記（版の注記は行を足す——行の直しの後に当てる）
out["JA"] = once(out["JA"], C.JA_DATE_ANCHOR, C.JA_DATE_ANCHOR + C.JA_DATE_ADD, "日 日付の行")
out["EN"] = once(out["EN"], C.EN_DATE_ANCHOR, C.EN_DATE_NEW, "英 日付の行")
out["JA"] = once(out["JA"], C.JA_NOTE_ANCHOR, C.JA_NOTE_ANCHOR + C.JA_NOTE, "日 版の注記")
out["EN"] = once(out["EN"], C.EN_NOTE_ANCHOR, C.EN_NOTE_ANCHOR + C.EN_NOTE, "英 版の注記")
for k, R in (("README", C.README_R), ("BUILD", C.BUILD_R)):
    t = base[k]
    for a, b in R:
        t = once(t, a, b, k)
    out[k] = t
for k in ("TOY05", "TOY06"):
    anchor, add = C.TOY[k]
    out[k] = once(base[k], anchor, anchor + add, k)


# 所の一覧（直した後の行〔直す前の行〕）——版の注記で足した行の分だけ、注記より後の行はずれる
def note_shift(key):
    anchor = C.JA_NOTE_ANCHOR if key == "JA" else C.EN_NOTE_ANCHOR
    at = base[key].split("\n").index(anchor.rstrip("\n")) + 1 if anchor.rstrip("\n") in base[key].split("\n") else None
    if at is None:   # 錨が行の一部のとき
        i = base[key].find(anchor)
        at = base[key].count("\n", 0, i) + 1
    added = (C.JA_NOTE if key == "JA" else C.EN_NOTE).count("\n")
    return at, added


def new_line_no(key, old):
    at, added = note_shift(key)
    return old + added if old > at else old


ja_at, ja_add = note_shift("JA")
en_at, en_add = note_shift("EN")
rows = []
by_k = {}
for k, ja, en, jc, ec in C.PAIRS:
    by_k.setdefault(k, []).append((ja, en, jc, ec))
for k in sorted(by_k, key=lambda x: [int(p) if p.isdigit() else p for p in x.replace("K", "").replace("・", " ").split()]):
    parts = []
    # 二巡目（Gemini 問5【中】）：同じ K の同じ行の組が二つの項目から来る時（71 の器の K21 と一巡目の後の K21 が [1092] を指した）は一つにまとめる
    merged = {}
    for ja, en, jc, ec in by_k[k]:
        a, b = merged.get((ja, en), (False, False))
        merged[(ja, en)] = (a or jc, b or ec)
    for (ja, en), (jc, ec) in sorted(merged.items()):
        jp = "日 L%d〔L%d〕" % (new_line_no("JA", ja), ja) if jc else "日は直さない"
        ep = "英 L%d〔L%d〕" % (new_line_no("EN", en), en) if ec else "英は直さない（もとから同じ強さ）"
        parts.append(jp + "・" + ep)
    rows.append("\n  - %s（%s）" % (k, "／".join(parts)))

sha16 = {k: hashlib.sha256(out[k].encode("utf-8")).hexdigest().upper()[:16] for k in ("JA", "EN")}
cl = base["CHANGELOG"]
assert cl.endswith("- [x] v5.10（JA・EN）の公開（2026-11-25・登録者の許可による）\n"), "CHANGELOG の末尾が想定と違う"
add = (C.CHANGELOG_HEAD + C.CHANGELOG_BODY).replace("@@PLACES@@", "".join(rows)).replace("@@RULING2@@", C.RULING2).replace("@@REVIEW@@", C.REVIEW).replace("@@JA@@", sha16["JA"]).replace("@@EN@@", sha16["EN"])
assert "@@" not in add, "置き換えの残り"
out["CHANGELOG"] = cl + add

for k, p in P.items():
    dst = os.path.join(STAGE, p.replace("/", os.sep))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with io.open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(out[k])
    print("%-9s %s 行 %d → %d  SHA-256 %s" % (k, p.split("/")[-1], base[k].count("\n"), out[k].count("\n"),
                                              hashlib.sha256(out[k].encode("utf-8")).hexdigest().upper()))
print("行の直し 日 %d・英 %d（行の数 日 %d・英 %d）・任意の二文 %d・注記で足した行 日 %d・英 %d" % (
    sum(1 for x in C.ALL_LINE_EDITS if x[1] == "JA"), sum(1 for x in C.ALL_LINE_EDITS if x[1] == "EN"),
    len(edited["JA"]), len(edited["EN"]), len(C.K_OPTIONAL), ja_add, en_add))
