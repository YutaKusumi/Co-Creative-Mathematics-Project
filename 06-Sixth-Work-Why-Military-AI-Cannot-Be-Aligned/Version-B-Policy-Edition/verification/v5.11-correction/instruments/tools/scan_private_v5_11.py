# -*- coding: utf-8 -*-
"""束に入れる前のファイルで、公開に出さない字を数える（読むだけ）：お名前の字（符号で持つ）・メールの形・鍵の形・伏せる約束の語二つ（字を分けて持つ）・ローマ字の名・鍵のファイルの名。
使い方: python -I -X utf8 scan_private_v5_11.py <ファイル> ...
"""
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
NAME = "".join(chr(c) for c in (0x6960, 0x898B, 0x512A, 0x592A))
PATS = {"名（四字）": NAME, "名（姓）": NAME[:2], "名（名）": NAME[2:], "伏せる語一": "CS" + "60", "伏せる語二": "".join(chr(c) for c in (0x52A0, 0x6301)),
        "ローマ字の名": "kusu" + "mi", "鍵のファイルの名": "." + "env" + ".local"}
MAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
KEYS = [re.compile(r"sk-or-v1-[0-9a-fA-F]{16,}"), re.compile(r"AIza[0-9A-Za-z_\-]{20,}"), re.compile(r"Bearer\s+[A-Za-z0-9_\-\.]{16,}")]
for p in sys.argv[1:]:
    t = io.open(p, encoding="utf-8").read()
    hits = {k: t.lower().count(v.lower()) for k, v in PATS.items()}
    hits["メールの形"] = len(MAIL.findall(t))
    hits["鍵の形"] = sum(len(k.findall(t)) for k in KEYS)
    nz = {k: v for k, v in hits.items() if v}
    print("%-60s %s" % (p[-60:], nz if nz else "0"))
