# -*- coding: utf-8 -*-
"""v5.9 の日本語版で「番号＋かっこの題」の指し（例：第9章9-4（判別不可能性ギャップの構造）・§6-2d（…））を全部拾い、
指した番号の見出しの題と、かっこの中の題が合っているかを照らす（読むだけ）。

- 見出しの表：区画（本文・補遺I・補遺II）ごとに「番号 → 見出しの題」。
- 指しの区画：本文の中の指しは本文の見出しで照らす。補遺の中の「§n-m」は、その補遺の見出しで照らし、
  「本文」「第六著作」が直前 12 字にあれば本文の見出しで照らす。
- 合い方：かっこの題と見出しの題の、二字の並び（2-gram）の重なり＝（共通の 2-gram 数）÷（かっこの題の 2-gram 数）。
  0.5 未満を「要照合」として出す（機械の印——最後は目で読む）。
- 使い方: python -I xref_check.py <出力ファイル>
"""
import hashlib
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = (r"C:\Users\PC\Desktop\GitHub-Repositories\Co-Creative-Mathematics-Project\06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned"
     r"\Version-B-Policy-Edition\JA\Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md")
b = open(P, "rb").read()
assert hashlib.sha256(b).hexdigest().upper().startswith("85A43E7C94BAAEF9")
L = b.decode("utf-8").split("\n")

starts = [1]
for m in ["第六著作 補遺", "第六著作 補遺II"]:
    for i, s in enumerate(L, 1):
        if i > starts[-1] and s.startswith("# ") and m in s:
            starts.append(i)
            break


def reg_of(i):
    return sum(1 for st in starts if i >= st) - 1


HEAD = re.compile(r"^#{2,6}\s+((?:[A-Z]-)?\d+(?:-\d+)?[a-z]?)\.?[\s　]+(.*)$")
heads = {0: {}, 1: {}, 2: {}}
for i, s in enumerate(L, 1):
    m = HEAD.match(s)
    if m:
        heads[reg_of(i)].setdefault(m.group(1), (i, m.group(2).strip()))

REF = re.compile(r"(?:第\d+章\s*)?(?:§\s*)?((?:[A-Z]-)?\d+-\d+[a-z]?|[A-Z]-\d+[a-z]?)\s*（([^）]{2,60})）")


def grams(s):
    s = re.sub(r"[\s　*`$\\{}_^]", "", s)
    return set(s[k:k + 2] for k in range(len(s) - 1))


out = io.open(sys.argv[1], "x", encoding="utf-8", newline="\n")
out.write("# 指しの照らし（v5.9 日本語版・85A43E7C…）——番号＋かっこの題が、指した見出しの題と合うか\n\n")
n_all = n_flag = n_missing = 0
rows = []
for i, s in enumerate(L, 1):
    if s.startswith("#"):
        continue
    for m in REF.finditer(s):
        code, title = m.group(1), m.group(2)
        # かっこの中が題でなく、行の番号・年・式などのものは除く
        if re.fullmatch(r"[\d\s,、・\-–—〜~a-zA-Z.()（）]+", title):
            continue
        r = reg_of(i)
        before = s[max(0, m.start() - 12):m.start()]
        look = 0 if (r == 0 or "本文" in before or "第六著作" in before) else r
        h = heads[look].get(code)
        n_all += 1
        if h is None:
            n_missing += 1
            rows.append("要照合（番号の見出しなし） 日 %d｜%s（%s）｜区画 %d" % (i, code, title, look))
            continue
        g = grams(title)
        ov = len(g & grams(h[1])) / max(1, len(g))
        if ov < 0.5:
            n_flag += 1
            rows.append("要照合（重なり %.2f） 日 %d｜%s（%s）｜見出し 日 %d「%s」" % (ov, i, code, title, h[0], h[1][:60]))
out.write("指しの数 %d・番号の見出しなし %d・重なり 0.5 未満 %d\n\n" % (n_all, n_missing, n_flag))
out.write("\n".join(rows) + "\n")
out.close()
print("指しの数", n_all, "見出しなし", n_missing, "要照合", n_flag)
