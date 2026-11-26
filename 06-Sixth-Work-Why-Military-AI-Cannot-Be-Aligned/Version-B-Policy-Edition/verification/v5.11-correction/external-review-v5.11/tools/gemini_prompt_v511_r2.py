# -*- coding: utf-8 -*-
"""Gemini の二巡目の欄に入れる字（添付の名と資料の番号の対応の一行＋二巡目のお願いの文）を作り、指紋を出す（書き出しは "x"）。一巡目の gemini_prompt_v511.py の型。
使い方: python -I -X utf8 gemini_prompt_v511_r2.py
"""
import hashlib
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
man = json.load(io.open(os.path.join(BASE, "materials-r2", "manifest.json"), encoding="utf-8"))
req = io.open(os.path.join(BASE, "materials-r2", "request-r2.md"), encoding="utf-8").read()
assert hashlib.sha256(req.encode("utf-8")).hexdigest().upper() == man["files"]["request-r2.md"]["sha256"]
FILES = [("01-r2-changes.md", "一巡目の後に替えた行——日英"), ("02-note-and-changelog.md", "今の版の注記と変更履歴の項"), ("03-r1-adoption.md", "一巡目の所見の扱い")]
for f, _ in FILES:
    assert f in man["files"], f
MAP = "（添付の対応：" + "・".join("資料 %d＝%s（%s）" % (i, f, n) for i, (f, n) in enumerate(FILES, 1)) + "）"
text = MAP + "\n\n" + req.rstrip("\n")
out = os.path.join(BASE, "gemini", "prompt-v2.txt")
with io.open(out, "x", encoding="utf-8", newline="\n") as f:
    f.write(text)
h = hashlib.sha256(text.encode("utf-8")).hexdigest().upper()
print("字の数", len(text), "（UTF-16 の数え", len(text.encode("utf-16-le")) // 2, "）指紋", h)
