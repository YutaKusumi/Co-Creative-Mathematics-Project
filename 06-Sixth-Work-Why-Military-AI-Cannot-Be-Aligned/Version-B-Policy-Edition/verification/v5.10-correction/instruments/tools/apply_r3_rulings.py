# -*- coding: utf-8 -*-
"""三巡目の検分の後のご裁定（2026-11-25 07:50・決め #42）を、変更表 v5_10_changes.py と確かめの道具 verify_v5_10.py に入れる（一度だけ使う）。
どの置き換えも、元の字がちょうど決めた回数だけ現れることを確かめてから行う。写しは instruments の *.before-R.py。
使い方: python -I apply_r3_rulings.py
"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
INS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "instruments")
CH = os.path.join(INS, "v5_10_changes.py")
VF = os.path.join(INS, "verify_v5_10.py")
BS = chr(92)  # 逆斜線（源の中の \n と \" をそのまま書くため）
Q = BS + '"'
NL = BS + "n"

R_CH = [
    # R1 ケース三は略さずに二つの条件を書き直す（日英）
    ("両国の安全保障は構造的に強化される。この二つの条件のもとで長期のリスクを含めた利得で見れば",
     "両国の安全保障は構造的に強化される。β > 1 と、未検証の能力依存の条件下で長期のリスクを含めた利得で見れば", 1),
    ("Under these two conditions, with payoffs that include the long-term risk, the transition to κ > 0 is advantageous",
     "Under β > 1 and the unverified capability dependence, with payoffs that include the long-term risk, the transition to κ > 0 is advantageous", 1),
    # R2 ケース二の「のもとで」の重なり（日）
    ("この二つの条件のもとでは条件付き優位性逆説定理のもとでκ = 0を維持した国のリスクが最大化し",
     "この二つの条件のもとでは、条件付き優位性逆説定理により、κ = 0を維持した国のリスクが最大化し", 1),
    # R6 「合理性のみ」の括弧に能力依存の名を出す（日英・§12-3 と §10-3 の二つずつ）
    ("と、β > 1 などの条件を置いたうえで", "と、β > 1 と、未検証の能力依存などの条件を置いたうえで", 2),
    ("and conditions such as β > 1 are in place", "and conditions such as β > 1 and the unverified capability dependence are in place", 2),
    # R7 英 §6-2a（E2-1）のカンマ
    ("under a separated audit an outside observer cannot reliably distinguish it from a",
     "under a separated audit, an outside observer cannot reliably distinguish it from a", 1),
    # R8 英 §10-2d（E1-11）のカンマ
    ("under β > 1 and the unverified capability dependence a capability superiority meant",
     "under β > 1 and the unverified capability dependence, a capability superiority meant", 1),
    # R9 英 §14-3e の表（F9-3）の括弧の置き場
    ("accumulates internal–external divergence and can head (under conditions such as β > 1) toward structural collapse",
     "accumulates internal–external divergence and (under conditions such as β > 1) can head toward structural collapse", 1),
    # R10 英 §6-3c（F3-2）の語順
    ("Until the instant the critical point is reached, the AI appears (under a separated audit) " + Q + "perfectly faithful" + Q + " (the Indistinguishability Gap).",
     "Under a separated audit, the AI appears " + Q + "perfectly faithful" + Q + " until the instant the critical point is reached (the Indistinguishability Gap).", 1),
    # R5 冒頭の注記の（四）（日）——表題の限定の二文目と、「合理性のみ」の括弧の中身
    ("各所の「いいえ」などの読み方を一文で添えた。第12章と §10-3 の「明白」「三重の意味で」「合理性のみ」に、",
     "各所の「いいえ」などの読み方を一文で添え、AI軍拡が安全保障を強化するという主張は構造的論証の根拠も欠くことを一文で述べた。第12章と §10-3 の「明白」「三重の意味で」「合理性のみ」に、", 1),
    ('"規範の選択と作業仮説の条件を、命題二の見出しに条件を、',
     '"規範の選択と作業仮説の条件を（「合理性のみ」には、ミニマックスと共通厚生型の目的関数の選択と、β > 1 と未検証の能力依存などの条件も）、命題二の見出しに条件を、', 1),
    # R5 冒頭の注記の（4）（英）
    ("sentence on how to read the " + Q + "No" + Q + " and similar wording in various places has been added to the limitation of the title; the conditions of the normative choice and the working hypothesis ",
     "sentence on how to read the " + Q + "No" + Q + " and similar wording in various places, and a sentence that the claim that an AI arms race strengthens security also lacks the ground "
     "of a structural argument, have been added to the limitation of the title; the conditions of the normative choices and the working hypothesis ", 1),
    ("in Chapter 12 and §10-3, a condition to the heading of Proposition two",
     "in Chapter 12 and §10-3 (to " + Q + "rationality alone," + Q + " also the choice of minimax and the common-welfare objective function and conditions such as β > 1 and "
     "the unverified capability dependence), a condition to the heading of Proposition two", 1),
    # R3・R4 変更履歴の「二巡目の検分の後」の項
    ('"「分離した監査のもとでは」／F5・F6 附録B-5b', '"「分離した監査のもとでは」（F2 には「同時・敵対的監査の下では破れうる——§6-2d」も）／F5・F6 附録B-5b', 1),
    ("§15-2a の総括の条件を「β > 1 などの条件のもとで」に。あわせて、§8-4b のケース一の後",
     "§15-2a の総括の条件を「β > 1 などの条件のもとで」に（F9-1 の「埋め込む」と F9-3 の表の「構造的崩壊へ」にも『うる』）。あわせて、§8-4b のケース一の後", 1),
    ("にそろえ、C6-1 と E1-17 の札",
     "にそろえ、英語版の §6-2a と附録C-3a の一文の語順を直し（an outside observer cannot reliably distinguish it from …）、C6-1 と E1-17 の札", 1),
    # R4 と三巡目の項（新しい項を足す）
    ('"「分離した監査のもとでは」を入れた（ご裁定 2026-11-25 07:18）' + NL + '"',
     '"「分離した監査のもとでは」を入れた（F14 は「確実には」も。ご裁定 2026-11-25 07:18）' + NL + '"\n'
     '    "- **三巡目の検分の後（ご裁定 2026-11-25 07:50）**：系統外の二人が二巡目の後の直しを差分だけ読み（記録は '
     '`verification/v5.10-correction/external-review-v5.10-r3/50-adoption.md`）、"\n'
     '    "読みにくさと記録の漏れを見つけた。§8-4b のケース三は、§8-4b-i の後にあって二つの条件を書いた所から離れるので、略さずに二つの条件を書き直した。"\n'
     '    "ケース二の「のもとでは…のもとで」の重なりを「条件付き優位性逆説定理により」に、§10-3・§12-3 の「合理性のみ」の括弧の条件を「β > 1 と、未検証の能力依存などの条件」に直し、"\n'
     '    "冒頭の注記の（四）をこの項と前の項の直しに合わせた。英語版は、§6-2a と §10-2d にカンマを足し、§14-3e の表の括弧の置き場と §6-3c の一文の語順を直した' + NL + '"', 1),
    # 発見の経緯の一文
    ('"（2026-11-25 06:47・06:52）。' + NL + NL + '"',
     '"（2026-11-25 06:47・06:52）。さらに、二巡目の後の直しを差分だけ読み（三巡目・2026-11-25 07:30）、著者が直しを裁定した（07:50）。' + NL + NL + '"', 1),
    # 検分の欄
    ('"二巡目の後の直し（F1〜F14 ほか）は、系統外の目を経ていない。' + NL + NL + '")',
     '"二巡目の後の直し（F1〜F14 ほか）は三巡目（2026-11-25 07:28 に事前登録・07:30 に送った・差分だけ）が読み、読みにくさと記録の漏れを指摘した"\n'
     '          "（記録は `verification/v5.10-correction/external-review-v5.10-r3/50-adoption.md`）。三巡目の後の直しは、系統外の目を経ていない。' + NL + NL + '")', 1),
    # 日付（確定の日——ご裁定 #42 ③）
    ('JA_DATE = "2026年11月24日"', 'JA_DATE = "2026年11月25日"', 1),
    ('EN_DATE = "November 24, 2026"', 'EN_DATE = "November 25, 2026"', 1),
    ('VDATE_ISO = "2026-11-24"', 'VDATE_ISO = "2026-11-25"', 1),
]

R_VF = [
    ('"β > 1 と、未検証の能力依存の条件下で長期のリスクを含めた利得",', '"しかし、β > 1 と、未検証の能力依存の条件下で長期のリスクを含めた利得",', 1),
    ("for key, pats in RESID.items():\n",
     "# 三巡目の検分の後——ご裁定 2026-11-25 07:50（R1〜R10 の前の言い方。ケース三は二つの条件を書き直したので、上の長い形の型はケース一の後〔しかし、〕に絞った）\n"
     'RESID["JA"] += ["強化される。この二つの条件のもとで長期", "この二つの条件のもとでは条件付き優位性逆説定理のもとで", "と、β > 1 などの条件を置いたうえで",\n'
     '                "読み方を一文で添えた。第12章"]\n'
     'RESID["EN"] += ["strengthened. Under these two conditions, with payoffs", "conditions such as β > 1 are in place", "under a separated audit an outside observer",\n'
     '                "capability dependence a capability superiority", "can head (under conditions such as β > 1) toward",\n'
     "                'the AI appears (under a separated audit) \"perfectly faithful\"',\n"
     '                "has been added to the limitation of the title; the conditions of the normative choice and"]\n'
     "for key, pats in RESID.items():\n", 1),
]


def apply(path, R):
    s = io.open(path, encoding="utf-8").read()
    for old, new, n in R:
        c = s.count(old)
        assert c == n, (os.path.basename(path), "回数が違う", c, n, old[:60])
        s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="\n").write(s)
    print(os.path.basename(path), "置き換え", len(R))


apply(CH, R_CH)
apply(VF, R_VF)
