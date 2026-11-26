# -*- coding: utf-8 -*-
"""v5.10（公開 `850fbf0` と同じ中身の staging の写し——改行 LF）の日本語版の行の番号から、英語版の対応の行を探し、日英の行の字を出す（読むだけ）。
元の器 `paper-v5.10\\tools\\map_ja_en.py`（v5.9 の公開の置き場の作業木を読む形）を写し、読む物と指紋と出す字の長さだけを替えた（座長・2026-11-26——v5.11 の案のため）。
手順は元と同じ：区画（本文・補遺I・補遺II）を題の行で分け、直前の番号つきの見出しで大まかに当て、前後 12 行の中で記号・数・英字の錨の一致が二つ以上の行を採る。
使い方: python -I -X utf8 map_ja_en_v510.py [--chars N] 行の番号...（[0443] は 443）
"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"〔本の作業場〕"
BASE = os.path.join(ROOT, "paper-v5.10", "staging", "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned", "Version-B-Policy-Edition")
JA = os.path.join(BASE, "JA", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md")
EN = os.path.join(BASE, "EN", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md")
WANT = {JA: "EBB10FF5BA1C6D62", EN: "5A015030D80B9C61"}


def load(p):
    b = open(p, "rb").read()
    h = hashlib.sha256(b).hexdigest().upper()
    assert h.startswith(WANT[p]), ("指紋が違う", p, h[:16])
    return b.decode("utf-8").split("\n")


def regions(L, marks):
    starts = [1]
    for m in marks:
        for i, s in enumerate(L, 1):
            if i > starts[-1] and s.startswith("# ") and m in s:
                starts.append(i)
                break
        else:
            raise SystemExit("section title not found")
    return starts


CODE = re.compile(r"^#{1,6}\s+((?:[A-Z]-)?\d+(?:-\d+)?[a-z]?)(?:\.|[\s　:：])")
ANCH = re.compile(r"[A-Za-z0-9κβαΔσρεγ$\\^_{}<>=≥≤∝·*/+\-]{2,}")


def reg_of(starts, i):
    return sum(1 for st in starts if i >= st) - 1


def coded(L, starts):
    out = []
    for i, s in enumerate(L, 1):
        m = CODE.match(s)
        if m:
            out.append((i, reg_of(starts, i), m.group(1)))
    return out


def anchors(s):
    return set(t for t in ANCH.findall(s) if not t.isalpha() or len(t) >= 4)


args = sys.argv[1:]
CH = 700
if args and args[0] == "--chars":
    CH = int(args[1])
    args = args[2:]
Lj, Le = load(JA), load(EN)
sj = regions(Lj, ["第六著作 補遺", "第六著作 補遺II"])
se = regions(Le, ["Supplement to the Sixth Work", "Addendum II to the Sixth Work"])
cj, ce = coded(Lj, sj), coded(Le, se)
first_e = {}
for i, r, c in ce:
    first_e.setdefault((r, c), i)


def rough_of(n):
    r = reg_of(sj, n)
    prev = [h for h in cj if h[0] <= n and h[1] == r]
    if prev:
        i, _, c = prev[-1]
        e0 = first_e.get((r, c))
        if e0:
            return e0 + (n - i), "見出し %s（日 %d・英 %d）" % (c, i, e0)
    return n + (se[r] - sj[r]), "区画の頭から"


def best_of(n):
    rough, how = rough_of(n)
    aj = anchors(Lj[n - 1])
    if not aj:
        return None, rough, how, 0, 0
    best, score = rough, -1
    for e in range(max(1, rough - 12), min(len(Le), rough + 12) + 1):
        sc = len(aj & anchors(Le[e - 1]))
        if sc > score or (sc == score and abs(e - rough) < abs(best - rough)):
            best, score = e, sc
    return best, rough, how, score, len(aj)


for n in [int(x) for x in args]:
    best, rough, how, score, na = best_of(n)
    if best is not None and score >= 2:
        tag = "錨 %d/%d" % (score, na)
    else:
        for d in (1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 6, -6):
            m = n + d
            if 1 <= m < len(Lj):
                b2, _, _, s2, _ = best_of(m)
                if b2 is not None and s2 >= 2:
                    best = n + (b2 - m)
                    tag = "近くの行（日 %d → 英 %d）のずれ" % (m, b2)
                    break
        else:
            best, tag = rough, "当てられず（大まかなまま）"
    print("■ 日 [%04d] → 英 [%04d]｜%s" % (n, best, tag))
    print("  日：" + Lj[n - 1].strip()[:CH])
    print("  英：" + Le[best - 1].strip()[:CH * 2])
