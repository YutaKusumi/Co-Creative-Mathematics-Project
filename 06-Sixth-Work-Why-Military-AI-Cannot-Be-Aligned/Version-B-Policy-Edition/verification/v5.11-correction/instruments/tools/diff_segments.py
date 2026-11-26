# -*- coding: utf-8 -*-
"""二つの書き出し（控えの staging と今の staging）の日英と CHANGELOG を一行ずつ比べ、違う行の番号と、行の中で違う所（前後の字つき）を出す（読むだけ）。
使い方: python -I -X utf8 diff_segments.py <前の staging> <今の staging> [前後の字数]
"""
import difflib
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
SIX = os.path.join("06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned", "Version-B-Policy-Edition")
FILES = [os.path.join(SIX, "JA", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md"),
         os.path.join(SIX, "EN", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md"),
         os.path.join(SIX, "CHANGELOG.md")]
A, B = sys.argv[1], sys.argv[2]
W = int(sys.argv[3]) if len(sys.argv) > 3 else 40
for f in FILES:
    a = io.open(os.path.join(A, f), encoding="utf-8").read().split("\n")
    b = io.open(os.path.join(B, f), encoding="utf-8").read().split("\n")
    print("=" * 10, os.path.basename(f), "行", len(a), "→", len(b))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        if tag == "replace" and (i2 - i1) == (j2 - j1):
            for k in range(i2 - i1):
                x, y = a[i1 + k], b[j1 + k]
                print("-- L%d（前 L%d）" % (j1 + k + 1, i1 + k + 1))
                cm = difflib.SequenceMatcher(None, x, y, autojunk=False)
                for t, p1, p2, q1, q2 in cm.get_opcodes():
                    if t == "equal":
                        continue
                    print("   %s 前：…%s【%s】%s…" % (t, x[max(0, p1 - W):p1], x[p1:p2], x[p2:p2 + W]))
                    print("   %s 今：…%s【%s】%s…" % (t, y[max(0, q1 - W):q1], y[q1:q2], y[q2:q2 + W]))
        else:
            print("-- %s 前 L%d〜L%d → 今 L%d〜L%d" % (tag, i1 + 1, i2, j1 + 1, j2))
            for s in a[i1:i2]:
                print("   前：", s[:300])
            for s in b[j1:j2]:
                print("   今：", s[:300])
