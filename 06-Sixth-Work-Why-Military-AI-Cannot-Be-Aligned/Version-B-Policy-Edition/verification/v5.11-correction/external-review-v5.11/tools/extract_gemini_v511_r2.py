# -*- coding: utf-8 -*-
"""Gemini の答え（S4——十四の原稿の通し）を、会話の記録（JSONL）の get_page_text の返りから一字も変えずに取り出して保存する（"x"——上書きしない）。
**三回目の注意**：下の WANT_SHA・HEAD・END_MARK は二回目の値のまま——三回目の答えを頁で計ってから、その値に替えて走らせる。
覚え書き「claude.ai／AI Studio の回答の保存」の型。答えの範囲は「ご依頼いただいた資料 1〜9」から「\\n\\nthumb_up\\nthumb_down」の前まで。
照らし：頁の中で計った最後のターンの innerText（頭に「edit\\nmore_vert\\n\\n」・尾に「\\n\\nthumb_up\\nthumb_down」）の SHA-256 と、
取り出した字に同じ頭と尾を付けた物の SHA-256 が一致することを確かめる。
使い方: python -I extract_gemini_s4.py <JSONL のパス>
"""
import hashlib
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WANT_SHA = "76A1239C1F89D53511B0FB56F5183C20F212E9A4E0C045043F71C69ABEFDB130"   # v5.11 二巡目：頁の中で計った値（javascript の返り——20:32 に送った答え・最後のターンの innerText 5,252 字・101 行。四字ずつ区切って読んだ）
HEAD = "ご提示いただいた資料 1〜3 を照らし合わせて検分した結果を、問い 1〜6 および「確かめていないこと」に分けて報告します。"
END_MARK = "および CHANGELOG 末尾の SHA-256 先頭16桁の一致。"
TAIL = "\n\nthumb_up\nthumb_down"
found = []
with io.open(sys.argv[1], encoding="utf-8") as f:
    for line in f:
        if HEAD not in line or END_MARK not in line:
            continue
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        stack = [rec]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                stack.extend(x.values())
            elif isinstance(x, list):
                stack.extend(x)
            elif isinstance(x, str) and HEAD in x and END_MARK in x and TAIL in x:
                found.append(x)
assert found, "見つからない"
texts = sorted(set(found), key=len)
print("当たった字の種類：", len(texts), "・長さ：", [len(t) for t in texts])
# get_page_text は行の頭と尾の空白を落とす。頁の中で読んだ「端に空白のある行」（最後のターンの innerText を \\n で分けた行の番号・頭の空白の数・尾の空白の数・空白を除いた字の UTF-16 の長さ）で戻す（javascript の返り——11-26）。
EDGE = []   # v5.11 二巡目：頁の中で読んだ端に空白のある行は 0（行の数 101・javascript の返り）


def restore_edges(full):
    lines = full.split("\n")
    assert len(lines) == 101, ("行の数が頁と違う", len(lines))
    for idx, a, b, n16 in EDGE:
        s = lines[idx]
        assert s == s.strip(" "), ("この行に既に端の空白がある", idx)
        assert len(s.encode("utf-16-le")) // 2 == n16, ("行の長さが頁と違う", idx, len(s))
        lines[idx] = " " * a + s + " " * b
    return "\n".join(lines)


ok = None
for t in texts:
    i = t.index(HEAD)
    j = t.index(TAIL, i)
    full = restore_edges("edit\nmore_vert\n\n" + t[i:j] + TAIL)
    ans = full[len("edit\nmore_vert\n\n"):-len(TAIL)]
    h = hashlib.sha256(("edit\nmore_vert\n\n" + ans + TAIL).encode("utf-8")).hexdigest().upper()
    print("候補の長さ", len(ans), "指紋", h[:16], "一致" if h == WANT_SHA else "不一致")
    if h == WANT_SHA:
        ok = ans
assert ok is not None, "頁の指紋と一致する字が無い"
out = os.path.join(BASE, "gemini", "answer-v2.md")
with io.open(out, "x", encoding="utf-8", newline="\n") as fo:
    fo.write(ok)
b = open(out, "rb").read()
print("書いた：", out, "・字数", len(ok), "・行", ok.count("\n") + 1, "・SHA-256", hashlib.sha256(b).hexdigest().upper()[:16])
