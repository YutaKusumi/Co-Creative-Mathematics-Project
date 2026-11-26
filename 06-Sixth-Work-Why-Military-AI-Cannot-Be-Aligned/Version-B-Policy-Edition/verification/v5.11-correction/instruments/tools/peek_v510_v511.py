# -*- coding: utf-8 -*-
"""v5.10（コミット 850fbf0 の字——git show で読むだけ）と v5.11（staging）の日英と CHANGELOG で、句の在りかを窓つきで見る（読むだけ・書かない）。
使い方: python -I -X utf8 peek_v510_v511.py <句のファイル> [窓の字数]
句のファイル：一行に「札 ||| 対象 ||| 句」（前後の空白は除く）。対象は ja・en・cl（CHANGELOG）のどれか。'#' で始まる行は飛ばす。
"""
import io
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
V511 = os.path.dirname(HERE)
BOOK = os.path.dirname(V511)
SIX = "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition"
REL = {"ja": SIX + "/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md",
       "en": SIX + "/EN/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md",
       "cl": SIX + "/CHANGELOG.md"}
# 2026-11-26 座長：初めの書き方は GitHub-Repositories の下を全部見て回り、触れない約束の置き場の在りか（.git の有無）まで確かめていた——過失。
# 組み立ての器（instruments\make_sixth_work_v5_11.py）と同じ決まった道だけにした。ほかの置き場を一つも見ない。
repo = os.path.join(os.path.expanduser("~"), "Desktop", "GitHub-Repositories", "Co-Creative-Mathematics-Project")
assert os.path.isdir(os.path.join(repo, ".git")), "リポジトリが無い"
WIN = int(sys.argv[2]) if len(sys.argv) > 2 else 120


def v510(key):
    b = subprocess.run(["git", "-C", repo, "show", "850fbf0:" + REL[key]], capture_output=True, check=True).stdout
    return b.decode("utf-8").replace("\r\n", "\n").split("\n")


def v511(key):
    return io.open(os.path.join(V511, "staging", REL[key].replace("/", os.sep)), encoding="utf-8").read().split("\n")


cache = {}


def lines(ver, key):
    if (ver, key) not in cache:
        cache[(ver, key)] = v510(key) if ver == "v5.10" else v511(key)
    return cache[(ver, key)]


for raw in io.open(sys.argv[1], encoding="utf-8").read().split("\n"):
    if not raw.strip() or raw.startswith("#"):
        continue
    label, key, needle = [x.strip() for x in raw.split("|||")]
    print("=" * 20, label, "（", key, "）「", needle, "」")
    for ver in ("v5.10", "v5.11"):
        hits = 0
        for i, s in enumerate(lines(ver, key), 1):
            start = 0
            while True:
                j = s.find(needle, start)
                if j < 0:
                    break
                hits += 1
                a = max(0, j - WIN)
                b = min(len(s), j + len(needle) + WIN)
                print("  %s L%04d 字%d：…%s…" % (ver, i, j, s[a:b]))
                start = j + len(needle)
        print("  %s 計 %d" % (ver, hits))
