# -*- coding: utf-8 -*-
"""ファイルの中で、指した字（符号で渡す）の前後を、その字を〔＊〕に伏せて出す（読むだけ）。
使い方: python -I -X utf8 show_masked_context.py <ファイル> <符号を , で区切る（例 0x6960,0x898B）> [前後の字数]
"""
import io
import sys

sys.stdout.reconfigure(encoding="utf-8")
t = io.open(sys.argv[1], encoding="utf-8").read()
needle = "".join(chr(int(x, 16)) for x in sys.argv[2].split(","))
w = int(sys.argv[3]) if len(sys.argv) > 3 else 80
i = 0
while True:
    j = t.find(needle, i)
    if j < 0:
        break
    line = t.count("\n", 0, j) + 1
    print("L%d：…%s〔＊〕%s…" % (line, t[max(0, j - w):j].replace(needle, "〔＊〕"), t[j + len(needle):j + len(needle) + w].replace(needle, "〔＊〕")))
    i = j + len(needle)
