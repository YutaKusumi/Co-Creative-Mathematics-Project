# -*- coding: utf-8 -*-
"""PDF から頁ごとの字を取り出して、一つの字のファイルに書く（頁の頭に「=== p.N ===」）。読むだけ・上書きしない。
使い方: python -I pdf_text.py <PDF> <出力の .txt>"""
import io
import os
import sys

import pypdf

sys.stdout.reconfigure(encoding="utf-8")
src, dst = sys.argv[1], sys.argv[2]
assert not os.path.exists(dst), "既にある: " + dst
r = pypdf.PdfReader(src)
with io.open(dst, "x", encoding="utf-8", newline="\n") as f:
    for i, pg in enumerate(r.pages, 1):
        try:
            t = pg.extract_text() or ""
        except Exception as e:  # 取り出せない頁は記録だけ
            t = "（取り出せない：%r）" % e
        f.write("=== p.%d ===\n%s\n" % (i, t))
print("頁", len(r.pages), "字", sum(1 for _ in io.open(dst, encoding="utf-8").read()))
