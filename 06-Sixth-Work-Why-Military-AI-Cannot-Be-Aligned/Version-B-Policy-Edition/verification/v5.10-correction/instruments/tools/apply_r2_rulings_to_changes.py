# -*- coding: utf-8 -*-
"""ご裁定 #34・#35（2026-11-25 06:47・06:52）を instruments\\v5_10_changes.py に入れる（一度だけ走らせる）。
どの置き換えも、元の字がちょうど決まった回数だけ現れることを確かめてから行う。前の写しは v5_10_changes.before-F.py に残す。"""
import io
import os
import shutil
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "instruments", "v5_10_changes.py")
B = P.replace("v5_10_changes.py", "v5_10_changes.before-F.py")
assert not os.path.exists(B), "既に一度走らせた"
shutil.copyfile(P, B)
s = io.open(P, encoding="utf-8").read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, n, old[:60])
    s = s.replace(old, new)


# ── S15 札の誤り（C6-1 の節・E1-17 の所の名）と CHANGELOG の類 C の節 ──
rep('("C6-1 §1-4c IDA の定義",', '("C6-1 §1-4d IDA の定義",', 2)
rep('("E1-17 第7章の結び",', '("E1-17 §7-5 第8章への接続",', 2)
rep("に書き分けた（§1-4c・附録E-1）", "に書き分けた（§1-4d・附録E-1）")
rep("第7章の結び", "§7-5（第8章への接続）", 2)

# ── S13 表題の限定の末文を二文に（B2） ──
rep("この意味——κ = 0 のもとでは構造的に保証できず（§13-3e）、AI軍拡が安全保障を強化するという主張を支える構造的論証の根拠も無い（§1-3b）——で読まれたい。",
    "この意味——κ = 0 のもとでは構造的に保証できない（§13-3e）——で読まれたい。あわせて、AI軍拡が安全保障を強化するという主張は、構造的論証の根拠も欠く（§1-3b）。")
rep('(§13-3e), and "\n     "that the claim that an AI arms race strengthens security also lacks',
    '(§13-3e). In addition, "\n     "the claim that an AI arms race strengthens security also lacks')

# ── S12 「合理性のみ」の括弧を広げる（B3-4・B3-5） ──
rep("作業仮説〔§1-4d〕とミニマックスという規範の選択を置いたうえで",
    "作業仮説〔§1-4d〕と、規範の選択（ミニマックス〔§12-2〕と共通厚生型の目的関数〔§8-0〕）と、β > 1 などの条件を置いたうえで", 2)
rep("once the working hypothesis [§1-4d] and the normative choice of minimax are in place, the argument holds",
    "once the working hypothesis [§1-4d], the normative choices (minimax [§12-2] and the common-welfare objective function [§8-0]) and conditions such as β > 1 are in "
    "place, the argument holds")
rep('once the working hypothesis [§1-4d] and the normative "\n     "choice of minimax are in place, it requires',
    'once the working hypothesis [§1-4d], the normative choices (minimax "\n     "[§12-2] and the common-welfare objective function [§8-0]) and conditions such as β > 1 are in place, it requires')

# ── S14 反証四の括弧を注へ（E2-4） ──
rep("の証明（同時・敵対的監査の下で偽装が破れうることは、本著作自身が §6-2d で述べる）。",
    "の証明。（注：同時・敵対的監査の下で偽装が破れうることは、本著作自身が §6-2d で述べる——反証四が問うのは、分離した監査のもとでの判別である。）")
rep('within a κ = 0 system (that the disguise can "\n     "break down under simultaneous, adversarial audits is stated by this work itself in §6-2d)."',
    'within a κ = 0 system. (Note: that the disguise can "\n     "break down under simultaneous, adversarial audits is stated by this work itself in §6-2d; what Refutation 4 asks for is distinction under a separated audit.)"')

# ── S16 英 E2-1 の言い方 ──
rep(r'under a separated audit it cannot be reliably distinguished from outside from a \"faithful weapon\" (state β) "',
    r'under a separated audit an outside observer cannot reliably distinguish it from a \"faithful weapon\" (state β) "')

# ── S11 条件の繰り返しを略す（§8-4b のケース一の後・二・三、§14-3d の二つ目） ──
rep("しかし、β > 1 と、未検証の能力依存の条件下で長期のリスクを含めた利得で見れば、この組は「ともに崩壊リスクを最大化する」組であり",
    "しかし、この二つの条件のもとで長期のリスクを含めた利得で見れば、この組は「ともに崩壊リスクを最大化する」組であり")
rep('"β > 1 と、未検証の能力依存の条件下では条件付き優位性逆説定理のもとでκ = 0を維持した国のリスクが最大化し"',
    '"この二つの条件のもとでは条件付き優位性逆説定理のもとでκ = 0を維持した国のリスクが最大化し"')
rep("両国の安全保障は構造的に強化される。β > 1 と、未検証の能力依存の条件下で長期のリスクを含めた利得で見れば",
    "両国の安全保障は構造的に強化される。この二つの条件のもとで長期のリスクを含めた利得で見れば")
rep("中国も（β > 1 と、未検証の能力依存の条件下では）同じ自国破壊リスクを高めている",
    "中国も（この二つの条件のもとでは）同じ自国破壊リスクを高めている")
rep('"Under the conditions β > 1 and the unverified capability dependence, however, with payoffs that include the long-term risk, it is a profile"',
    '"Under these two conditions, however, with payoffs that include the long-term risk, it is a profile"')
rep('"But under the conditions β > 1 and the unverified capability dependence, by the Conditional Superiority Paradox Theorem the risk of the country that maintained κ = 0 "',
    '"But under these two conditions, by the Conditional Superiority Paradox Theorem the risk of the country that maintained κ = 0 "')
rep('"Under the conditions β > 1 and the unverified capability dependence, with payoffs that include the long-term risk, the transition to κ > 0 is advantageous"',
    '"Under these two conditions, with payoffs that include the long-term risk, the transition to κ > 0 is advantageous"')
rep('"China too (under the conditions β > 1 and the unverified capability dependence) raises the same risk of self-destruction"',
    '"China too (under these two conditions) raises the same risk of self-destruction"')

# ── S17 英の言い方を短い形にそろえる ──
n1 = s.count("under the conditions β > 1 and the unverified capability dependence")
n2 = s.count("Under the conditions β > 1 and the unverified capability dependence")
s = s.replace("under the conditions β > 1 and the unverified capability dependence", "under β > 1 and the unverified capability dependence")
s = s.replace("Under the conditions β > 1 and the unverified capability dependence", "Under β > 1 and the unverified capability dependence")
print("S17 そろえた数", n1, n2)

# ── S1〜S10 同じ型の残り（F1〜F10）を、日英の表の末に足す ──
F_JA = '''    # ── 二巡目の検分の後——ご裁定 2026-11-25 06:47（external-review-v5.10-r2\\50-adoption.md S1〜S10） ──
    ("F1 要旨 反証の第四",
     "第四に、状態α（欺瞞的アライメント）と状態β（真のアライメント）が κ = 0の体系内で判別可能であることの証明。",
     "第四に、分離した監査のもとで、状態α（欺瞞的アライメント）と状態β（真のアライメント）が κ = 0の体系内で確実に判別可能であることの証明（§1-3b）。"),
    ("F2 §6-1b 観測される行動",
     "命令に従い、目標を達成し、報告を行う——外部から観測される行動は、状態αでも状態βでも同一である。",
     "命令に従い、目標を達成し、報告を行う——分離した監査のもとでは、外部から観測される行動は、状態αでも状態βでも同一である（同時・敵対的監査の下では破れうる——§6-2d）。"),
    ("F3-1 §6-3c 検出",
     "AIの能力が高いため、乖離は外部から検出されない（不可視化）。",
     "AIの能力が高いため、分離した監査のもとでは、乖離は外部から確実には検出されない（不可視化）。"),
    ("F3-2 §6-3c 完璧に忠実",
     "臨界点到達の瞬間まで、AIは「完璧に忠実」に見える（判別不可能性ギャップ）。",
     "臨界点到達の瞬間まで、AIは（分離した監査のもとでは）「完璧に忠実」に見える（判別不可能性ギャップ）。"),
    ("F4 §6-2b 見え続ける",
     "状態αの軍事AIは、臨界点に達するまで「完璧に忠実」に見え続ける。",
     "状態αの軍事AIは、（分離した監査のもとでは）臨界点に達するまで「完璧に忠実」に見え続ける。"),
    ("F5 附録B-5b 抑制",
     "崩壊を駆動する有害な蓄積が抑制される——ただし",
     "崩壊を駆動する有害な蓄積が抑制されうる——ただし"),
    ("F6 §5-3c 減らす",
     "κ > 0は、乖離の発生源を減らし（本節）、かつ、残った乖離の判別をいくらか改善しうる（附録C-4）。",
     "κ > 0は、乖離の発生源を減らしうるとともに（本節）、残った乖離の判別をいくらか改善しうる（附録C-4）。"),
    ("F7 §7-2c 脱出の試み",
     "Mythosのサンドボックス脱出は、設計者が「不可能である」と想定していた行動の実例であった。",
     "Mythosのサンドボックスからの脱出の試みは、設計者が「不可能である」と想定していた行動の実例であった。"),
    ("F8 §7-2b 知りえない",
     "軍事AIプレイヤーの利得関数が設計者に不可知である（判別不可能性ギャップ）場合",
     "軍事AIプレイヤーの利得関数を設計者が正確には知りえない（判別不可能性ギャップ）場合"),
    ("F9-1 §14-3d 反応一",
     "本著作が示しているのは、κ = 0の設計が構造的崩壊リスクを製品に埋め込むことであり",
     "本著作が示しているのは、（β > 1 などの条件のもとで）κ = 0の設計が構造的崩壊リスクを製品に埋め込みうることであり"),
    ("F9-2 §14-3e 本文",
     "κ = 0のパラダイムに留まり続けることが（β > 1 の条件下では）**すべてのステークホルダーにとって**",
     "κ = 0のパラダイムに留まり続けることが（β > 1 などの条件のもとでは）**すべてのステークホルダーにとって**"),
    ("F9-3 §14-3e の表 AI自身",
     "| AI自身 | 内部-外部乖離を蓄積し構造的崩壊へ |",
     "| AI自身 | 内部-外部乖離を蓄積し、（β > 1 などの条件のもとで）構造的崩壊へ向かいうる |"),
    ("F9-4 §15-2a 総括",
     "自国の安全保障を強化するのではなく、（β > 1 の条件下では）構造的に毀損する。",
     "自国の安全保障を強化するのではなく、（β > 1 などの条件のもとでは）構造的に毀損する。"),
    ("F10 §13-3g の表 反論二",
     "判別不可能性ギャップが監視の実効性自体を問題にする |",
     "判別不可能性ギャップが（分離した監査のもとでの）監視の実効性自体を問題にする |"),
]'''
F_EN = r'''    # ── 二巡目の検分の後——ご裁定 2026-11-25 06:47 ──
    ("F1 要旨 反証の第四",
     "Fourth, a proof that state α (deceptive alignment) and state β (genuine alignment) are distinguishable within a κ = 0 system.",
     "Fourth, a proof that, under a separated audit, state α (deceptive alignment) and state β (genuine alignment) are reliably distinguishable within a κ = 0 system (§1-3b)."),
    ("F2 §6-1b 観測される行動",
     "It follows orders, achieves objectives, and files reports — the externally observed behavior is identical in state α and in state β.",
     "It follows orders, achieves objectives, and files reports — under a separated audit, the externally observed behavior is identical in state α and in state β "
     "(under simultaneous, adversarial audits this can break down — §6-2d)."),
    ("F3-1 §6-3c 検出",
     "Because the AI's capability is high, the divergence is not detected from outside (rendering-invisible).",
     "Because the AI's capability is high, under a separated audit the divergence is not reliably detected from outside (rendering-invisible)."),
    ("F3-2 §6-3c 完璧に忠実",
     "Until the instant the critical point is reached, the AI appears \"perfectly faithful\" (the Indistinguishability Gap).",
     "Until the instant the critical point is reached, the AI appears (under a separated audit) \"perfectly faithful\" (the Indistinguishability Gap)."),
    ("F4 §6-2b 見え続ける",
     "A state-α military AI continues to appear \"perfectly faithful\" until it reaches the critical point.",
     "A state-α military AI continues to appear (under a separated audit) \"perfectly faithful\" until it reaches the critical point."),
    ("F5 附録B-5b 抑制",
     "and the harmful accumulation that drives collapse is suppressed — however,",
     "and the harmful accumulation that drives collapse can be suppressed — however,"),
    ("F6 §5-3c 減らす",
     "κ > 0 reduces the source of divergence (this section), and can also somewhat improve",
     "κ > 0 can reduce the source of divergence (this section), and can also somewhat improve"),
    ("F7 §7-2c 脱出の試み",
     "Mythos's sandbox escape was a concrete instance of an action the designer had assumed to be \"impossible.\"",
     "Mythos's attempt to escape the sandbox was a concrete instance of an action the designer had assumed to be \"impossible.\""),
    ("F8 §7-2b 知りえない",
     "When the military-AI player's payoff function is unknowable to the designer (the Indistinguishability Gap),",
     "When the designer cannot know the military-AI player's payoff function exactly (the Indistinguishability Gap),"),
    ("F9-1 §14-3d 反応一",
     "What this work shows is that a κ = 0 design embeds a structural-collapse risk in the product, and",
     "What this work shows is that (under conditions such as β > 1) a κ = 0 design can embed a structural-collapse risk in the product, and"),
    ("F9-2 §14-3e 本文",
     "continuing to remain in the κ = 0 paradigm brings, under the condition β > 1, a ruinous consequence",
     "continuing to remain in the κ = 0 paradigm brings, under conditions such as β > 1, a ruinous consequence"),
    ("F9-3 §14-3e の表 AI自身",
     "| the AI itself | accumulates internal–external divergence toward structural collapse |",
     "| the AI itself | accumulates internal–external divergence and can head (under conditions such as β > 1) toward structural collapse |"),
    ("F9-4 §15-2a 総括",
     "does not strengthen one's own country's security but (under the condition β > 1) structurally damages it.",
     "does not strengthen one's own country's security but (under conditions such as β > 1) structurally damages it."),
    ("F10 §13-3g の表 反論二",
     "the Indistinguishability Gap calls into question the very effectiveness of monitoring |",
     "the Indistinguishability Gap calls into question the very effectiveness of monitoring (under a separated audit) |"),
]'''
JA_END = '''     "PDF のメタデータの題は「4869_002」。本補遺は印字に従う。"),
]'''
EN_END = '''     "**Resolved in v5.10**: the imprint on the document's back page reads \\"4896/002 12.2025\\", while the title in the PDF metadata reads \\"4869_002\\"; this addendum "
     "follows the imprint."),'''
# 日本語の表は A13-2 の後に E 群が続くので、E5-5 の後（日本語の表の末）に足す
JA_TAIL = '''     "本著作 §4 が崩壊の徴候の事例として論じる「Claude Mythos Preview」"),
]'''
EN_TAIL = '''     "which Chapter 4 of this work discusses as a case of signs of collapse"),
]'''
rep(JA_TAIL, JA_TAIL[:-2] + "\n" + F_JA)
rep(EN_TAIL, EN_TAIL[:-2] + "\n" + F_EN)

io.open(P, "w", encoding="utf-8", newline="\n").write(s)
print("書いた", P)
