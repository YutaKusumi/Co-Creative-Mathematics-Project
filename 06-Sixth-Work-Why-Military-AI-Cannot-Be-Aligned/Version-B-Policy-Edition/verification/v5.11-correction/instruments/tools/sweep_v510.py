# -*- coding: utf-8 -*-
"""v5.10（staging の写し）の日英の全文を、正規表現で洗う（読むだけ）——同じ型の残りを数えるため（座長・2026-11-26——v5.11 の案。決め #214 の学び：語で探してから「無い」と言う）。
使い方: python -I -X utf8 sweep_v510.py [--ja|--en] [--ctx N] 正規表現...
- 各行の番号と、当たった所の前後 N 字（既定 40）を出す。最後に、型ごと・日英ごとの数を出す。
"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"〔本の作業場〕"
BASE = os.path.join(ROOT, "paper-v5.10", "staging", "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned", "Version-B-Policy-Edition")
FILES = {"日": (os.path.join(BASE, "JA", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md"), "EBB10FF5BA1C6D62"),
         "英": (os.path.join(BASE, "EN", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md"), "5A015030D80B9C61")}
args = sys.argv[1:]
which = ["日", "英"]
ctx = 40
while args and args[0].startswith("--"):
    if args[0] == "--ja":
        which = ["日"]
        args = args[1:]
    elif args[0] == "--en":
        which = ["英"]
        args = args[1:]
    elif args[0] == "--ctx":
        ctx = int(args[1])
        args = args[2:]
    elif args[0] == "--from":
        # 型を Write で書いたファイルから読む（一行に一つ・「#」で始まる行と空の行は読まない）——bash で逆斜線が崩れないように
        pats = [ln.rstrip("\n") for ln in open(args[1], encoding="utf-8") if ln.strip() and not ln.startswith("#")]
        args = args[2:] + pats
    else:
        raise SystemExit("知らない印 " + args[0])
counts = {}
for lang in which:
    p, want = FILES[lang]
    b = open(p, "rb").read()
    assert hashlib.sha256(b).hexdigest().upper().startswith(want), ("指紋が違う", lang)
    L = b.decode("utf-8").split("\n")
    for pat in args:
        rx = re.compile(pat)
        n = 0
        for i, s in enumerate(L, 1):
            for m in rx.finditer(s):
                n += 1
                a, z = max(0, m.start() - ctx), min(len(s), m.end() + ctx)
                print("%s [%04d] …%s…" % (lang, i, s[a:z].replace("\n", " ")))
        counts[(lang, pat)] = n
print("--- 数")
for (lang, pat), n in counts.items():
    print("%s %s：%d" % (lang, pat, n))
