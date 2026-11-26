# -*- coding: utf-8 -*-
"""第六著作 v5.11 の書き出し（paper-v5.11\\staging\\）を、元（公開の置き場の 850fbf0）と照らす（読むだけ）——座長・2026-11-26。
照らすこと：
 1. 日英：行の数が版の注記の分（2）だけ増える／直した行・日付の行・注記の行のほかは、元と一字も違わない（注記より後は 2 行ずれて照らす）。
 2. 日英：直しの各々——替えた後の字がその行にある・替える前の字がその行に残らない（替えた後の字が替える前の字を含む時は数で照らす）。
 3. 全文：直す前の字が残っていない（型の一覧）・制御文字 0・「\\u」の字が増えない・使わない語（床）が増えない。
 4. README・目次の台本・K15 の二つの README：違う行が見込みの数だけ。CHANGELOG：元が頭にそのまま・置き換えの残り（@@）0。
使い方: python -I -X utf8 verify_v5_11.py
"""
import io
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
STAGE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(HERE), "staging")   # 引数で控えの staging を渡すと、新しい照らしが前の書き出しで NG になるかを見られる（変異の照らし）
REPO = r"C:\Users\PC\Desktop\GitHub-Repositories\Co-Creative-Mathematics-Project"
sys.path.insert(0, HERE)
import v5_11_changes as C  # noqa: E402

SIX = "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition"
P = {"JA": SIX + "/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md", "EN": SIX + "/EN/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md",
     "CHANGELOG": SIX + "/CHANGELOG.md", "README": "README.md", "BUILD": ".github/scripts/build.sh",
     "TOY05": "toy-model-verification/05-second-work-steering-and-watching/README.md",
     "TOY06": "toy-model-verification/06-sixth-work-contradiction-and-collapse/README.md"}
base = {k: subprocess.run(["git", "-C", REPO, "show", "850fbf0:" + p], capture_output=True, check=True).stdout.decode("utf-8") for k, p in P.items()}
out = {k: io.open(os.path.join(STAGE, p.replace("/", os.sep)), encoding="utf-8").read() for k, p in P.items()}
ok, ng = [], []


def check(cond, msg):
    (ok if cond else ng).append(msg)


BS = chr(92)
CTRL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")
for key in ("JA", "EN"):
    B = base[key].split("\n")
    O = out[key].split("\n")
    anchor = (C.JA_NOTE_ANCHOR if key == "JA" else C.EN_NOTE_ANCHOR).rstrip("\n")
    at = next(i for i, s in enumerate(B, 1) if s.endswith(anchor))
    check(len(O) == len(B) + 2, "%s 行の数 %d → %d（+2）" % (key, len(B), len(O)))
    edits = {}
    for label, lang, line, a, b in C.ALL_LINE_EDITS:
        if lang == key:
            edits.setdefault(line, []).append((label, a, b))
    opt = {line: (label, anc, add) for label, lang, line, anc, add in C.K_OPTIONAL if lang == key}
    date_line = next(i for i, s in enumerate(B, 1) if (C.JA_DATE_ANCHOR if key == "JA" else C.EN_DATE_ANCHOR) in s)
    allowed = set(edits) | set(opt) | {date_line}
    diff = []
    for i, s in enumerate(B, 1):
        j = i if i <= at else i + 2
        if O[j - 1] != s:
            diff.append(i)
    check(set(diff) == allowed, "%s 元と違う行 %d・見込み %d（直した行・任意の一文の行・日付の行）%s" % (
        key, len(diff), len(allowed), "" if set(diff) == allowed else "——余り %s／足りない %s" % (sorted(set(diff) - allowed)[:8], sorted(allowed - set(diff))[:8])))
    check(O[at] == "" and O[at + 1].startswith("> **【v5.11" if key == "JA" else "> **[v5.11"), "%s 版の注記が v5.10 の注記の次に入った" % key)
    for line, eds in edits.items():
        j = line if line <= at else line + 2
        s = O[j - 1]
        if line in opt:   # 任意の一文を、替えた字の途中（錨の直後）か行の末尾に足した行——足した字を除いて照らす
            s = s.replace(("" if key == "JA" else " ") + opt[line][2], "")
        for label, a, b in eds:
            check(b in s, "%s %s 替えた後の字がある" % (key, label))
            if a not in b:
                check(a not in s, "%s %s 替える前の字が残らない" % (key, label))
    for line, (label, anc, add) in opt.items():
        j = line if line <= at else line + 2
        check(O[j - 1].count(add) == 1, "%s %s 任意の一文が一度" % (key, label))
    check(not CTRL.search(out[key]), "%s 制御文字 0" % key)
    check(out[key].count(BS + "u") <= base[key].count(BS + "u"), "%s 「\\u」の字が増えない" % key)
    if key == "JA":
        check(out[key].count("床") <= base[key].count("床"), "日 使わない語（床）が増えない")

GONE = {"JA": [r"C^\gamma", "C^gamma", r"C^{\gamma}", "制御不能（発散）", "状態αに見える表現", "corroborate する", "Cannot-Be-Aligned-Version-B-JA.html", "サンドボックス脱出の技術的詳細",
               "バグレポート", "検証7–10）と相互監査", "（κ>0 への移行、第六著作の主旨）", "不可能（命題NC）", "不可能（単調蓄積", "悪化させています", "毀損しています",
               "繰り返し検証された", "命令の矛盾という構造（§3-2c・トイモデル検証済み）が筆頭根拠", "全般に構造的に生じる現象", "計算的に安ければ",
               "Cybersecurity Write-up", "β > 1 という未検証の経験的*条件*に依存する", "閾値を越えたとき」の条件つき",
               "収束と繰り返し照らし合わせて", "閾値が無いこと——定理の文の P(critical)",   # 二巡目の直しの前の字
               "（β > 1 と未検証の能力依存）のもとでのもの", "設計者が「不可能である」と想定していた行動の実例"],   # 決め #237 の直しの前の字
        "EN": ["C^γ", r"C^\gamma", r"C^{\gamma}", '"loss of control (divergence)"', "looks like state α", "Cannot-Be-Aligned-Version-B-EN.html", "technical details of sandbox escape",
               '"bug report."', "verifications 7–10) and their mutual audit", "impossible (Proposition NC)", "worsening it", "worsening the disease", "arises structurally across current frontier models broadly",
               "the detectability and the cost structure of the evaluation context", "Cybersecurity Write-up", "depending on the unverified empirical *condition* β > 1",
               "the structure of contradiction of the orders (§3-2c; confirmed in a toy model) is the leading ground",
               "original address", "no threshold — a threshold distinct", "crosses an unstable threshold sufficiently (or", "threshold-crossing (or feedback",
               "behavioral record, in one of a few rare instances",   # 二巡目の直しの前の字
               "(β > 1 and the unverified capability dependence)", 'an action the designer had assumed to be "impossible."']}   # 決め #237 の直しの前の字
NOTE_LINE = {"JA": C.JA_NOTE.strip("\n"), "EN": C.EN_NOTE.strip("\n")}
for key, pats in GONE.items():
    body = out[key].replace(NOTE_LINE[key], "")   # 版の注記は、直した字を「」で引くことがある——注記の行は数えない
    check(out[key].count(NOTE_LINE[key]) == 1, "%s 版の注記が一度" % key)
    for p in pats:
        check(body.count(p) == 0, "%s 直す前の字が残っていない（版の注記を除く）：%s（元 %d）" % (key, p, base[key].count(p)))

for key, want in (("README", 4), ("BUILD", 2), ("TOY05", 1), ("TOY06", 1)):
    B, O = base[key].split("\n"), out[key].split("\n")
    if len(B) == len(O):
        nd = sum(1 for a, b in zip(B, O) if a != b)
        check(nd <= want and nd >= 1, "%s 違う行 %d（見込み %d まで）" % (key, nd, want))
    else:
        check(out[key].startswith(base[key].split(C.TOY[key][0])[0]) and out[key].count(C.TOY[key][0]) == 1, "%s 注を一か所に足した（行 %d → %d）" % (key, len(B), len(O)))
    check(not CTRL.search(out[key]), "%s 制御文字 0" % key)
check(out["CHANGELOG"].startswith(base["CHANGELOG"]), "CHANGELOG 元が頭にそのまま")
check("@@" not in out["CHANGELOG"], "CHANGELOG 置き換えの残り 0")
check(not CTRL.search(out["CHANGELOG"]), "CHANGELOG 制御文字 0")
# 二巡目の直し（系統外の検分の二巡目の所見）：注記の引用・CHANGELOG の内部の番号・「所」の重なり
check("「β > 1 などの未検証の経験的条件」に広げた" in C.JA_NOTE and "未検証の条件」" not in C.JA_NOTE, "日 版の注記の引用が本文の字（経験的）")
check("\"unverified empirical conditions such as β > 1\"" in C.EN_NOTE and "address" not in C.EN_NOTE, "英 版の注記の引用が本文の字（empirical）・address が無い")
new_cl = out["CHANGELOG"][len(base["CHANGELOG"]):]
for p in ("ご裁定", "#190", "#224", "#229", "未検証の条件（"):
    check(new_cl.count(p) == 0, "CHANGELOG v5.11 の項に「%s」が無い" % p)
check(new_cl.count("未検証の経験的条件（崩壊の定理では復元力による閾値、優位性の定理では能力依存も）") == 1, "CHANGELOG v5.11 の項の ◐ の引用が本文の字")
check(new_cl.count("**発見の経緯**") == 1 and new_cl.count("**検分**") == 1, "CHANGELOG v5.11 の項に発見の経緯と検分が一つずつ")
place_rows = [s for s in new_cl.split("\n") if s.startswith("  - K")]
dup = [s[:12] for s in place_rows if len(s.split("（", 1)[1].rstrip("）").split("／")) != len(set(s.split("（", 1)[1].rstrip("）").split("／")))]
check(place_rows and not dup, "CHANGELOG 所の行 %d・同じ組の重なり 0%s" % (len(place_rows), "" if not dup else "——重なり %s" % dup))
# 決め #237：公開の日・裁定の一文・二巡目の後の直しの列
if C.PUB:
    check("〔公開の日〕" not in out["JA"] + out["EN"] + out["CHANGELOG"] + out["README"] + out["BUILD"] + out["TOY05"] + out["TOY06"]
          and "〔date of publication〕" not in out["EN"] + out["BUILD"], "公開の日の仮の字が残っていない")
    check(new_cl.rstrip("\n").endswith("- [x] v5.11（JA・EN）の公開（" + C.VDATE_ISO + "・登録者の許可による）"), "CHANGELOG の末尾が公開済みの印")
    check(out["JA"].count("> **【v5.11（" + C.JA_DATE + "）】**") == 1 and out["EN"].count("> **[v5.11 (" + C.EN_DATE + ")]**") == 1, "版の注記の頭に公開の日")
check(new_cl.count(C.RULING2) == 1 and new_cl.count(C.R2ADD + "）は、系統外の目を経ていない") == 1, "CHANGELOG に裁定の一文と二巡目の後の直しの列")
for m in ng:
    print("NG：" + m)
print("合格 %d・不合格 %d" % (len(ok), len(ng)))
sys.exit(1 if ng else 0)
