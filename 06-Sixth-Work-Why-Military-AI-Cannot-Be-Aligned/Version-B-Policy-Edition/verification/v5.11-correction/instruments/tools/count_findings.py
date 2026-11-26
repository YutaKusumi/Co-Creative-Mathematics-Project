# -*- coding: utf-8 -*-
"""採否の記録（50-adoption*.md）の表から、読み手ごと・重さごと・扱いごとに所見の行を数える（読むだけ）。
表の行：「| 問 | 重さ | 所見 | 照らし | 扱い |」。重さが「—」の行（所見でない・確かめの範囲）は数えない。
使い方: python -I -X utf8 count_findings.py <50-adoption*.md> ...
"""
import collections
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
for path in sys.argv[1:]:
    who = None
    c = collections.Counter()
    acts = collections.Counter()
    skipped = 0
    for s in io.open(path, encoding="utf-8").read().split("\n"):
        m = re.match(r"^## \S+\s+(Gemini|DeepSeek)\s*$", s)
        if m:
            who = m.group(1)
            continue
        if s.startswith("## "):
            who = None
            continue
        if who is None or not s.startswith("| ") or s.startswith("| 問") or s.startswith("|---"):
            continue
        cols = [x.strip() for x in s.strip("|").split("|")]
        sev = cols[1].replace("*", "")
        if sev == "—":
            skipped += 1
            continue
        c[(who, sev)] += 1
        act = cols[-1]
        for a in "①②③④":
            if a in act:
                acts[(who, a)] += 1
    print("==", path)
    for who in ("Gemini", "DeepSeek"):
        row = {k[1]: v for k, v in c.items() if k[0] == who}
        print("  %s：計 %d %s・扱い %s" % (who, sum(row.values()), dict(sorted(row.items())),
                                      {k[1]: v for k, v in sorted(acts.items()) if k[0] == who}))
    tot = collections.Counter()
    for (w, sev), v in c.items():
        tot[sev] += v
    print("  二人の計 %d %s・数えなかった行（重さ —）%d" % (sum(tot.values()), dict(sorted(tot.items())), skipped))
