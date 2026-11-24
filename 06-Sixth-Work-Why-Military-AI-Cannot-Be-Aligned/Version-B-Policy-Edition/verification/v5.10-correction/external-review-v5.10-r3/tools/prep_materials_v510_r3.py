# -*- coding: utf-8 -*-
"""系統外の検分の三巡目（二巡目の検分の後の直し——差分だけ）に渡す資料を組む（上書きしない）。

1. 四度目の組み立て（二巡目の読み手が読んだ版——instruments\\v5_10_changes.before-F.py から作り直した写し）と、
   六度目の組み立て（staging）を読み、指紋を確かめる。
2. 日本語版・英語版は、変わった行ごとに、節の見出し・前の行・旧・新・次の行を並べる（行の数は同じ——行ごとに比べる）。
   「この二つの条件のもとで」（英 under these two conditions）の行には、二つの条件を書いた元の行を添える。
   CHANGELOG は unified diff（前後の文脈なし）。
3. 著者の名と、著者の名を含む住所の字を「〔著者〕」に替える（数を数え、残りが 0 であることを確かめる）。
4. DeepSeek に送る一通（資料・お願い）を組み、指紋と字数を manifest.json に書く。
使い方: python -I prep_materials_v510_r3.py <四度目の組み立ての staging の Version-B-Policy-Edition のフォルダ>
"""
import difflib
import hashlib
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # external-review-v5.10-r3
V510 = os.path.dirname(BASE)                                                 # paper-v5.10
MAT = os.path.join(BASE, "materials")
DS = os.path.join(BASE, "deepseek")
OLD = sys.argv[1]
NEW = os.path.join(V510, "staging", "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned", "Version-B-Policy-Edition")
FILES = {
    "JA": ("JA\\Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md",
           "C0BDDC6A350AE2376928E8F5A1084BCD30AC077F88C756C8F363EDCF162AC242",
           "D01D1944198B00B14E0094C017C0873D0A2B1E39B9BC901BE10E13BFFCAD5CC4"),
    "EN": ("EN\\Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md",
           "0162CF02D417B9EE75D05EE795AC07632ED5ED89B7744493FE3B383C18800C7C",
           "10A9940BEFA07A70B337EEB7D82535F14BB316A8D3629796347D63C18F393E79"),
    "CHANGELOG": ("CHANGELOG.md",
                  "79F2B558C0BC3F09E77322C4EBC4429628C04BF2BF8B6746D5C7BC17F9AD0010",
                  "71DCF9347BD90B6D07CF4D828A9C1C745849F5B7574AB7B128D5B79E1C0DC505"),
}
REQ = os.path.join(MAT, "request-v5.10-r3.md")
NAME = "".join(chr(c) for c in (0x6960, 0x898B, 0x512A, 0x592A))  # 著者の名（漢字四字）——字で書かず符号で持つ
CHECK = ["".join(chr(c) for c in (0x6960, 0x898B)), "".join(chr(c) for c in (0x512A, 0x592A)), "kusumi", "yuta", "@gmail", "gmail.com"]
CUT = 300
SHORT = {"JA": "この二つの条件のもとで", "EN": "under these two conditions"}
FULL = {"JA": "未検証の能力依存", "EN": "the unverified capability dependence"}
LABEL = {"JA": "日", "EN": "英"}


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


def read(folder, rel, want):
    b = open(os.path.join(folder, rel), "rb").read()
    assert sha(b) == want, (rel, "指紋が違う", sha(b))
    t = b.decode("utf-8")
    assert "\r" not in t
    return t


def cut(s):
    return s if len(s) <= CUT else s[:CUT] + "…（以下略）"


def heading(L, n):
    for k in range(n, 0, -1):
        if L[k - 1].startswith("#"):
            return "[%04d] %s" % (k, L[k - 1].lstrip("# ").strip())
    return "（見出しなし）"


def neighbor(L, n, step):
    k = n + step
    while 1 <= k <= len(L) and not L[k - 1].strip():
        k += step
    return k if 1 <= k <= len(L) else None


src = {}
for key, (rel, s_old, s_new) in FILES.items():
    src[key] = (read(OLD, rel, s_old), read(NEW, rel, s_new))

parts = []
counts = {}
for key in ("JA", "EN"):
    a, b = (x.split("\n") for x in src[key])
    assert len(a) == len(b), (key, "行の数が違う")
    ch = [i + 1 for i in range(len(a)) if a[i] != b[i]]
    counts[key] = len(ch)
    lab = LABEL[key]
    parts.append("\n######## %s本語版の変わった行（%d 行）########\n" % ("日" if key == "JA" else "英", len(ch)) if key == "JA"
                 else "\n######## 英語版の変わった行（%d 行）########\n" % len(ch))
    for n in ch:
        blk = ["", "──── %s [%04d]　節：%s" % (lab, n, heading(b, n))]
        p = neighbor(b, n, -1)
        if p:
            blk.append("前 [%04d]：%s" % (p, cut(b[p - 1])))
        blk.append("旧 [%04d]：%s" % (n, a[n - 1]))
        blk.append("新 [%04d]：%s" % (n, b[n - 1]))
        q = neighbor(b, n, +1)
        if q:
            blk.append("次 [%04d]：%s" % (q, cut(b[q - 1])))
        if SHORT[key].lower() in b[n - 1].lower():
            k = n
            while k >= 1 and FULL[key] not in b[k - 1]:
                k -= 1
            if k >= 1 and k != n:
                blk.append("略の元 [%04d]：%s" % (k, cut(b[k - 1])))
            elif k == n:
                blk.append("略の元：同じ行の前の文")
        parts.append("\n".join(blk) + "\n")
ca, cb = (x.split("\n") for x in src["CHANGELOG"])
ud = list(difflib.unified_diff(ca, cb, "CHANGELOG（四度目）", "CHANGELOG（六度目）", lineterm="", n=0))
counts["CHANGELOG_diff_lines"] = len(ud)
parts.append("\n######## 変更履歴 CHANGELOG（unified diff・前後の文脈なし）########\n\n" + "\n".join(ud) + "\n")
body = "".join(parts)
body, n_name, n_url = redact(body, "差分")
head = ("# 資料：diff-r3.txt——二巡目に読んだ版（四度目の組み立て）から今の版（六度目の組み立て）までの変わった所\n\n"
        "- 日本語版 %d 行・英語版 %d 行・CHANGELOG の差分 %d 行（行の番号は直す前と直した後で同じ）\n"
        "- 伏せ：著者の名 %d か所・住所の中の名 %d か所を「〔著者〕」に\n" % (counts["JA"], counts["EN"], counts["CHANGELOG_diff_lines"], n_name, n_url))
diff_text = head + body
d_sha, d_chars, d_bytes = write_x(os.path.join(MAT, "diff-r3.txt"), diff_text)

rb = open(REQ, "rb").read()
rt = rb.decode("utf-8")
for w in CHECK:
    assert w.lower() not in rt.lower(), ("お願いに名の字", w)
msg = ("以下に、資料が一つあり、その後に検分のお願いがあります。\n\n"
       "===== 資料：diff-r3.txt ここから =====\n\n" + diff_text +
       "\n===== 資料 ここまで =====\n\n"
       "===== 検分のお願い ここから =====\n\n" + rt +
       "\n===== 検分のお願い ここまで =====\n")
m_sha, m_chars, m_bytes = write_x(os.path.join(DS, "message-v1.txt"), msg)

man = {
    "old": {"what": "四度目の組み立て（instruments\\v5_10_changes.before-F.py と make_sixth_work_v5_10.py で作り直した写し）", "folder": OLD,
            "sha256": {k: v[1] for k, v in FILES.items()}},
    "new": {"what": "六度目の組み立て（staging）", "folder": NEW, "sha256": {k: v[2] for k, v in FILES.items()}},
    "changed": counts,
    "redaction": {"name": n_name, "url_name": n_url, "replacement": "〔著者〕"},
    "diff-r3.txt": {"sha256": d_sha, "chars": d_chars, "bytes": d_bytes},
    "request-v5.10-r3.md": {"sha256": sha(rb), "chars": len(rt), "bytes": len(rb)},
    "deepseek/message-v1.txt": {"sha256": m_sha, "chars": m_chars, "bytes": m_bytes},
}
with io.open(os.path.join(MAT, "manifest.json"), "x", encoding="utf-8", newline="\n") as f:
    json.dump(man, f, ensure_ascii=False, indent=1)
print(json.dumps(man, ensure_ascii=False, indent=1))
