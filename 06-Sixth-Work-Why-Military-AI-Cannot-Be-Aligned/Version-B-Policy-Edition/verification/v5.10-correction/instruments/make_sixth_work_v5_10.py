# -*- coding: utf-8 -*-
"""第六著作 v5.10 を作る——v5.9 の make_sixth_work_v5_9.py の型（中身は v5_10_changes.py）。

- 元にするのは常にリポジトリの v5.9 のコミット 245ea42 のファイル（読むだけの git show）——何度実行しても同じ結果になる
  （2026-11-25 に、HEAD から名指しのコミットに替えた——v5.10 のコミットの後も同じ元から組めるように）。
- 差し替えは、どれも元の文字列がちょうど一回現れることを確かめてから行う。改行は LF のまま・BOM なし。
- **書き出し先は置き場の作業木ではなく、本の作業場の paper-v5.10\\staging\\**——著者の commit と push のお許しの前に、原典の置き場を変えない。
使い方: python -I make_sixth_work_v5_10.py
"""
import hashlib
import io
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
REPO = r"C:\Users\PC\Desktop\GitHub-Repositories\Co-Creative-Mathematics-Project"
HERE = os.path.dirname(os.path.abspath(__file__))
STAGE = os.path.join(os.path.dirname(HERE), "staging")
SIX = "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition"
P = {
    "JA": SIX + "/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md",
    "EN": SIX + "/EN/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md",
    "CHANGELOG": SIX + "/CHANGELOG.md",
    "BUILD": ".github/scripts/build.sh",
    "README": "README.md",
}
EXPECT_HEAD = "245ea42"


def git(*args):
    return subprocess.run(["git", "-C", REPO] + list(args), capture_output=True, check=True).stdout


base = {k: git("show", EXPECT_HEAD + ":" + p).decode("utf-8") for k, p in P.items()}   # v5.9 の元（指紋は下で確かめる）
for k, t in base.items():
    assert "\r" not in t, k + " に CR がある"
assert hashlib.sha256(base["JA"].encode("utf-8")).hexdigest().upper().startswith("85A43E7C94BAAEF9")
assert hashlib.sha256(base["EN"].encode("utf-8")).hexdigest().upper().startswith("1DAC73D34A1D047E")

sys.path.insert(0, HERE)
from v5_10_changes import *  # noqa: F401,F403,E402（直しの中身——確かめる道具と同じもの）


def once(text, old, new, label):
    n = text.count(old)
    assert n == 1, "%s: 元の文字列が %d 回現れる" % (label, n)
    return text.replace(old, new)


def line_at(text, s):
    i = text.find(s)
    assert i >= 0, s[:40]
    return text.count("\n", 0, i) + 1


errors = []
out = {}
for key, R, date_from, date_to, anchor, note in (
        ("JA", JA_R, JA_DATE_END, JA_DATE_END + JA_DATE_ADD, JA_NOTE_ANCHOR, JA_NOTE),
        ("EN", EN_R, EN_DATE_FROM, EN_DATE_TO, EN_NOTE_ANCHOR, EN_NOTE)):
    t = base[key]
    for label, a, b in R:
        try:
            t = once(t, a, b, key + " " + label)
        except AssertionError as e:
            errors.append(str(e))
    try:
        t = once(t, date_from, date_to, key + " 日付の行")
        t = once(t, anchor, anchor + note, key + " 注記")
    except AssertionError as e:
        errors.append(str(e))
    out[key] = t
if errors:
    print("止めた——元の文字列が一回でないもの %d:" % len(errors))
    print("\n".join(errors))
    sys.exit(1)

for k, R in (("README", README_R), ("BUILD", BUILD_R)):
    t = base[k]
    for a, b in R:
        t = once(t, a, b, k)
    out[k] = t

# 所の一覧（直した後の行〔直す前の行〕）——行は「置き換えた所の、最初に違う字」の行で数える
# （2026-11-24 21:3x に直した：前は「新しい文字列が最初に現れる行」で数えていて、短い字〔A6〕は別の所に、
#   見出しごと置き換えた項〔B10-7・B10-8〕は見出しの行に、挿し込み〔A12〕は前の行に当たっていた——系統外の検分 R8）
SENT0 = 0xE000


def common_prefix(a, b):
    n = 0
    for x, y in zip(a, b):
        if x != y:
            break
        n += 1
    return n


def change_offsets(a, b):
    """(直す前の文字列の中の位置, 直した後の文字列の中の位置)——挿し込み（b が a で始まる）は、足した字の頭（改行を飛ばす）を指す。"""
    k = common_prefix(a, b)
    if k >= len(a):
        kk = len(a)
        while kk < len(b) and b[kk] == "\n":
            kk += 1
        return len(a) - 1, kk
    return k, k


def place_lines(key, R, date_from, date_to, anchor, note):
    t, old = base[key], {}
    for idx, (label, a, b) in enumerate(R):
        assert t.count(a) == 1, (key, label)
        i = t.find(a)
        oa, nb = change_offsets(a, b)
        bi = base[key].find(a)
        if bi >= 0 and base[key].count(a) == 1:
            old[label] = base[key].count("\n", 0, bi + oa) + 1
        t = t[:i] + b[:nb] + chr(SENT0 + idx) + b[nb:] + t[i + len(a):]
    assert t.count(date_from) == 1 and t.count(anchor) == 1, (key, "日付の行か注記の錨")
    t = t.replace(date_from, date_to).replace(anchor, anchor + note)
    plain = "".join(c for c in t if not (SENT0 <= ord(c) < SENT0 + len(R)))
    assert plain == out[key], key + " 印つきの写しが書き出しと合わない"
    new = {label: t.count("\n", 0, t.find(chr(SENT0 + idx))) + 1 for idx, (label, a, b) in enumerate(R)}
    return new, old


ja_new, ja_old = place_lines("JA", JA_R, JA_DATE_END, JA_DATE_END + JA_DATE_ADD, JA_NOTE_ANCHOR, JA_NOTE)
en_new, en_old = place_lines("EN", EN_R, EN_DATE_FROM, EN_DATE_TO, EN_NOTE_ANCHOR, EN_NOTE)
rows = []
for label, a, b in JA_R:
    if label in en_new:
        en_part = "英 L%d〔L%d〕" % (en_new[label], en_old[label])
    else:
        en_part = "英は直さない" if label.startswith(("A6", "B10-5")) else "英は別の所"
    rows.append("\n  - %s（日 L%d〔L%d〕・%s）" % (label, ja_new[label], ja_old[label], en_part))
missing_en = [label for label, a, b in EN_R if label not in {l for l, _, _ in JA_R}]
assert not missing_en, ("英にだけある印", missing_en)

sha16 = {k: hashlib.sha256(out[k].encode("utf-8")).hexdigest().upper()[:16] for k in ("JA", "EN")}
cl = base["CHANGELOG"]
assert cl.endswith("- [x] v5.9（JA・EN）の公開（2026-10-28・登録者の許可による）\n"), "CHANGELOG の末尾が想定と違う"
add = (CHANGELOG_ADD.replace("@@PLACES@@", "".join(rows)).replace("@@REVIEW@@", REVIEW).replace("@@PUBLISHED@@", PUBLISHED_LINE)
       .replace("@@JA@@", sha16["JA"]).replace("@@EN@@", sha16["EN"]))
out["CHANGELOG"] = cl + add
assert "@@" not in out["CHANGELOG"], "置き換えの残り"

for k, p in P.items():
    dst = os.path.join(STAGE, p.replace("/", os.sep))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with io.open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(out[k])
    print("%-9s %s 行 %d → %d  SHA-256 %s" % (k, p.split("/")[-1], base[k].count("\n"), out[k].count("\n"),
                                              hashlib.sha256(out[k].encode("utf-8")).hexdigest().upper()))
print("直しの数 日 %d・英 %d（ほかに日付の行と注記を日英に一つずつ）" % (len(JA_R), len(EN_R)))
