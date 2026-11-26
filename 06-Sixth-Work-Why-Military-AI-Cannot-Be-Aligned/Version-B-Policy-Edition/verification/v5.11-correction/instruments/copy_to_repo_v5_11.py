# -*- coding: utf-8 -*-
"""v5.11 の書き出し（paper-v5.11\\staging\\）の七つを、公開の置き場の作業木へ写す（決め #237——公開のご許可の後）。
照らし：①置き場の今の字（CRLF を LF に戻した字）が元 850fbf0 の字と同じ（ほかの手の変更を潰さない）②写した後の字が staging の字と一字も違わない（LF・CR 0）。
使い方: python -I -X utf8 copy_to_repo_v5_11.py
"""
import hashlib
import io
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
STAGE = os.path.join(os.path.dirname(HERE), "staging")
REPO = os.path.join(os.path.expanduser("~"), "Desktop", "GitHub-Repositories", "Co-Creative-Mathematics-Project")
SIX = "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition"
FILES = [SIX + "/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md", SIX + "/EN/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md",
         SIX + "/CHANGELOG.md", "README.md", ".github/scripts/build.sh",
         "toy-model-verification/05-second-work-steering-and-watching/README.md",
         "toy-model-verification/06-sixth-work-contradiction-and-collapse/README.md"]


def sha(b):
    return hashlib.sha256(b).hexdigest().upper()


plan = []
for rel in FILES:
    base = subprocess.run(["git", "-C", REPO, "show", "850fbf0:" + rel], capture_output=True, check=True).stdout
    cur = open(os.path.join(REPO, *rel.split("/")), "rb").read().replace(b"\r\n", b"\n")
    assert cur == base, ("置き場の今の字が元と違う", rel)
    new = open(os.path.join(STAGE, *rel.split("/")), "rb").read()
    assert b"\r" not in new, ("staging に CR", rel)
    plan.append((rel, new))
for rel, new in plan:
    dst = os.path.join(REPO, *rel.split("/"))
    with open(dst, "wb") as f:
        f.write(new)
    got = open(dst, "rb").read()
    assert got == new
    print("写した  %-95s %s  %d バイト" % (rel, sha(got)[:16], len(got)))
print("七つとも、置き場の今の字は元と同じ・写した後は staging と一字も違わない")
