# -*- coding: utf-8 -*-
"""組み立ての器（instruments\\v5_11_changes.py）が読む行の直しのうち、指した v5.10 の行のものを出す（読むだけ）。
使い方: python -I -X utf8 show_k_edits.py <日の行の番号> [英の行の番号]
"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "instruments"))
import v5_11_changes as C  # noqa: E402

want = {("JA", int(sys.argv[1]))}
if len(sys.argv) > 2:
    want.add(("EN", int(sys.argv[2])))
for label, lang, line, a, b in C.ALL_LINE_EDITS:
    if (lang, line) in want:
        print("==", label, lang, line)
        print("  前：", a)
        print("  後：", b)
for label, lang, line, anc, add in C.K_OPTIONAL:
    if (lang, line) in want:
        print("== 任意", label, lang, line, "錨：", anc)
        print("  足す：", add)
