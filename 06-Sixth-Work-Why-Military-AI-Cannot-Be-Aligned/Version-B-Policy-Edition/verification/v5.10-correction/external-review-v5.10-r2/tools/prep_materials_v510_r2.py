# -*- coding: utf-8 -*-
"""系統外の検分の二巡目（論文 v5.10 の検分の後の直し）に渡す資料を組む（上書きしない）。

1. staging の v5.10 日本語版と差分（..\\..\\diff-v5.10.txt）を読み、指紋を確かめる。
2. 著者の名と、著者の名を含む住所の字を「〔著者〕」に替える（数を数え、残りが 0 であることを確かめる）。
3. 日本語版の各行の頭に「[0001] 」の形の行の番号を付ける（番号は v5.10 の行の番号と同じ）。
4. DeepSeek に送る一通の文（資料 1・資料 2・お願い）を組む。
5. 指紋と字数を manifest.json に書く。
使い方: python -I prep_materials_v510.py
"""
import hashlib
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # external-review-v5.10
V510 = os.path.dirname(BASE)                                                 # paper-v5.10
MAT = os.path.join(BASE, "materials")
DS = os.path.join(BASE, "deepseek")
JA = os.path.join(V510, "staging", "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned", "Version-B-Policy-Edition", "JA",
                  "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md")
JA_SHA = "C0BDDC6A350AE2376928E8F5A1084BCD30AC077F88C756C8F363EDCF162AC242"
DIFF = os.path.join(V510, "diff-v5.10.txt")
DIFF_SHA16 = "31DA9842EA5A3624"
REQ = os.path.join(MAT, "request-v5.10-r2.md")
NAME = "".join(chr(c) for c in (0x6960, 0x898B, 0x512A, 0x592A))  # 著者の名（漢字四字）——字で書かず符号で持つ
CHECK = ["".join(chr(c) for c in (0x6960, 0x898B)), "".join(chr(c) for c in (0x512A, 0x592A)), "kusumi", "yuta", "@gmail", "gmail.com"]


def sha(b):
    return hashlib.sha256(b).hexdigest().upper()


def write_x(path, text):
    with io.open(path, "x", encoding="utf-8", newline="\n") as f:
        f.write(text)
    b = open(path, "rb").read()
    assert b.decode("utf-8") == text
    return sha(b), len(text), len(b)


def redact(text, what):
    n_name = text.count(NAME)
    t = text.replace(NAME, "〔著者〕")
    pat = re.compile("yutakusumi", re.IGNORECASE)
    n_url = len(pat.findall(t))
    t = pat.sub("〔著者〕", t)
    left = [(w, len(re.findall(re.escape(w), t, re.IGNORECASE))) for w in CHECK]
    left = [x for x in left if x[1]]
    assert not left, (what, "伏せの残り", left)
    return t, n_name, n_url


# 1. 日本語版と差分
jb = open(JA, "rb").read()
assert sha(jb) == JA_SHA, "v5.10 日本語版の指紋が違う"
jt = jb.decode("utf-8")
assert "\r" not in jt
db = open(DIFF, "rb").read()
assert sha(db).startswith(DIFF_SHA16), "差分の指紋が違う"
dt = db.decode("utf-8")

# 2. 伏せ
jt2, jn, ju = redact(jt, "日本語版")
dt2, dn, du = redact(dt, "差分")

# 3. 行の番号
lines = jt2.split("\n")
assert lines[-1] == ""
body = lines[:-1]
assert len(body) == 5268, len(body)
numbered = "".join("[%04d] %s\n" % (i + 1, ln) for i, ln in enumerate(body))
p_sha, p_chars, p_bytes = write_x(os.path.join(MAT, "paper-v5.10-ja-numbered.md"), numbered)
d_sha, d_chars, d_bytes = write_x(os.path.join(MAT, "diff-v5.10.txt"), dt2)

# 4. お願いと一通
rb = open(REQ, "rb").read()
rt = rb.decode("utf-8")
for w in CHECK:
    assert w.lower() not in rt.lower(), ("お願いに名の字", w)
msg = ("以下に、資料が二つあり、その後に検分のお願いがあります。\n\n"
       "===== 資料 1：diff-v5.10.txt（v5.9 → v5.10 の差分）ここから =====\n\n" + dt2 +
       "\n===== 資料 1 ここまで =====\n\n"
       "===== 資料 2：paper-v5.10-ja-numbered.md（v5.10 の日本語版・行の番号つき）ここから =====\n\n" + numbered +
       "\n===== 資料 2 ここまで =====\n\n"
       "===== 検分のお願い ここから =====\n\n" + rt +
       "\n===== 検分のお願い ここまで =====\n")
m_sha, m_chars, m_bytes = write_x(os.path.join(DS, "message-v1.txt"), msg)

man = {
    "ja_source": {"path": JA, "sha256": JA_SHA, "lines": 5268},
    "diff_source": {"path": DIFF, "sha256": sha(db)},
    "redaction": {"ja": {"name": jn, "url_name": ju}, "diff": {"name": dn, "url_name": du}, "replacement": "〔著者〕"},
    "paper-v5.10-ja-numbered.md": {"sha256": p_sha, "chars": p_chars, "bytes": p_bytes},
    "diff-v5.10.txt": {"sha256": d_sha, "chars": d_chars, "bytes": d_bytes},
    "request-v5.10.md": {"sha256": sha(rb), "chars": len(rt), "bytes": len(rb)},
    "deepseek/message-v1.txt": {"sha256": m_sha, "chars": m_chars, "bytes": m_bytes},
}
with io.open(os.path.join(MAT, "manifest.json"), "x", encoding="utf-8", newline="\n") as f:
    json.dump(man, f, ensure_ascii=False, indent=1)
print(json.dumps(man, ensure_ascii=False, indent=1))
