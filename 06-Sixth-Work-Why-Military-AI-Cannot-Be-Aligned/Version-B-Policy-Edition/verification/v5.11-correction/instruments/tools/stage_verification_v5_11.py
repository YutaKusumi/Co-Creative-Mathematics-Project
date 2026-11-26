# -*- coding: utf-8 -*-
"""v5.11 の監査証跡の束（verification/v5.11-correction/）を staging に組む（上書きしない）。v5.10 の束の器（stage_verification_v5_10.py）を写した。

- 写す物は下の SRC だけ（考えの写し・通信の生の記録・送った一通の文〔資料と頼みの文の重複〕・Gemini の欄の字〔重複〕・答えの無かった呼びの空のファイル・案の文書の前の写し・本の企画の決めの表と道具は入れない）。
- 公開の写しでは、鍵のファイルの住所・会話の記録の住所・一時の置き場の住所・本の作業場の住所・呼びの記録の中のアカウントの識別子・AI Studio のチャットの識別子・登録者の呼び名を伏せる（数を数えて README に記す）。
- 著者の名の字は、どのファイルにも 0（道具の中の名の字は符号の形）。メールのアドレスの形・鍵の形・伏せる約束の語も 0。CR 0。
- 全部を照らしてから書く（途中で止まった時に、半端な束を残さない）。README は、頭（records/bundle-README-head.md）に伏せの数と収載ファイルの表を埋めて最後に書く。
使い方: python -I -X utf8 stage_verification_v5_11.py
"""
import hashlib
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V511 = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # paper-v5.11
BOOK = os.path.dirname(V511)
DST = os.path.join(V511, "staging", "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned", "Version-B-Policy-Edition", "verification", "v5.11-correction")
BS = chr(92)
NAME = "".join(chr(c) for c in (0x6960, 0x898B, 0x512A, 0x592A))
WORDS = ["CS" + "60", "".join(chr(c) for c in (0x52A0, 0x6301))]   # 伏せる約束の語（字を分けて持つ）
KEYS = [re.compile(r"sk-or-v1-[0-9a-fA-F]{16,}"), re.compile(r"AIza[0-9A-Za-z_\-]{20,}"), re.compile(r"Bearer\s+[A-Za-z0-9_\-\.]{16,}")]
MAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
CTRL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")

ER = "external-review-v5.11"
SRC = [(f, os.path.join(V511, f)) for f in ("00-plan.md", "01-candidates-classified.md", "02-primary-checks.md", "03-wording-proposals.md",
                                            "04-changelog-and-version-note-draft.md", "05-publication-brief.md", "06-build-record.md")]
SRC += [(f, os.path.join(BOOK, f)) for f in ("70-paper-v5.11-candidates.md", "71-paper-K21-K24-proposals.md")]
ER_FILES = ["00-prereg.md", "00-prereg.freeze-1.txt", "00-prereg.freeze-2.txt", "request-src.md",
            "00-prereg-r2.md", "00-prereg-r2.freeze-1.txt", "00-prereg-r2.freeze-2.txt", "request-r2-src.md",
            "50-adoption.md", "50-adoption-r2.md",
            "materials/01-changes.md", "materials/02-note-and-changelog.md", "materials/03-ledger-and-theorem.md", "materials/04-primary-basis.md",
            "materials/manifest.json", "materials/request.md",
            "materials-r2/01-r2-changes.md", "materials-r2/02-note-and-changelog.md", "materials-r2/03-r1-adoption.md", "materials-r2/manifest.json",
            "materials-r2/request-r2.md",
            "deepseek/answer-v1.md", "deepseek/call-v1.json", "deepseek/call-v2.json", "deepseek/call-v2b.json", "deepseek/answer-v2c.md", "deepseek/call-v2c.json",
            "gemini/answer-v1.md", "gemini/send-log-v1.md", "gemini/answer-v2.md", "gemini/send-log-v2.md",
            "tools/prep_external_v511.py", "tools/prep_external_v511_r2.py", "tools/freeze_prereg_v511.py", "tools/freeze_prereg_v511_r2.py",
            "tools/call_deepseek_v511.py", "tools/gemini_prompt_v511.py", "tools/gemini_prompt_v511_r2.py", "tools/extract_gemini_v511.py",
            "tools/extract_gemini_v511_r2.py"]
SRC += [(ER + "/" + f, os.path.join(V511, ER, *f.split("/"))) for f in ER_FILES]
SRC += [("instruments/" + f, os.path.join(V511, "instruments", f)) for f in ("v5_11_changes.py", "make_sixth_work_v5_11.py", "verify_v5_11.py", "copy_to_repo_v5_11.py")]
T_FILES = ["items_v511.py", "build_proposals_v511.py", "proposals_static.md", "map_ja_en_v510.py", "sweep_v510.py",
           "pats-K1.txt", "pats-K10.txt", "pats-K14.txt", "pats-K19.txt", "pats-K26.txt", "pats-K28.txt", "pats-K37.txt", "pats-K6b.txt",
           "find_threshold_gaps.py", "peek_v510_v511.py", "peek-r2-a.txt", "peek-r2-b.txt", "peek-r2-c.txt", "diff_segments.py", "count_findings.py", "show_k_edits.py"]
SRC += [("instruments/tools/" + f, os.path.join(V511, "tools", f)) for f in T_FILES]
SRC += [("instruments/tools/" + f, os.path.join(V511, "instruments", "tools", f)) for f in ("stage_verification_v5_11.py", "scan_private_v5_11.py", "show_masked_context.py")]
SRC += [("instruments/tools/build_k21_k24.py", os.path.join(BOOK, "S3-round2", "paper-K", "build_k21_k24.py"))]

# 伏せる字（住所は、逆斜線の形・JSON の逆斜線二つの形・前斜線の形・bash の形）
RK, EL = "Ryokai" + "-OS", "." + "env" + ".local"   # 鍵のファイルの名（この道具の公開の写しにも字のまま残さないため、字を分けて持つ）
PARTS = {"〔鍵のファイル〕": ["C:", "Users", "PC", "Desktop", RK, EL],
         "〔会話の記録〕": ["C:", "Users", "PC", ".claude", "projects", "C--Users-PC", "53a4b029-7095-46ee-be70-9198e87da769.jsonl"],
         "〔一時の置き場〕": ["C:", "Users", "PC", "AppData", "Local", "Temp", "claude", "5d6096a35e425d74", "53a4b029-7095-46ee-be70-9198e87da769", "scratchpad"],
         "〔本の作業場〕": ["C:", "Users", "PC", "Desktop", "sixth-work-book-2026-11"]}
MASK = []
for rep, parts in PARTS.items():
    MASK += [(BS.join(parts), rep), ((BS + BS).join(parts), rep), ("/".join(parts), rep), ("/c/" + "/".join(parts[1:]), rep)]
MASK += [(RK + BS + BS + EL, "〔鍵のファイル〕"), (RK + BS + EL, "〔鍵のファイル〕"), (RK + "/" + EL, "〔鍵のファイル〕")]
MASK += [(NAME[:2] + "さん", "登録者")]   # 呼び名（記録の中の「〔姓〕さんの Chrome」の形）
UID = re.compile(r"user_[A-Za-z0-9]{16,}")
CHAT = re.compile(r"aistudio\.google\.com/prompts/[A-Za-z0-9_\-]{8,}")   # 個人のチャットの頁の識別子（ログインの要る頁——v5.10 の束には無かった）
CP = lambda s: '"".join(chr(c) for c in (' + ", ".join("0x%04X" % ord(ch) for ch in s) + '))'
CODE_NAME = [('"' + NAME + '"', CP(NAME)), ('"' + NAME[:2] + '"', CP(NAME[:2])), ('"' + NAME[2:] + '"', CP(NAME[2:]))]


def sha(b):
    return hashlib.sha256(b).hexdigest().upper()


assert not os.path.exists(DST), ("既にある", DST)
masked, out = {}, []
for rel, src in SRC:
    t = io.open(src, encoding="utf-8", newline="").read()
    assert "\r" not in t, (rel, "CR")
    n_local = {}
    for s, rep in MASK:
        c = t.count(s)
        if c:
            t = t.replace(s, rep)
            n_local[rep] = n_local.get(rep, 0) + c
    c = len(UID.findall(t))
    if c:
        t = UID.sub("〔伏せた〕", t)
        n_local["〔伏せた〕（アカウントの識別子）"] = c
    c = len(CHAT.findall(t))
    if c:
        t = CHAT.sub("aistudio.google.com/prompts/〔伏せた〕", t)
        n_local["〔伏せた〕（AI Studio のチャットの識別子）"] = c
    if rel.endswith(".py"):
        for s, rep in CODE_NAME:
            c = t.count(s)
            if c:
                t = t.replace(s, rep)
                n_local["名の字を符号の形に"] = n_local.get("名の字を符号の形に", 0) + c
    assert t.count(NAME[:2]) == 0 and t.count(NAME[2:]) == 0, (rel, "名の字")
    assert not MAIL.search(t), (rel, "メールのアドレスの形", MAIL.search(t).group(0)[:3] if MAIL.search(t) else "")
    assert not any(k.search(t) for k in KEYS), (rel, "鍵の形")
    assert RK not in t and EL not in t, (rel, "鍵のファイルの名の残り")
    assert not any(w in t for w in WORDS), (rel, "伏せる約束の語")
    assert not CTRL.search(t), (rel, "制御文字")
    if n_local:
        masked[rel] = n_local
    out.append((rel, t))
rels = [r for r, _ in out]
assert len(rels) == len(set(rels)), "同じ道が二度"
rows = []
for rel, t in out:
    dst = os.path.join(DST, *rel.split("/"))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with io.open(dst, "x", encoding="utf-8", newline="\n") as f:
        f.write(t)
    b = open(dst, "rb").read()
    assert b.decode("utf-8") == t
    rows.append((rel, sha(b)[:16], len(b)))
left = {}
for rel, t in out:
    c = t.count("C:" + BS + "Users" + BS + "PC") + t.count("C:" + BS + BS + "Users" + BS + BS + "PC") + t.count("C:/Users/PC") + t.count("/c/Users/PC")
    if c:
        left[rel] = c
# README：頭に伏せの数と収載の表を埋める
head = io.open(os.path.join(V511, "records", "bundle-README-head.md"), encoding="utf-8").read()
mk = "\n".join("- `%s`：%s" % (rel, "・".join("%s %d" % (k, v) for k, v in d.items())) for rel, d in masked.items())
tot = {}
for d in masked.values():
    for k, v in d.items():
        tot[k] = tot.get(k, 0) + v
mk += "\n\n計：" + "・".join("%s %d" % (k, v) for k, v in tot.items()) + "。手元の住所の残り（公開の置き場の道など——伏せない）：" + \
      ("・".join("`%s` %d" % (k, v) for k, v in left.items()) if left else "0") + "。"
files = "| ファイル | SHA-256 先頭16桁 | バイト |\n|---|---|---|\n" + "\n".join("| `%s` | `%s` | %d |" % r for r in rows)
readme = head.replace("@@MASKED@@", mk).replace("@@FILES@@", files)
assert "@@" not in readme and not CTRL.search(readme) and NAME[:2] not in readme and not MAIL.search(readme)
with io.open(os.path.join(DST, "README.md"), "x", encoding="utf-8", newline="\n") as f:
    f.write(readme)
rb = open(os.path.join(DST, "README.md"), "rb").read()
print(json.dumps({"files": len(rows) + 1, "bytes": sum(r[2] for r in rows) + len(rb), "masked_total": tot, "local_paths_left": left,
                  "README": sha(rb)[:16]}, ensure_ascii=False, indent=1))
