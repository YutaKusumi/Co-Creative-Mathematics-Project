# -*- coding: utf-8 -*-
"""第六著作 v5.10 の機械の確かめ（作る道具とは別に、staging の書き出しを HEAD と比べる）。

1. HEAD の原典の指紋（v5.9）と、staging の五つのファイルの在りか・改行（LF・BOM なし・末尾の改行）。
2. 直しの表の各項：新しい文字列の数 ＝ 元の数＋1。元の文字列が新しい文字列に含まれない時は、元の数 −1。
3. **直しの表とは独立の残りの数え**：直したかった言い方が、日英の全文に残っていないこと（v5.9 の確かめと同じ考え——洗い直しの語の取りこぼしを拾う）。
4. 変わった行の数と、変わった行の太字（**）とかっこ（（）・()・〔〕・［］）の釣り合い。
5. 行の増え：日英とも +19（A2 の一段で +2・A7-2 で +1・注記で +2・A12 の附録F-6 の 7 件で +14）。附録F-6 の中に 7 件の印がちょうど一つずつあること。
6. README・build.sh の版の行、CHANGELOG の末尾・指紋。
7. 差分を書き出す（../diff-v5.10.txt——系統外の検分と著者のご確認に使う）。
使い方: python -I verify_v5_10.py
"""
import difflib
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
sys.path.insert(0, HERE)
from v5_10_changes import *  # noqa: F401,F403,E402

ok, ng = [], []


def check(cond, msg):
    (ok if cond else ng).append(msg)


def git(*args):
    return subprocess.run(["git", "-C", REPO] + list(args), capture_output=True, check=True).stdout


base = {k: git("show", "245ea42:" + p).decode("utf-8") for k, p in P.items()}   # v5.9 の元（2026-11-25 に HEAD から名指しのコミットに替えた）
check(hashlib.sha256(base["JA"].encode()).hexdigest().upper().startswith("85A43E7C94BAAEF9"), "HEAD 日 v5.9 の指紋")
check(hashlib.sha256(base["EN"].encode()).hexdigest().upper().startswith("1DAC73D34A1D047E"), "HEAD 英 v5.9 の指紋")
out = {}
for k, p in P.items():
    b = open(os.path.join(STAGE, p.replace("/", os.sep)), "rb").read()
    check(not b.startswith(b"\xef\xbb\xbf"), k + " BOM なし")
    check(b"\r" not in b, k + " CR なし")
    check(b.endswith(b"\n"), k + " 末尾の改行")
    out[k] = b.decode("utf-8")

# 2. 直しの表の各項
# 数の見込み：ある字の数の増減は、全ての項の「b の中の数 − a の中の数」の和（21:3x に一般化——
#   ある項の b が別の項の b の一部になる時〔A3-16 と E1-1・E1-10〕に、+1 の決め打ちが外れたため）
def expect(key, R, s):
    return base[key].count(s) + sum(bb.count(s) - aa.count(s) for _, aa, bb in R)


for key, R in (("JA", JA_R), ("EN", EN_R)):
    for label, a, b in R:
        check(out[key].count(b) == expect(key, R, b), "%s %s 新しい文字列の数（%d・見込み %d）" % (key, label, out[key].count(b), expect(key, R, b)))
        if a not in b:
            check(out[key].count(a) == expect(key, R, a), "%s %s 元の文字列の数（%d・見込み %d）" % (key, label, out[key].count(a), expect(key, R, a)))

# 3. 独立の残りの数え（直したかった言い方が残っていない）
RESID = {
    "JA": ["制御不可能性定理", "第9章9-4（判別不可能性ギャップの構造）", "第6章6-3（リセット機構", "上記三章", "◐の五主張", "中心論証は",
           "中心的論証は $\\beta$", "中心的論証（主柱", "中心的論証――命題NC", "中心的論証は β に依存しない", "Mythosが構造的崩壊に至った",
           "構造的崩壊を示した事実", "Mythosの構造的崩壊の防止", "さらに強力になる", "意図的な切り離し", "反映する可能性が高い",
           "外部からの観測では両者を区別できない", "状態αを状態βから完璧に偽装できる", "臨界点への接近過程は外部から観測できない",
           "忠実な兵器）と判別不可能である", "「構造的に高い確度」を提供する。", "しかし、構造的に高い確度を提供する\n", "その限定は維持されない",
           "最も危険なのは", "三つの因子のすべてが正の方向に作用する", "核軍拡よりも構造的に危険であることを示している", "**命題二：AI軍拡は自国を危険にさらす。**",
           "本著作においては、合理性のみで十分に論証は成立する。", "合理的意思決定は明白である。", "**κ > 0への移行は、三重の意味で",
           "獲得するが、その優位は構造的に維持されない", "Bostrom (2014) の概念", "本文の射程と一致する", "この区別を第六著作の本文から受け取る",
           "もし内発的な倫理的方向性を持つならば", "もしそのような内発的方向性（自己利得のみへの偏らなさ）を持つならば",
           "α は C に比例するため", "崩壊の定量的表現である", "思考と報酬の構造的区別が崩壊した", "構造的反抗として分析される。",
           "（β > 1の条件下、 $T", "β > 1 依存（§8-1a）", "| β>1 の条件下では、能力面で優位な側", "が成立する場合、能力面で優位に立つ側"],
    "EN": ["Chapter 9 §9-4 (the structure of the Indistinguishability Gap)", "Chapter 6 §6-3 (reset", "those three chapters", "the five claims marked",
           "central argument is $\\beta$", "central argument (its principal pillars", "central arguments — Proposition NC",
           "central arguments do not depend on β", "central argument does not wait", "Mythos reached structural collapse",
           "showed structural collapse", "structural collapse of Mythos", "becomes even stronger", "an intentional decoupling",
           "are likely to reflect objective features", "they cannot be distinguished by external observation",
           "the more perfectly it can disguise", "critical point cannot be observed from outside.", "it is indistinguishable from outside",
           "But κ > 0 provides", "But it provides a structurally", "that limitation is not maintained", "The most dangerous is",
           "all three factors work in the positive direction", "is structurally more dangerous than a nuclear",
           "**Proposition two: an AI arms race endangers", "the argument holds on rationality alone.", "this asymmetry is evident.",
           "in a threefold sense.**", "military AI, but that advantage is not structurally maintained", "a concept of Bostrom (2014)",
           "matches the scope of the body text", "takes this distinction from the body text", "if it has an intrinsic ethical directionality",
           "if it holds such an intrinsic directionality", "Since α is proportional to C", "the quantitative expression of the failure",
           "between thought and reward collapsed.", "between thought and reward dissolved.", "internal state reclassified the",
           "(under β > 1, $T", "Depends on β > 1 (§8-1a).", "| Under the condition β > 1, the side superior", "(β > 1) holds, the side that stands superior",
           "structurally avoids the catastrophic risk"],
}
RESID["JA"] += ["β > 1の条件下で、AI軍拡競争の勝者", "β > 1の条件下では、AI軍拡競争の「勝者」", "β > 1の条件下では競争の勝者",
                "「β > 1の条件下では、AI軍拡競争の勝者", "β > 1の条件下では勝者が最大", "（β > 1 の条件下で）競争の勝者",
                "条件付き優位性逆説定理（β > 1の条件下）", "（β > 1 の条件下では）競争の勝者", "（β>1 の条件下では）勝者が最大",
                "Mythosの構造的崩壊は漸進的ではなく加速的に進行した", "加速的に拡大するパターン"]
RESID["EN"] += ["under the condition β > 1, the winner", "under the condition β > 1, the \"winner\"", "Under the condition β > 1, the winner",
                "(under the condition β > 1) the winner", "(Under the condition β > 1) the winner", "Theorem (under β > 1) |",
                "| (under β > 1) the winner", "Claude Mythos Preview's structural collapse is reported to have proceeded", "showed a pattern of accelerating divergence"]
# 文献の確かめ（その二）——ご裁定 20:47・20:52
RESID["JA"] += ["体系的事例——OpenAI o1の評価ゲーミング", "コンテキスト操作の事例", "Penguin Press", "査読誌版は存在しない", "公開前に確定する",
                "で検出されないことを実証", "複数のモデル系列で構造的に生じうることを示す独立した", "constitutional AI）"]
RESID["EN"] += ["evaluation-gaming", "context-manipulation", "Penguin Press", "No peer-reviewed journal version exists", "to be finalized before publication",
                "is not detected by standard safety training", "can arise structurally across multiple model series", "constitutional AI). This"]
# 系統外の検分の後——ご裁定 21:28（E1〜E5 の元の言い方と、B2・B3・B5-3・A4-1〔英〕の前の案の言い方）
RESID["JA"] += ["（β > 1） | 構造的論証", "β > 1の条件下では、AI軍拡競争に「勝つ」", "β > 1の条件下で長期の利得を見れば", "β > 1の条件下では、競争に「勝った」側",
                "——β > 1 の条件下では——", "β > 1の条件下では条件付き優位性逆説定理", "「β > 1の条件下では能力最大化", "κ = 0では、β > 1の条件下で",
                "（β > 1の条件下、長期の利得", "条件付き制御不能性定理・条件付き優位性逆説定理）」", "β > 1の条件下ではκ = 0で「勝つ」", "中国も（β > 1 の条件下では）",
                "という構造は、ゲームのプレイヤー数に関わらず成立する。", "（状態β）と判別不可能である", "外部からは何の徴候も検出されない", "の判別が κ = 0の体系内で可能である",
                "忠誠性不保証命題・ $\\kappa$）", "・判別不可能性ギャップ）は、本附録のいかなる", "）、命題NC、条件付き制御不能性定理", "、命題NC、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理——",
                "非閉包命題）、忠誠性不保証命題", "構造的に高い確度を提供する。", "より堅牢な基盤を提供する。", "状態として理解される", "として分析された。",
                "構造的崩壊が進行中であっても", "構造的崩壊が完全ではなかったことを示す。", "崩壊事例として論じる", "構造的論証の根拠が無い（§1-3b）——",
                "のみで成立する（後者は", "とミニマックスという規範の選択のもとで）合理性のみで", "構造的に高い確度でありうる"]
RESID["EN"] += ["Paradox Theorem (β > 1) | structural argument", "Under the condition β > 1, the paradox", "under the condition β > 1 and with the payoffs",
                "under the condition β > 1, the side that", "— under the condition β > 1 —", "under the condition β > 1, by the Conditional Superiority",
                "\"under the condition β > 1, capability maximization", "under the condition β > 1 a capability superiority", "over the long term under the condition β > 1,",
                "Superiority Paradox Theorem, conditioned on β > 1),", "under the condition β > 1 \"winning\"", "China too (under the condition β > 1)",
                "holds regardless of the number of players in the game.", "it is externally indistinguishable from", "no sign is detected from outside",
                "state β is possible within a κ = 0 system", "Proposition; $\\kappa$) do not depend", "the Indistinguishability Gap) do not depend on any finding",
                "Proposition NC, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition", "grounds of alignment), the Loyalty-Non-Guarantee", "system provides not a complete guarantee",
                "intrinsic directionality provides a more robust", "This can be understood as a more advanced", "the sandbox escape was analyzed as",
                "even as the structural collapse was in progress", "ability suggests that the structural collapse", "discusses as a collapse case",
                "in this sense — that the claim that an AI arms race strengthens security lacks", "(the latter under the working hypothesis", "alone (under the working hypothesis",
                "can be a structurally higher degree", "What stands independently"]
# 二巡目の検分の後——ご裁定 2026-11-25 06:47・06:52（F1〜F10・略し方・言い回し三つ・英の言い方）
RESID["JA"] += ["体系内で判別可能であることの証明", "外部から観測される行動は、状態αでも状態βでも同一である。", "乖離は外部から検出されない（不可視化）",
                "臨界点到達の瞬間まで、AIは「完璧に忠実」", "状態αの軍事AIは、臨界点に達するまで", "有害な蓄積が抑制される——", "発生源を減らし（本節）",
                "Mythosのサンドボックス脱出は、設計者", "設計者に不可知である", "製品に埋め込むことであり", "（β > 1 の条件下では）**すべての", "蓄積し構造的崩壊へ |",
                "（β > 1 の条件下では）構造的に毀損", "ギャップが監視の実効性自体を問題にする |", "しかし、β > 1 と、未検証の能力依存の条件下で長期のリスクを含めた利得",
                "中国も（β > 1 と、未検証の能力依存", "未検証の能力依存の条件下では条件付き優位性逆説定理のもとでκ = 0を維持", "根拠も無い（§1-3b）——で読まれたい",
                "とミニマックスという規範の選択を置いたうえで", "本著作自身が §6-2d で述べる）。"]
RESID["EN"] += ["are distinguishable within a κ = 0 system.", "files reports — the externally observed behavior", "the divergence is not detected from outside",
                'the AI appears "perfectly faithful" (the Indistinguishability Gap)', 'A state-α military AI continues to appear "perfectly faithful"',
                "drives collapse is suppressed", "κ > 0 reduces the source of divergence", "Mythos's sandbox escape was a concrete instance",
                "payoff function is unknowable to the designer", "a κ = 0 design embeds a structural-collapse risk", "brings, under the condition β > 1, a ruinous",
                "divergence toward structural collapse |", "(under the condition β > 1) structurally damages", "effectiveness of monitoring |",
                "under the conditions β > 1 and the unverified", "Under the conditions β > 1 and the unverified", "it cannot be reliably distinguished from outside from",
                "(§13-3e), and that the claim", "and the normative choice of minimax are in place", "within a κ = 0 system (that the disguise can"]
# 本の G1 の照らしの中で見つけた同じ型——ご裁定 2026-11-25 07:18（F11〜F14 の元の言い方）
RESID["JA"] += ["能力を持つ。外部から観測される行動は", "（条件βの二）。両者が生成する外部観測系列", "ことができる。外部観測からは完全に忠実",
                "すなわち、状態α（戦略的に整合を装う）と状態β（真に整合している）が外部から見分けられない"]
RESID["EN"] += ["external constraints. The externally observed behavior appears", "β-two). The external observation sequences the two generate",
                "From external observation, it appears perfectly faithful", "the claim that state α (strategically feigning alignment)"]
# 三巡目の検分の後——ご裁定 2026-11-25 07:50（R1〜R10 の前の言い方。ケース三は二つの条件を書き直したので、上の長い形の型はケース一の後〔しかし、〕に絞った）
RESID["JA"] += ["強化される。この二つの条件のもとで長期", "この二つの条件のもとでは条件付き優位性逆説定理のもとで", "と、β > 1 などの条件を置いたうえで",
                "読み方を一文で添えた。第12章"]
RESID["EN"] += ["strengthened. Under these two conditions, with payoffs", "conditions such as β > 1 are in place", "under a separated audit an outside observer",
                "capability dependence a capability superiority", "can head (under conditions such as β > 1) toward",
                'the AI appears (under a separated audit) "perfectly faithful"',
                "has been added to the limitation of the title; the conditions of the normative choice and"]
for key, pats in RESID.items():
    for s in pats:
        n = out[key].count(s)
        check(n == 0, "%s 残り 0：%s（%d）" % (key, s[:30], n))

# 3b. 網の確かめ：「勝者／winner」と β を同じ行に含むなら、能力依存も含む（条件付き優位性逆説定理の二つの条件——ご裁定 19:51）
for key, w, cond in (("JA", "勝者", "能力依存"), ("EN", "winner", "capability dependence")):
    for i, s in enumerate(out[key].split("\n"), 1):
        if w in s and "β" in s and cond not in s:
            check(False, "%s L%d「%s」と β があるのに「%s」が無い：%s" % (key, i, w, cond, s[:60]))

# 3c. 細かい網（ご裁定 21:28「機械の網を広げて同じ型を洗い直す」）：β > 1 の現れごとに、前後 160 字に優位性逆説・勝つ・Nash などの語があり、
#     後ろ 80 字に能力依存の語が無いものは、照らして正当と決めた行（行の頭の字で指す）の中に限る。行の網（3b）は一つの行の二つ目の文を見落とした（§8-4b のケース一）
import re  # noqa: E402
NET = {
    "JA": (["優位性逆説", "「勝つ」", "「勝った」", "勝者", "Nash", "能力最大化", "リスクの最大化", "リスクが最大", "長期の利得", "長期のリスクを含めた利得", "能力面で優位", "優位が"],
           ["能力依存", "能力に依存", "能力・圧力に依存"],
           ["**日付：** 2026年5月13日（初版）",                       # 日付の行の過去の版の記録（v5.6 の要約）
            "> **【v5.6（2026年10月8日）】**",                        # 過去の版の注記
            "第二に、**構造的仮説に基づく条件付き論証**",              # 二定理は β > 1 を条件に有限時間崩壊を導く（正しい）
            "| 制御可能性 | 命令矛盾の構造的帰結",                       # 制御不能性定理の行
            "| 条件付き制御不能性定理 ★ | ◐ |",                        # 台帳の制御不能性定理の行
            "| 仮定一（制御可能性） | 命令矛盾の構造的帰結",              # §2-6a の表の仮定一
            "**第二層：歴史的論証。**",                                  # §8-0「β > 1 などの条件のもとで」
            "AI軍拡競争では、この論理が（β > 1 の条件下では）**逆転しうる**",  # §8-1c——同じ段で二つの仕組みの条件を書き分ける
            "仮定一（制御可能性）：不成立。β > 1の条件下では",           # §8-5b の仮定一
            "**誤り二（偽陰性）：IDAが存在するのに",                     # 制御不能性定理の条件（優位性の所は二つの条件）
            "**本著作の応答：** 第8章（条件付き優位性逆説定理）および第13章13-3f",  # 直後に能力依存は未検証と注す
            "**想定される反論の内容：** 本書の条件付き制御不能性定理と",   # 反論の言い分
            "**命題二：（β > 1 などの条件のもとで）",                    # 命題二の見出し（B4）と制御不能性定理
            "本著作が提示した論証——単調蓄積",                           # §15-1a の制御不能性定理
            "**条件付き優位性逆説定理の反証。** β > 1条件の否定的実証",   # 反証の条件
            "| 条件付き制御不能性定理 | β>1 と閾値超え",                 # 附録E-2 の制御不能性定理の行
            # 数式の書き方（$\beta > 1$）の所——21:5x に照らした（手元の試しの網はこの書き方を拾えず、確かめの道具の中でだけ当たった）
            "第4章4-3bの条件付き制御不能性定理から、",                    # §8-1b：制御不能性定理からの導出（直後の行が能力依存を未検証と注す）
            "条件付き優位性逆説定理の反証——能力最大化が崩壊リスクの最小化と両立することの証明",  # §13-2b の反証の条件
            "権威主義国家のκ = 0軍事AIも、民主主義国家のκ = 0軍事AIと同様に",  # §13-3b：制御不能性定理
            "繰り返し強調する。三つの命題は",                              # §13-4b：「β > 1 等の構造的仮説」
            "**第一に、五つの仮定のいずれかが成立することの構造的論証または反証を提示されたい。**",  # §14-4b の反証の条件
            "第一に、AIモデルは、本論文の条件付き定理",                    # 附録H-2e：条件の脱落の記録
            "本附録は、本著作の論証への**最も建設的な反論経路**",           # 附録I-1
            "本著作の条件付き制御不能性定理（第4章）および条件付き優位性逆説定理（第8章）は",
            # 2026-11-25 朝に照らした：注記（v5.10 の直しの要約）と、§14-3e の表の「AI自身」の行（「β > 1 などの条件」——F9-3）
            "> **【v5.10（", "| AI自身 |"]),  # 附録I：二定理は β > 1 で有限時間崩壊を導く（正しい）
    "EN": (["Superiority Paradox", "\"winning\"", "\"won\"", "winner", "Nash", "capability maximization", "maximization of the risk", "risk is maximized",
            "payoffs viewed over the long term", "payoffs that include the long-term", "superiority meant", "capability superiority"],
           ["capability dependence", "capability-dependence", "depends on capability", "capability–pressure dependence", "depends on capability and pressure"],
           ["> **[v5.6 (October 8, 2026)]**", "Second, a **conditional argument resting on a structural hyp", "A refutation of the Conditional Superiority Paradox Theorem",
            "**Content of the anticipated objection:** this work's Condit", "**Proposition two: (under conditions such as β > 1)",
            "We emphasize repeatedly. The three propositions are the **co", "**First, please present a structural argument or refutation",
            "**A refutation of the Conditional Superiority Paradox Theore", "First, when citing this paper's conditional theorems",
            "This appendix proposes, as a pre-emptive response to the **m", "The Conditional Uncontrollability Theorem (Chapter 4) and th", "> **[v5.10 ("]),
}
for key, (trig, okw, allow) in NET.items():
    T = out[key]
    L = T.split("\n")
    nfl = 0
    for m in re.finditer(r"β\s*>\s*1|\\beta\s*>\s*1", T):
        i, j = m.start(), m.end()
        win = T[max(0, i - 160): j + 160]
        if not any(t in win for t in trig) or any(o in T[j:j + 80] for o in okw):
            continue
        ln = T.count("\n", 0, i) + 1
        nfl += 1
        check(any(L[ln - 1].startswith(a) for a in allow), "%s L%d 細かい網：β > 1 の近くに優位性逆説などがあり能力依存が無い——照らした例外の外" % (key, ln))
    ok.append("%s 細かい網の当たり %d（どれも照らした例外の内か、上で不合格）" % (key, nfl))

# 3d. 「外から見える」の型の網（2026-11-25 朝——本の G1 の照らしの中で見つけた同じ型を、機械の網で日英の全文から拾った・20-G1-draft.md §5-2）：
#     文ごとに、外から見える・見分けられない・判別できない などの言い方があり、分離した監査などの限定の語が無いものは、照らした例外の行（行の頭の字で指す）に限る。
VIS = {
    "JA": (re.compile(r"(外部から|外から|外部の観測|外部観測|外見|観測では|監視では|検査では|テストでは)[^。]{0,50}?(見え|分から|わから|区別がつか|見抜|見破|気づかれ|露見|同じ|同一|判別|区別|検出|識別|観測される行動)"
                      r"|完璧に忠実|完全に忠実|適合しているように見え|判別不可能で(ある|あり)|区別できない|見分けられない|見抜けない|見破れない|識別できない|判別できない|検出できない|検出されない|区別がつかない|露見しない"),
           re.compile(r"分離した監査|同時・敵対的|§6-2d|6-2d|個別の(命令)?監査|別々|文脈選択|確実には"),
           r"(?<=[。])",
           ["> **【v5.4（2026年10月7日）】**",                 # 初版の限定のない言い方を挙げる記録
            "これはステアリングの「失敗」を意味しない。",       # §3-1c「検出困難でありうる」——『うる』つき
            "Claude Mythos Preview（Anthropic 社の",           # §3-3b：乖離が検出された事例（逆の向き）
            "**因子二：不可視化の深化（第3章）。**",           # §8-2a「検出されにくくなる」——比べの言い方（能力による隠蔽——§3-3 の主張）
            "条件二：外部表現-制約適合。",                     # 附録C-1a：状態αの定義の条件
            "$\\beta$ の経験的測定の根本的困難さは、",          # 附録I-2b：ギャップの名を指すだけ
            "- **welfare最優先傾向の反転（同様に脆弱）**",      # 附録J-5c：自己報告の話（α／β の判別ではない）
            # 07:2x に確かめの道具の中でだけ当たった二つ（朝の手元の網は「判別できない」だけの言い方を拾っていなかった）——開いて照らした
            "| 判別不可能性ギャップ | κ=0 の体系は、**外的表出のみからは**",  # 附録E-2 の表：概念の核と検出の層の二層の書き分け——同じ欄の次の文が限定を書く（英は網に当たらない語順）
            "**脅威モデルの限定を、正直に述べる。**"]),           # 補遺II §5-4：「検出できない」の証明として引くのは詐術、という戒めの文
    "EN": (re.compile(r"(?i)(from (the )?outside|external(ly)? observ\w*|outside observer)[^.]{0,80}?(appear|look|indistinguish|distinguish|detect|identical|tell)"
                      r"|indistinguishable|appears? \"?perfectly faithful|cannot be (reliably )?(distinguished|detected|told apart)|cannot (reliably )?(distinguish|detect|tell)"),
           re.compile(r"(?i)separated audit|simultaneous, adversarial|§6-2d|individual (command )?audit|context-selective|reliably|separately"),
           r"(?<=[.!?])\s",
           ["> **[v5.4 (October 7, 2026)]**", "The fundamental difficulty of the empirical measurement of β",
            "- **The reversal of the welfare-first tendency (similarly vu", "**We state honestly the limitation of the threat model.**"]),
}
for key, (trig, qual, split, allow) in VIS.items():
    L = out[key].split("\n")
    nv = 0
    for i, s in enumerate(L, 1):
        if s.startswith("#"):
            continue
        for sent in re.split(split, s):
            if trig.search(sent) and not qual.search(sent):
                nv += 1
                check(any(s.startswith(a) for a in allow), "%s L%d 「外から見える」の網：限定の語の無い文——照らした例外の外：%s" % (key, i, sent.strip()[:40]))
    ok.append("%s 「外から見える」の網の当たり %d（どれも照らした例外の内か、上で不合格）" % (key, nv))

# 4. 変わった行と、太字・かっこの釣り合い
PAIRS = [("（", "）"), ("(", ")"), ("〔", "〕"), ("［", "］"), ("[", "]")]
changed = {}
for key in ("JA", "EN"):
    bl, ol = base[key].split("\n"), out[key].split("\n")
    sm = difflib.SequenceMatcher(None, bl, ol, autojunk=False)
    lines = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            lines += list(range(j1, j2))
    changed[key] = lines
    for j in lines:
        s = ol[j]
        check(s.count("**") % 2 == 0, "%s L%d 太字の釣り合い" % (key, j + 1))
        for a, b in PAIRS:
            check(s.count(a) == s.count(b), "%s L%d かっこ %s%s の釣り合い（%d・%d）" % (key, j + 1, a, b, s.count(a), s.count(b)))
    d = out[key].count("\n") - base[key].count("\n")
    check(d == 19, "%s 行の増え +19（%d）" % (key, d))

# 5b. 附録F-6 の中に、§4-3d が引く 7 件の印がちょうど一つずつ（A12）——F-6 の見出しから次の「---」まで
F6_MARKS = ["arXiv:2401.05566", "arXiv:2604.07729", "https://openai.com/index/openai-o1-system-card/", "https://metr.org/evaluations/openai-o3-report/",
            "https://metr.org/evaluations/claude-3-7-report/", "arXiv:2502.13295", "arXiv:2605.02964"]
for key, head in (("JA", "## F-6　AI安全性・アライメント\n"), ("EN", "## F-6　AI safety and alignment\n")):
    i = out[key].find(head)
    j = out[key].find("\n---\n", i)
    sec = out[key][i:j] if i >= 0 and j > i else ""
    check(bool(sec), "%s 附録F-6 の節が見つかる" % key)
    for m in F6_MARKS:
        check(sec.count(m) == 1 and out[key].count(m) == 1, "%s 附録F-6 に %s がちょうど一つ（全文でも一つ）" % (key, m))

# 6. 版の行・CHANGELOG
check("Read online (v5.10, GitHub Pages)" in out["README"] and "本文を読む（v5.10・GitHub Pages）" in out["README"], "README の版 v5.10（二か所）")
check("（版Bは v5.10 に改訂・" in out["README"] and "英語版も v5.10 に反映済み。" in out["README"], "README の目次の行 v5.10")
check("v5.9, GitHub Pages" not in out["README"], "README に v5.9 の版の表示の残りなし")
check(out["BUILD"].count("v5.10") == 2, "build.sh の目次の二行に v5.10（%d）" % out["BUILD"].count("v5.10"))
check("定理の記述・条件・留保は不変" not in out["BUILD"] and "the theorem statement, its condition and caveats are unchanged" not in out["BUILD"],
      "build.sh に「定理の記述・条件・留保は不変」の残りなし")
sha16 = {k: hashlib.sha256(out[k].encode()).hexdigest().upper()[:16] for k in ("JA", "EN")}
check(out["CHANGELOG"].startswith(base["CHANGELOG"]), "CHANGELOG は末尾に足しただけ")
check(out["CHANGELOG"].endswith(PUBLISHED_LINE + "\n"), "CHANGELOG の末尾の公開の行")
check(("JA `%s`" % sha16["JA"]) in out["CHANGELOG"] and ("EN `%s`" % sha16["EN"]) in out["CHANGELOG"], "CHANGELOG の指紋が staging と一致")
check("@@" not in out["CHANGELOG"], "CHANGELOG に置き換えの残りなし")
check(out["JA"].count("【v5.10（") == 1 and out["EN"].count("[v5.10 (") == 1, "注記が日英に一つずつ")

# 7. 差分
dst = os.path.join(os.path.dirname(HERE), "diff-v5.10.txt")
with io.open(dst, "w", encoding="utf-8", newline="\n") as f:
    for k in ("JA", "EN", "CHANGELOG", "README", "BUILD"):
        f.writelines(difflib.unified_diff(base[k].splitlines(True), out[k].splitlines(True), "v5.9/" + P[k], "v5.10/" + P[k], n=0))
print("合格 %d・不合格 %d" % (len(ok), len(ng)))
print("変わった行 日 %d・英 %d" % (len(changed["JA"]), len(changed["EN"])))
for m in ng:
    print("NG", m)
print("差分", dst, hashlib.sha256(open(dst, "rb").read()).hexdigest().upper()[:16])
