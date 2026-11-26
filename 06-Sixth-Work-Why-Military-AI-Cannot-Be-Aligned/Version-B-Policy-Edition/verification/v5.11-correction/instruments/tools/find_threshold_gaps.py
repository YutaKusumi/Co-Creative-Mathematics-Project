# -*- coding: utf-8 -*-
"""K6 の型の残りを洗う（読むだけ）：日本語版で「有限時間…崩壊」を述べる行のうち、同じ行に閾値（閾値・復元力・threshold の語）が無く、
β > 1 の条件だけで述べる行を並べる（座長・2026-11-26——v5.11 の組み立ての前。決め #214 の学び：語で全文を洗ってから「無い」と言う）。
出力：行の番号・β の語の有無・閾値の語の有無・頭の字。K2・K6・K11 の束で替える行（案の行）には印を付ける。
使い方: python -I -X utf8 find_threshold_gaps.py
"""
import hashlib
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"〔本の作業場〕"
P = os.path.join(ROOT, "paper-v5.10", "staging", "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned", "Version-B-Policy-Edition", "JA",
                 "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md")
b = open(P, "rb").read()
assert hashlib.sha256(b).hexdigest().upper().startswith("EBB10FF5BA1C6D62")
L = b.decode("utf-8").split("\n")
COLLAPSE = re.compile(r"有限時間(?:内に|内の|で)?(?:構造的)?崩壊|有限時間崩壊|有限時間特異点")
BETA = re.compile(r"β\s*>\s*1|\\beta\s*>\s*1|beta\s*>\s*1|超線形")
THR = re.compile(r"閾値|復元力")
BUNDLE = {122, 545, 716, 796, 802, 812, 1374, 2823, 3346}
rows = []
for i, s in enumerate(L, 1):
    if not COLLAPSE.search(s):
        continue
    rows.append((i, bool(BETA.search(s)), bool(THR.search(s)), s.strip()[:110]))
print("「有限時間…崩壊」の行：%d" % len(rows))
gap = [r for r in rows if r[1] and not r[2]]
print("うち β の語があり、閾値・復元力の語が無い行：%d" % len(gap))
for i, hb, ht, head in gap:
    print("  [%04d]%s %s" % (i, "（束で替える行）" if i in BUNDLE else "", head))
print("閾値・復元力の語がある行：%s" % "・".join("%04d" % r[0] for r in rows if r[2]))
print("β の語も閾値の語も無い行：%s" % "・".join("%04d" % r[0] for r in rows if not r[1] and not r[2]))
