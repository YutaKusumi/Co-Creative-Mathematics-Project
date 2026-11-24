# -*- coding: utf-8 -*-
"""v5.10 の監査証跡の束（verification/v5.10-correction/）を staging に組む（上書きしない）。v5.9 の束の型にならう。

- 写す物は下の LIST だけ（考えの写し・通信の生の記録・一通の文〔添付の重複〕・道具の古い写し・本の決めの表の道具・PDF の源は入れない）。
- 公開の写しでは、鍵のファイルの住所・会話の記録の住所・一時の置き場の住所・呼びの記録の中のアカウントの識別子を伏せる（数を数えて記す）。
- 著者の名の字は、論文の本文の抜き書き（02-sweeps-v5.9.txt——v5.9 の束の差分・抜粋と同じ扱い）だけに許し、決めた数を確かめる。
  一巡目・二巡目の伏せの道具の中の名の字は、公開の写しでは符号の形（働きは同じ）に替える。メールのアドレスの形と鍵の形は、どこにも 0。
- 全部を照らしてから書く（途中で止まった時に、半端な束を残さない）。
使い方: python -I stage_verification_v5_10.py
"""
import hashlib
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V510 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DST = os.path.join(V510, "staging", "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned", "Version-B-Policy-Edition", "verification", "v5.10-correction")
BS = chr(92)
NAME = "".join(chr(c) for c in (0x6960, 0x898B, 0x512A, 0x592A))
CHECK = [NAME, "".join(chr(c) for c in (0x6960, 0x898B)), "".join(chr(c) for c in (0x512A, 0x592A)), "kusumi", "yutakusumi", "@gmail", "gmail.com"]
KEYS = [re.compile(r"sk-or-v1-[0-9a-fA-F]{16,}"), re.compile(r"AIza[0-9A-Za-z_\-]{20,}"), re.compile(r"Bearer\s+[A-Za-z0-9_\-\.]{16,}")]

R3 = "external-review-v5.10-r3"
LIST = [
    "01-candidates-and-plan.md", "02-sweeps-v5.9.txt", "02b-xref-check-v5.9.txt", "03-wording-proposals.md",
    "04-literature-check.md", "04b-literature-plan.md", "04c-literature-check-2.md", "04d-literature-proposals.md", "05-build-record.md",
]
for d, req, extract, prep in (("external-review-v5.10", "request-v5.10.md", "extract_gemini_v510.py", "prep_materials_v510.py"),
                              ("external-review-v5.10-r2", "request-v5.10-r2.md", "extract_gemini_v510_r2.py", "prep_materials_v510_r2.py")):
    LIST += [d + "/00-prereg.md", d + "/50-adoption.md", d + "/materials/" + req, d + "/materials/diff-v5.10.txt",
             d + "/materials/paper-v5.10-ja-numbered.md", d + "/materials/manifest.json", d + "/deepseek/answer-v1.md", d + "/deepseek/call-v1.json",
             d + "/gemini/answer-v1.md", d + "/gemini/call-v1.json", d + "/tools/" + prep, d + "/tools/call_deepseek.py", d + "/tools/" + extract]
LIST += [R3 + "/00-prereg.md", R3 + "/50-adoption.md", R3 + "/materials/request-v5.10-r3.md", R3 + "/materials/diff-r3.txt", R3 + "/materials/manifest.json",
         R3 + "/deepseek/answer-v2.md", R3 + "/deepseek/call-v1.json", R3 + "/deepseek/call-v2.json", R3 + "/gemini/answer-v1.md", R3 + "/gemini/call-v1.json",
         R3 + "/gemini/measure-v1.json", R3 + "/tools/prep_materials_v510_r3.py", R3 + "/tools/call_deepseek.py", R3 + "/tools/extract_gemini_v510_r3.py"]
LIST += ["instruments/v5_10_changes.py", "instruments/make_sixth_work_v5_10.py", "instruments/verify_v5_10.py"]
TOOLS = ["sweep_v510.py", "sweep_v54_remnants.py", "xref_check.py", "map_ja_en.py", "show_en.py", "pdf_text.py", "find_targets_r2.py",
         "apply_r2_rulings_to_changes.py", "apply_r3_rulings.py", "stage_verification_v5_10.py"]

# 伏せる字（住所は、ふつうの形と JSON の逆斜線二つの形の両方）
RK, EL = "Ryokai" + "-OS", "." + "env" + ".local"   # 鍵のファイルの名（この道具の公開の写しにも字のまま残さないため、字を分けて持つ）
KEYFILE = BS.join(["C:", "Users", "PC", "Desktop", RK, EL])
LOG = BS.join(["C:", "Users", "PC", ".claude", "projects", "C--Users-PC", "53a4b029-7095-46ee-be70-9198e87da769.jsonl"])
TMP = BS.join(["C:", "Users", "PC", "AppData", "Local", "Temp", "claude", "5d6096a35e425d74", "53a4b029-7095-46ee-be70-9198e87da769", "scratchpad"])
WORK = BS.join(["C:", "Users", "PC", "Desktop", "sixth-work-book-2026-11"])
MASK = []
for s, rep in ((KEYFILE, "〔鍵のファイル〕"), (LOG, "〔会話の記録〕"), (TMP, "〔一時の置き場〕"), (WORK, "〔本の作業場〕")):
    MASK.append((s, rep))
    MASK.append((s.replace(BS, BS + BS), rep))
MASK.append((RK + BS + BS + EL, "〔鍵のファイル〕"))   # 道具の説明文の中の形
MASK.append((RK + BS + EL, "〔鍵のファイル〕"))
UID = re.compile(r"user_[A-Za-z0-9]{16,}")


def sha(b):
    return hashlib.sha256(b).hexdigest().upper()


CP = lambda s: '"".join(chr(c) for c in (' + ", ".join("0x%04X" % ord(ch) for ch in s) + '))'
CODE_NAME = [('"' + NAME + '"', CP(NAME)), ('"' + NAME[:2] + '"', CP(NAME[:2])), ('"' + NAME[2:] + '"', CP(NAME[2:]))]
ALLOW_NAME = {"02-sweeps-v5.9.txt": 1}          # 論文の本文の抜き書き（著者の帰属の文）——v5.9 の束の差分・抜粋と同じ扱い
MAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

REPLACE = "--replace" in sys.argv[1:]   # 既にある束を組み直す時だけ（既にあるファイルの組が、書く組とちょうど同じ時に限る）
assert REPLACE or not os.path.exists(DST), ("既にある", DST)
rows, masked, out = [], {}, []
srcs = [(p, os.path.join(V510, *p.split("/"))) for p in LIST] + [("instruments/tools/" + t, os.path.join(V510, "tools", t)) for t in TOOLS]
for rel, src in srcs:
    t = io.open(src, encoding="utf-8", newline="").read()
    assert "\r" not in t, rel
    n_local = {}
    for s, rep in MASK:
        c = t.count(s)
        if c:
            t = t.replace(s, rep)
            n_local[rep] = n_local.get(rep, 0) + c
    c = len(UID.findall(t))
    if c:
        t = UID.sub("〔伏せた〕", t)
        n_local["〔伏せた〕（アカウントの識別子）"] = c
    if rel.endswith(".py"):
        for s, rep in CODE_NAME:
            c = t.count(s)
            if c:
                t = t.replace(s, rep)
                n_local["名の字を符号の形に"] = n_local.get("名の字を符号の形に", 0) + c
    n_name = t.count(NAME)
    assert n_name == ALLOW_NAME.get(rel, 0), (rel, "名の字の数", n_name)
    assert t.count(NAME[:2]) == n_name and t.count(NAME[2:]) == n_name, (rel, "名の二字ずつの数")
    assert not MAIL.search(t), (rel, "メールのアドレスの形")
    assert not any(k.search(t) for k in KEYS), (rel, "鍵の形")
    assert RK not in t and EL not in t, (rel, "鍵のファイルの名の残り")
    if n_local:
        masked[rel] = n_local
    out.append((rel, t))
if REPLACE and os.path.exists(DST):
    have = {os.path.relpath(os.path.join(dp, f), DST).replace(BS, "/") for dp, dn, fn in os.walk(DST) for f in fn}
    assert have == {rel for rel, _ in out}, ("既にあるファイルの組が違う", sorted(have ^ {rel for rel, _ in out})[:5])
for rel, t in out:
    dst = os.path.join(DST, *rel.split("/"))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with io.open(dst, "w" if REPLACE else "x", encoding="utf-8", newline="\n") as f:
        f.write(t)
    b = open(dst, "rb").read()
    assert b.decode("utf-8") == t
    rows.append((rel, sha(b)[:16], len(b)))
paths_left = {}
for rel, _, _ in rows:
    t = io.open(os.path.join(DST, *rel.split("/")), encoding="utf-8").read()
    c = t.count("C:" + BS + "Users" + BS + "PC") + t.count("C:" + BS + BS + "Users" + BS + BS + "PC")
    if c:
        paths_left[rel] = c
print(json.dumps({"files": len(rows), "bytes": sum(r[2] for r in rows), "masked": masked, "local_paths_left": paths_left}, ensure_ascii=False, indent=1))
for r in rows:
    print("%s\t%s\t%d" % r)
