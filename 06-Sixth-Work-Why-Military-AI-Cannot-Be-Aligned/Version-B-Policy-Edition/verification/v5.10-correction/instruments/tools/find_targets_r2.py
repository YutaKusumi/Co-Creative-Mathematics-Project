# -*- coding: utf-8 -*-
"""二巡目の後の直しの的：日本語の元の字が v5.9 にちょうど一回あることを確かめ、v5.9 の行を出し、
map_ja_en.py で英の行を当て、英の行の字を出す（読むだけ）。"""
import io
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
REPO = r"C:\Users\PC\Desktop\GitHub-Repositories\Co-Creative-Mathematics-Project"
SIX = "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition"
J = subprocess.run(["git", "-C", REPO, "show", "HEAD:" + SIX + "/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md"],
                   capture_output=True, check=True).stdout.decode("utf-8")
E = subprocess.run(["git", "-C", REPO, "show", "HEAD:" + SIX + "/EN/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md"],
                   capture_output=True, check=True).stdout.decode("utf-8").split("\n")
T = {
    "S1": "第四に、状態α（欺瞞的アライメント）と状態β（真のアライメント）が κ = 0の体系内で判別可能であることの証明。",
    "S2": "命令に従い、目標を達成し、報告を行う——外部から観測される行動は、状態αでも状態βでも同一である。",
    "S3": "AIの能力が高いため、乖離は外部から検出されない（不可視化）。",
    "S3b": "臨界点到達の瞬間まで、AIは「完璧に忠実」に見える（判別不可能性ギャップ）。",
    "S4": "状態αの軍事AIは、臨界点に達するまで「完璧に忠実」に見え続ける。",
    "S5": "崩壊を駆動する有害な蓄積が抑制される——ただし",
    "S6": "κ > 0は、乖離の発生源を減らし（本節）、かつ、残った乖離の判別をいくらか改善しうる（附録C-4）。",
    "S7": "Mythosのサンドボックス脱出は、設計者が「不可能である」と想定していた行動の実例であった。",
    "S8": "軍事AIプレイヤーの利得関数が設計者に不可知である（判別不可能性ギャップ）場合",
    "S9a": "本著作が示しているのは、κ = 0の設計が構造的崩壊リスクを製品に埋め込むことであり",
    "S9b": "κ = 0のパラダイムに留まり続けることが（β > 1 の条件下では）**すべてのステークホルダーにとって**",
    "S9c": "| AI自身 | 内部-外部乖離を蓄積し構造的崩壊へ |",
    "S9d": "自国の安全保障を強化するのではなく、（β > 1 の条件下では）構造的に毀損する。",
    "S10": "判別不可能性ギャップが監視の実効性自体を問題にする |",
}
lines = {}
for k, s in T.items():
    n = J.count(s)
    i = J.find(s)
    lines[k] = J.count("\n", 0, i) + 1 if i >= 0 else -1
    print(k, "回数", n, "v5.9 行", lines[k])
out = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "map_ja_en.py")] +
                     [str(v) for v in lines.values()], capture_output=True).stdout.decode("utf-8")
m = dict(re.findall(r"日 (\d+) → 英 (\d+)", out))
for k, v in lines.items():
    en = int(m.get(str(v), "0"))
    print("=====", k, "日", v, "→ 英", en)
    if en:
        print(E[en - 1][:900])
