# -*- coding: utf-8 -*-
"""原典 v5.9（日英）で、v5.10 の直しの候補と同じ型の言い方を全文から探す（読むだけ）。v5.9 の sweep_v59.py の型。
候補ごとに、日英の正規表現に当たる行の番号と、当たった所の前後 60 字を書き出す。
使い方: python -I sweep_v510.py <出力ファイル>"""
import hashlib
import io
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
R = (r"C:\Users\PC\Desktop\GitHub-Repositories\Co-Creative-Mathematics-Project\06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned"
     r"\Version-B-Policy-Edition")
PJ = R + r"\JA\Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md"
PE = R + r"\EN\Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md"
bj, be = open(PJ, "rb").read(), open(PE, "rb").read()
assert hashlib.sha256(bj).hexdigest().upper().startswith("85A43E7C94BAAEF9")
assert hashlib.sha256(be).hexdigest().upper().startswith("1DAC73D34A1D047E")
JA, EN = bj.decode("utf-8").split("\n"), be.decode("utf-8").split("\n")

# (候補, 日の型, 英の型)
SWEEPS = [
    ("A1 指し（第6・7・9章の節）", r"第9章9-4|第6章6-3|第7章7-3|9-4（|6-3（", r"9-4 \(|6-3 \(|7-3 \(|Chapter 9 9-4|Chapter 6 6-3|§9-4|§6-3"),
    ("A2 反証の条件の列", r"反証[一二三四五]|反証可能|反証条件|反証の(条件|一覧)|以下のいずれか", r"[Rr]efutation [1-5]|falsifiab|falsification condition|one of the following"),
    ("A3 勝者・勝つこと", r"勝者|競争に勝|勝つ側|勝つこと", r"\bwinner|winning|wins the"),
    ("A4 中心的論証・主柱", r"中心的論証|中心論証|主柱|中核的論証|核心的主張", r"central argument|main pillar|principal pillar|core claim|central claim"),
    ("A5 共有する目標", r"目標を共有|共有している|共有する目標|目標は同じ|共有する正当", r"share[sd]? the goal|shared goal|share .{0,20}goal"),
    ("A6 制御不(可)能性", r"制御不可能性|制御不能性", r"[Uu]ncontrollab"),
    ("A7 Bostrom・参考文献の見出し", r"Bostrom|^#+ .*参考文献", r"Bostrom|^#+ .*(References|Bibliography)"),
    ("B1 補助・中心（第9章まわり）", r"補助的論証|補助的|中心とする|中心的役割", r"auxiliary|supplementary argument|centered on|central role"),
    ("B2 いいえ・達成しえない", r"\*\*いいえ。\*\*|達成しえない|最大のリスクにさらす", r"\*\*No\.\*\*|cannot structurally achieve|greatest risk"),
    ("B3 明白・三重・合理性のみ", r"明白|三重の意味|合理性のみ|明らかに", r"\bevident|\bobvious|threefold|rationality alone"),
    ("B4 命題一〜三の見出し", r"\*\*命題[一二三]", r"\*\*Proposition (one|two|three)"),
    ("C1 α = k·P·C・能力依存", r"k \* P \* C|k·P·C|k \\cdot P \\cdot C|k · P · C|C\^gamma|C\^\{?\\gamma|能力.{0,12}(加速|短縮|比例)|T\* を短縮|T\*.{0,6}減少",
     r"k \* P \* C|k · P · C|k \\cdot P \\cdot C|k·P·C|C\^γ|C\^\{?\\gamma|capabilit.{0,30}(accelerat|shorten|proportional)|shortens T\*"),
    ("C2 κ の定義の文", r"κ ?= ?0(とは|のとき|は|:|\*\*:)|\\kappa ?= ?0|κ ?> ?0(とは|は)|危害の最小化|害悪の最小化|危害が.{0,10}制約条件",
     r"κ ?= ?0 (denotes|is|means|when)|\\kappa ?= ?0|harm minimi|minimi[sz]ation of harm|minimi[sz]ing harm|harm .{0,30}constraint"),
    ("C3 Mythos級以上", r"Mythos ?(Preview ?)?級以上|Mythos ?(Preview ?)?級", r"Mythos(-| )(Preview-)?class|level of (Claude )?Mythos|at or above .{0,30}Mythos"),
    ("C4 射程（軍事AI・LAWS・自律）", r"(軍事AI|軍事 AI|LAWS|自律型).{0,40}射程|射程.{0,40}(軍事AI|LAWS|自律|本文)|自律型兵器に限定",
     r"scope.{0,60}(military|LAWS|autonomous|body)|(military AI|LAWS).{0,60}scope|not limited to autonomous"),
    ("C5 作業仮説", r"作業仮説", r"working hypothesis"),
    ("C6 IDA の定義・方向", r"IDA（|内発的方向性（|IDAの方向|IDAが存在|IDAの存否", r"IDA \(|direction of IDA|IDA exists|existence of IDA"),
    ("D2 七つ・六つの数え", r"七つの|六つの(定理|主張|論証)|五主張|五つの主張", r"seven (theorems|propositions|claims)|six (theorems|claims|arguments)|five claims"),
]

out = io.open(sys.argv[1], "x", encoding="utf-8", newline="\n")
out.write("# 同じ型の洗い直し（v5.9・日 85A43E7C…・英 1DAC73D3…）——当たりの前後 60 字\n\n")
for key, pj, pe in SWEEPS:
    for name, Lx, pat in (("JA", JA, pj), ("EN", EN, pe)):
        rx = re.compile(pat)
        hits = []
        for i, line in enumerate(Lx, 1):
            for m in rx.finditer(line):
                a, b = max(0, m.start() - 60), min(len(line), m.end() + 60)
                hits.append("  %s %d | %s" % (name, i, line[a:b]))
        out.write("## %s %s /%s/ 当たり %d\n" % (key, name, pat, len(hits)))
        out.write("\n".join(hits) + ("\n" if hits else ""))
        out.write("\n")
        print(key, name, len(hits))
out.close()
