# -*- coding: utf-8 -*-
"""AI Studio の Gemini の答えと考え（v5.10 の検分の三巡目）を、セッションの記録（JSONL）から一字も変えずに取り出して保存する（上書きしない）。

頁の get_page_text の結果は JSONL の tool_result に字のまま残る。印（<<<KANJI-GEMINI-R3-…-BEGIN>>> と END）の間を取り出す。
get_page_text は、各行の頭と尾の空白を落とし、全角の空白（U+3000）を半角に替える（2026-11-24 に見つけた）——
頁の中で計った値（gemini\\measure-v1.json：字数・指紋の頭 16 桁と尾 16 桁・全角の空白の位置・各行の頭と尾の空白）で戻し、指紋と字数に照らす。
使い方: python -I extract_gemini_v510_r3.py
"""
import hashlib
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "gemini")
JSONL = r"〔会話の記録〕"
IDEO = chr(0x3000)
M = json.load(io.open(os.path.join(OUT, "measure-v1.json"), encoding="utf-8"))
NAMES = {"ANSWER": "answer-v1.md", "THOUGHTS": "thoughts-v1.txt"}


def texts(obj):
    if isinstance(obj, dict):
        if obj.get("type") == "text" and isinstance(obj.get("text"), str):
            yield obj["text"]
        for v in obj.values():
            yield from texts(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from texts(v)


def h16(s):
    h = hashlib.sha256(s.encode("utf-8")).hexdigest().upper()
    return h[:16], h[-16:]


found = {}
for line in io.open(JSONL, encoding="utf-8"):
    if "KANJI-GEMINI-R3-" not in line:
        continue
    try:
        o = json.loads(line)
    except Exception:
        continue
    if o.get("type") != "user":
        continue
    for t in texts(o.get("message")):
        for key in NAMES:
            b, e = "<<<KANJI-GEMINI-R3-%s-BEGIN>>>\n" % key, "\n<<<KANJI-GEMINI-R3-%s-END>>>" % key
            if b in t and e in t:
                found.setdefault(key, []).append(t[t.index(b) + len(b):t.index(e)])

report = {}
for key, name in NAMES.items():
    if key not in M:
        continue
    m = M[key]
    cands = found.get(key, [])
    hit = None
    for c in cands:
        L = c.split(chr(10))
        if len(L) != m["lines"]:
            continue
        ok = True
        for i, lead, trail in m["ws"]:
            if L[i] != L[i].strip(" "):
                ok = False
                break
            L[i] = lead + L[i] + trail
        if not ok:
            continue
        cp = list(chr(10).join(L))
        if len(cp) != m["chars"]:
            continue
        for p in m["ideo"]:
            if cp[p] != " ":
                ok = False
                break
            cp[p] = IDEO
        if not ok:
            continue
        r = "".join(cp)
        if h16(r) == (m["head16"], m["tail16"]):
            hit = r
            break
    assert hit is not None, (key, "一致する写しが無い", [len(list(c)) for c in cands])
    dst = os.path.join(OUT, name)
    with io.open(dst, "x", encoding="utf-8", newline="\n") as f:
        f.write(hit)
    full = hashlib.sha256(hit.encode("utf-8")).hexdigest().upper()
    report[key] = {"file": name, "chars": len(hit), "sha256": full, "ideographic_spaces_restored": len(m["ideo"]),
                   "line_ws_restored": len(m["ws"]), "copies_in_log": len(cands)}
print(json.dumps(report, ensure_ascii=False, indent=1))
