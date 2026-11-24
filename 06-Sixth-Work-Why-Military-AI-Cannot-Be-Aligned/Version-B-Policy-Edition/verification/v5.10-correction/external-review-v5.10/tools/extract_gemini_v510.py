# -*- coding: utf-8 -*-
"""AI Studio の Gemini の答えと考え（v5.10 の検分）を、セッションの記録（JSONL）から一字も変えずに取り出して保存する（上書きしない）。

頁の get_page_text の結果は JSONL の tool_result に字のまま残る。印（<<<KANJI-GEMINI-…-BEGIN>>> と END）の間を取り出す。
get_page_text は全角の空白（U+3000）を半角に替える（2026-11-24 に見つけた）——頁の中で計った位置で戻し、頁で計った指紋（頭 16 桁と尾 16 桁）と字数に照らす。
各行の頭と尾の空白は、頁で計って 0 だった（答え・考えとも）。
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
# (保存の名, 元の字数, 元の指紋の頭, 尾, 半角に替えた時の指紋の頭, 尾, 全角の空白の位置)
WANT = {
    "ANSWER": ("answer-v1.md", 8521, "FDB5307C76A0814E", "1FBEF870CCAE93EE", "68A696D547E40B07", "1757E20445F522E0",
               [101, 894, 2013, 4790, 5588, 6596, 6914, 7054, 7187, 7631]),
    "THOUGHTS": ("thoughts-v1.txt", 41736, "313FD7329C3BF266", "D7FC0A08B6EDF0EF", "313FD7329C3BF266", "D7FC0A08B6EDF0EF", []),
}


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
    if "KANJI-GEMINI-" not in line:
        continue
    try:
        o = json.loads(line)
    except Exception:
        continue
    if o.get("type") != "user":
        continue
    for t in texts(o.get("message")):
        for key in WANT:
            b, e = "<<<KANJI-GEMINI-%s-BEGIN>>>\n" % key, "\n<<<KANJI-GEMINI-%s-END>>>" % key
            if b in t and e in t:
                found.setdefault(key, []).append(t[t.index(b) + len(b):t.index(e)])

report = {}
for key, (name, n, a, z, ha, hz, pos) in WANT.items():
    cands = found.get(key, [])
    hit = None
    for c in cands:
        cp = list(c)
        if len(cp) != n:
            continue
        if h16(c) != (ha, hz):
            continue
        for p in pos:
            assert cp[p] == " ", (key, p, cp[p])
            cp[p] = IDEO
        r = "".join(cp)
        if h16(r) == (a, z):
            hit = r
            break
    assert hit is not None, (key, "一致する写しが無い", [len(list(c)) for c in cands])
    dst = os.path.join(OUT, name)
    with io.open(dst, "x", encoding="utf-8", newline="\n") as f:
        f.write(hit)
    full = hashlib.sha256(hit.encode("utf-8")).hexdigest().upper()
    report[key] = {"file": name, "chars": len(hit), "sha256": full, "ideographic_spaces_restored": len(pos), "copies_in_log": len(cands)}
print(json.dumps(report, ensure_ascii=False, indent=1))
