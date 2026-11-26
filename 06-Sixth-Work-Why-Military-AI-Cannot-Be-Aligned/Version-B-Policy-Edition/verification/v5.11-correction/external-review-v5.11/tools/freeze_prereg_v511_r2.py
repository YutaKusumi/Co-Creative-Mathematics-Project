# -*- coding: utf-8 -*-
"""論文 v5.11 の系統外の検分の二巡目の事前登録を二段で凍結する（"x" で——上書きしない）。一巡目の freeze_prereg_v511.py を写し、名を二巡目に替えた。
段 1：登録 00-prereg-r2.md と頼みの文 request-r2-src.md の指紋と時刻（二巡目を何も送る前）。
段 2：渡す資料（materials-r2\\ の四つと manifest・deepseek\\message-v2.txt）と照らす版（staging の日英）の指紋と時刻。段 1 の指紋が今も同じかを確かめてから書く。
使い方: python -I -X utf8 freeze_prereg_v511_r2.py 1   または   python -I -X utf8 freeze_prereg_v511_r2.py 2
"""
import datetime
import hashlib
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # paper-v5.11\external-review-v5.11
V511 = os.path.dirname(BASE)
SIX = os.path.join("06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned", "Version-B-Policy-Edition")
FILES1 = ["00-prereg-r2.md", "request-r2-src.md"]
FILES2 = [os.path.join("materials-r2", x) for x in ("01-r2-changes.md", "02-note-and-changelog.md", "03-r1-adoption.md", "request-r2.md", "manifest.json")] + \
         [os.path.join("deepseek", "message-v2.txt")]
STAGED = [os.path.join(V511, "staging", SIX, "JA", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md"),
          os.path.join(V511, "staging", SIX, "EN", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md"),
          os.path.join(V511, "staging", SIX, "CHANGELOG.md")]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


stage = sys.argv[1]
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
if stage == "1":
    lines = ["%s *%s" % (sha(os.path.join(BASE, f)), f) for f in FILES1]
    with io.open(os.path.join(BASE, "00-prereg-r2.freeze-1.txt"), "x", encoding="utf-8", newline="\n") as fo:
        fo.write("凍結の一つ目（登録と頼みの文——系統外に送る前）：%s\n%s\n" % (now, "\n".join(lines)))
    print("凍結 1", now)
    print("\n".join(lines))
elif stage == "2":
    f1 = io.open(os.path.join(BASE, "00-prereg-r2.freeze-1.txt"), encoding="utf-8").read()
    for f in FILES1:
        m = re.search(r"^([0-9a-f]{64}) \*%s$" % re.escape(f), f1, re.M)
        assert m and m.group(1) == sha(os.path.join(BASE, f)), ("段 1 から替わった", f)
    lines = ["  %s *%s" % (sha(os.path.join(BASE, f)), f) for f in FILES2] + ["  %s *%s" % (sha(p), os.path.relpath(p, V511)) for p in STAGED]
    with io.open(os.path.join(BASE, "00-prereg-r2.freeze-2.txt"), "x", encoding="utf-8", newline="\n") as fo:
        fo.write("凍結の二つ目（渡す資料と照らす版——段 1 の指紋は今も同じ）：%s\n%s\n" % (now, "\n".join(lines)))
    print("凍結 2", now)
    print("\n".join(lines))
else:
    raise SystemExit("1 か 2")
