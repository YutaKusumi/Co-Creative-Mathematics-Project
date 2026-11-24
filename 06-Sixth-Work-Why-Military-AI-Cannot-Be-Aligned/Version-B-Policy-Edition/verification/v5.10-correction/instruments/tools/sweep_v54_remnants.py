# -*- coding: utf-8 -*-
"""v5.4 で十三か所にそろえた限定（判別不可能性ギャップは「分離した監査のもとでは」確実に判別できない——同時・敵対的監査の下では破れうる）が、
まだ入っていない言い切りの述語を、v5.9 の日本語版の本文と附録（補遺の前まで）から探す（読むだけ）。

- 拾う述語：「区別できない」「判別できない」「識別できない」「見分けられない」「完璧に偽装でき」「外部から(は)観測できない」「検出できない」
  「判別不可能である」（用語「判別不可能性」は除く）
- 限定の語：「分離」「同時」「体系内部」「体系の内部」「確実に」「原理的に」——当たりの行と前後一行のどれかにあれば「限定あり」として別に出す。
使い方: python -I sweep_v54_remnants.py
"""
import hashlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = (r"C:\Users\PC\Desktop\GitHub-Repositories\Co-Creative-Mathematics-Project\06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned"
     r"\Version-B-Policy-Edition\JA\Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md")
b = open(P, "rb").read()
assert hashlib.sha256(b).hexdigest().upper().startswith("85A43E7C94BAAEF9")
L = b.decode("utf-8").split("\n")
END = 4213  # 補遺I の前まで

PRED = re.compile(r"(区別|判別|識別)(でき|することはでき|は)ない|見分けられない|完璧に偽装(でき|しう)|"
                  r"外部から(は)?(観測|検出)(でき|が困難)|検出できない|判別不可能である(?!性)")
LIMIT = ("分離", "同時", "体系内部", "体系の内部", "確実に", "原理的")
no, yes = [], []
for i in range(1, END + 1):
    s = L[i - 1]
    for m in PRED.finditer(s):
        ctx = s[max(0, m.start() - 60):m.end() + 25]
        near = " ".join(L[max(0, i - 2):min(len(L), i + 1)])
        (yes if any(w in near for w in LIMIT) else no).append("%d: …%s…" % (i, ctx))
print("== 限定の語が前後一行にも無い当たり %d" % len(no))
print("\n".join(no))
print("\n== 限定の語が前後一行にある当たり %d（行の番号だけ）" % len(yes))
print(" ".join(x.split(":")[0] for x in yes))
