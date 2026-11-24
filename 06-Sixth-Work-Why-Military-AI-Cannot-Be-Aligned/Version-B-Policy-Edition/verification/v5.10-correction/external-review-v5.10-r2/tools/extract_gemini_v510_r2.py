# -*- coding: utf-8 -*-
"""AI Studio の Gemini の答えと考え（v5.10 の検分の二巡目）を、セッションの記録（JSONL）から一字も変えずに取り出して保存する（上書きしない）。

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
    "ANSWER": ("answer-v1.md", 6914, "A5475248CB1FBDA8", "8B36C517A5515ED4", "93A74B86D61BC0E8", "5A0FBEE09D78BCB1",
               [102, 1371, 2551, 4681, 5590, 5723, 6246]),
    "THOUGHTS": ("thoughts-v1.txt", 39797, "96800C8009E99D22", "E9158C18DAC6FD44", None, None, []),
}
# 行の頭と尾の空白（頁で計った・どれも U+0020）——get_page_text は落とすので戻す（行の番号は 0 から）
WS = {"ANSWER": [(18, "", " "), (21, " ", " "), (34, " ", " "), (37, " ", "")],
      "THOUGHTS": [(22, "", " "), (25, " ", " "), (30, " ", " ")]}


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
        L = c.split(chr(10))
        for i, lead, trail in WS[key]:
            assert L[i] == L[i].strip(" "), (key, i)
            L[i] = lead + L[i] + trail
        c = chr(10).join(L)
        cp = list(c)
        if len(cp) != n:
            continue
        if ha is not None and h16(c) != (ha, hz):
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
