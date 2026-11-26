# -*- coding: utf-8 -*-
"""Gemini の欄に入れる字（添付の名と資料の番号の対応の一行＋お願いの文）を作り、指紋を出す（書き出しは "x"）。S4 の gemini_prompt_s4.py の型（2026-11-26 座長——論文 v5.11 の資料四つに替えた）。
お願いの文は、資料の置き場の伏せた写し（指紋は manifest.json の値と照らす）。
使い方: python -I -X utf8 gemini_prompt_v511.py
"""
import hashlib
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
man = json.load(io.open(os.path.join(BASE, "materials", "manifest.json"), encoding="utf-8"))
req = io.open(os.path.join(BASE, "materials", "request.md"), encoding="utf-8").read()
assert hashlib.sha256(req.encode("utf-8")).hexdigest().upper() == man["files"]["request.md"]["sha256"]
FILES = [("01-changes.md", "直した行の前後——日英"), ("02-note-and-changelog.md", "版の注記と変更履歴の項"),
         ("03-ledger-and-theorem.md", "確信度台帳と定理の文"), ("04-primary-basis.md", "一次の足場の要約")]
for f, _ in FILES:
    assert f in man["files"], f
MAP = "（添付の対応：" + "・".join("資料 %d＝%s（%s）" % (i, f, n) for i, (f, n) in enumerate(FILES, 1)) + "）"
text = MAP + "\n\n" + req.rstrip("\n")
os.makedirs(os.path.join(BASE, "gemini"), exist_ok=True)
out = os.path.join(BASE, "gemini", "prompt-v1.txt")
with io.open(out, "x", encoding="utf-8", newline="\n") as f:
    f.write(text)
h = hashlib.sha256(text.encode("utf-8")).hexdigest().upper()
print("字の数", len(text), "（UTF-16 の数え", len(text.encode("utf-16-le")) // 2, "）指紋", h)
