# -*- coding: utf-8 -*-
"""英語版 v5.9 の行を、合言葉（keyword）のまわりだけ表示する（読むだけ）。使い方: python -I show_en.py"""
import hashlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = (r"C:\Users\PC\Desktop\GitHub-Repositories\Co-Creative-Mathematics-Project\06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned"
     r"\Version-B-Policy-Edition\EN\Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md")
b = open(P, "rb").read()
assert hashlib.sha256(b).hexdigest().upper().startswith("1DAC73D34A1D047E")
E = b.decode("utf-8").split("\n")
ITEMS = [
    (439, None), (567, "TAIL"), (623, None), (733, None), (737, None), (753, "structural collapse"), (1031, None), (1035, "perfectly"),
    (1059, "observ"), (1067, None), (1353, "more structurally"), (1417, None), (1567, None), (1751, "high"), (1767, "avoid"), (1773, None),
    (2244, None), (2246, None), (2290, None), (2414, None), (2499, None), (3023, None), (3123, None), (3242, None), (3526, None),
    (3548, "collapse"), (3642, None), (4165, None), (4239, "collapse"), (280, None), (3347, None), (2690, None), (2484, None),
    (1365, None), (124, None), (3363, None), (801, None), (4303, None), (4558, None), (135, "TAIL"), (4611, None), (4305, None),
    (2412, None), (3125, None),
]
for n, key in ITEMS:
    s = E[n - 1]
    if key == "TAIL":
        print("EN%d …%s" % (n, s[-330:]))
    elif key and key in s:
        i = s.find(key)
        print("EN%d …%s…" % (n, s[max(0, i - 200):i + 260]))
    else:
        print("EN%d %s" % (n, s[:560]))
    print()
