# -*- coding: utf-8 -*-
"""v5.9 の日本語版の行の番号から、英語版の対応の行を探す（読むだけ）。

手順：
1. 日英の原典の指紋（v5.9 公開版）を確かめる。
2. 区画（本文・補遺I・補遺II）を題の行で分ける。
3. 大まかな当て：直前の「番号つきの見出し」（例 3-3・4-1a・A-4b・F-1a・補遺の 0.・3-3）を英の同じ区画・同じ番号の見出しに対応させ、
   同じ行数だけ進める。番号つきの見出しの前（前付け）は、区画の頭からの行数で当てる。
4. 細かい当て：大まかな行の前後 12 行の中で、記号・数・英字の「錨」の一致がいちばん多い行を選ぶ。錨が無い行は大まかな当てのまま「錨なし」と出す。
出力：日の行・英の行・当て方・日英の頭の字（目で照らすため）。
"""
import hashlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = (r"C:\Users\PC\Desktop\GitHub-Repositories\Co-Creative-Mathematics-Project\06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned"
        r"\Version-B-Policy-Edition")
JA = BASE + r"\JA\Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md"
EN = BASE + r"\EN\Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md"
WANT = {JA: "85A43E7C94BAAEF9", EN: "1DAC73D34A1D047E"}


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
    toks = set(t for t in ANCH.findall(s) if not t.isalpha() or len(t) >= 4)
    return toks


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


print("区画の始まり 日", sj, "英", se, "行数 日", len(Lj) - 1, "英", len(Le) - 1)
for n in [int(x) for x in sys.argv[1:]]:
    best, rough, how, score, na = best_of(n)
    # 錨が一つだけの一致は当てにならない（263→英 263・2359→英 2368 の誤り——目で照らして見つけた）。二つ以上で採る
    if best is not None and score >= 2:
        tag = "錨 %d/%d" % (score, na)
    else:
        # 錨の無い行・錨が一つも合わない行：近くの錨のある行のずれを当てる
        for d in (1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 6, -6):
            m = n + d
            if 1 <= m < len(Lj):
                b2, _, _, s2, _ = best_of(m)
                if b2 is not None and s2 >= 2:
                    best = n + (b2 - m)
                    tag = "近くの行（日 %d → 英 %d）のずれを当てた" % (m, b2)
                    break
        else:
            best, tag = rough, "当てられず（大まかなまま）"
    print("日 %d → 英 %d｜%s｜大まかに %d｜%s" % (n, best, how, rough, tag))
    print("   日：" + Lj[n - 1][:70])
    print("   英：" + Le[best - 1][:110])
