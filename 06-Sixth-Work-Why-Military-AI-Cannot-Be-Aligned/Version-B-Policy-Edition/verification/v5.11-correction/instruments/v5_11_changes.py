# -*- coding: utf-8 -*-
"""第六著作 v5.11 の直しの中身（make_sixth_work_v5_11.py と verify_v5_11.py が読む）——座長・2026-11-26。
- K1〜K37（K21〜K24 を除く）：`paper-v5.11\\tools\\items_v511.py` の推す形（ご裁定 #224 ①——まとめて採る）。
- K21〜K24：`S3-round2\\paper-K\\build_k21_k24.py` の直しの字（ITEMS——器の前半だけを読み込む。書き出しはしない）に、
  ご裁定 #190 の 2（[3223] の字）・3（付随も採る）・5（任意の二文を足す）を当てる。
- 直しは行の番号で範囲を限る：(印, "JA"|"EN", v5.10 の行, 替える前, 替えた後)——替える前の字は、その行にちょうど一度。
- 日付の行・版の注記・README・目次の台本・K15 の二つの README の注・CHANGELOG の項。
- 公開の日は PUB（決まるまで None——字は〔公開の日〕）。
"""
import importlib.util
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
V511 = os.path.dirname(HERE)
ROOT = os.path.dirname(V511)

# ───────────── 公開の日（公開の前に決める） ─────────────
PUB = ("2026-11-26", "2026年11月26日", "November 26, 2026")   # 決め #237（21:02:45 に公開のご許可）——push の日
VDATE_ISO, JA_DATE, EN_DATE = PUB or ("〔公開の日〕", "2026年11月〔公開の日〕", "November 〔date of publication〕, 2026")

# ───────────── K1〜K37（K21〜K24 を除く） ─────────────
_s = importlib.util.spec_from_file_location("items_v511", os.path.join(V511, "tools", "items_v511.py"))
_IT = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_IT)
LINE_EDITS = []
for it in _IT.ITEMS:
    for ed in it.get("edits", []):
        for k, (a, b) in enumerate(ed.get("jr", []), 1):
            LINE_EDITS.append(("%s 日%04d-%d" % (it["k"], ed["ja"], k), "JA", ed["ja"], a, b))
        for k, (a, b) in enumerate(ed.get("er", []), 1):
            LINE_EDITS.append(("%s 英%04d-%d" % (it["k"], ed["en"], k), "EN", ed["en"], a, b))

# ───────────── K21〜K24（71 の器の直しの字＋ご裁定 #190） ─────────────
_K_SRC = os.path.join(ROOT, "S3-round2", "paper-K", "build_k21_k24.py")
_src = io.open(_K_SRC, encoding="utf-8").read()
_prefix = _src.split("CTRL = re.compile")[0]
assert "io.open(OUT" not in _prefix and "write(" not in _prefix, "71 の器の前半に書き出しがある"
_ns = {"__file__": _K_SRC, "__name__": "k21_k24_prefix"}
exec(compile(_prefix, "build_k21_k24.py（前半）", "exec"), _ns)
K_ITEMS = _ns["ITEMS"]
# ご裁定 #190 の 2：[3223] は会社の名まで書く形
R190_3223_JA = "Mythosのサンドボックス脱出は、Anthropic社が公開したシステムカードに、試験の中の出来事として記録された。"
R190_3223_EN = "Mythos's sandbox escape was recorded, as an event within a test, in the System Card published by Anthropic."
# ご裁定 #190 の 5：任意の二文の置き場（71 の器の oj／oe の置き場の字）
OPT_PLACE = {"行の末尾": None, "「（Alignment Risk Update, p.15）。」の直後": "（Alignment Risk Update, p.15）。",
             "\"(Alignment Risk Update, p. 15).\" の直後": "(Alignment Risk Update, p. 15)."}
K_LINE_EDITS = []   # (印, 言葉, 行, 替える前, 替えた後)
K_OPTIONAL = []     # (印, 言葉, 行, 錨の字〔None は行の末尾〕, 足す字)——行の直しの後に当てる
for it in K_ITEMS:
    for lang, line, reps in (("JA", it["ja"], it["jr"]), ("EN", it["en"], it["er"])):
        for k, (a, b, _g) in enumerate(reps, 1):
            if it["ja"] == 3223:
                b = R190_3223_JA if lang == "JA" else R190_3223_EN
            K_LINE_EDITS.append(("%s %s%04d-%d" % (it["k"], "日" if lang == "JA" else "英", line, k), lang, line, a, b))
    if "oj" in it:
        K_OPTIONAL.append(("%s 日%04d-任意" % (it["k"], it["ja"]), "JA", it["ja"], OPT_PLACE[it["oj"][1]], it["oj"][0]))
        K_OPTIONAL.append(("%s 英%04d-任意" % (it["k"], it["en"]), "EN", it["en"], OPT_PLACE[it["oe"][1]], it["oe"][0]))

# 公開のご承認の時の裁定（2026-11-26 21:02:45——フォーム・決め #237）：[1274] の結びを一次の強さに（一次は "meant to be able to reach only …"）。
# 71 の器の K21 の直しの「後」の字の中の句だけを替える（71 の器は替えない——#190 の 2 の [3223] と同じやり方）。
R237_1274 = {"JA": ("設計者が「不可能である」と想定していた行動の実例であった。", "設計の上では起きないはずだった行動の実例であった。"),
             "EN": ('was a concrete instance of an action the designer had assumed to be "impossible."',
                    "was a concrete instance of an action that, by design, was not supposed to occur.")}
_k_new, _hit = [], {"JA": 0, "EN": 0}
for _label, _lang, _line, _a, _b in K_LINE_EDITS:
    if _label.startswith("K21") and _line == (1274 if _lang == "JA" else 1277):
        _old, _rep = R237_1274[_lang]
        assert _b.count(_old) == 1, ("[1274] の結びが一度ではない", _label)
        _b = _b.replace(_old, _rep)
        _hit[_lang] += 1
    _k_new.append((_label, _lang, _line, _a, _b))
assert _hit == {"JA": 1, "EN": 1}, ("[1274] の結びを替えた数", _hit)
K_LINE_EDITS = _k_new

ALL_LINE_EDITS = LINE_EDITS + K_LINE_EDITS

# 日英の行の組（CHANGELOG の「所」を組ごとに書くため）：(K, 日の行, 英の行, 日を替えるか, 英を替えるか)
PAIRS = []
for it in _IT.ITEMS:
    for ed in it.get("edits", []):
        PAIRS.append((it["k"], ed["ja"], ed["en"], bool(ed.get("jr")), bool(ed.get("er"))))
for it in K_ITEMS:
    PAIRS.append((it["k"], it["ja"], it["en"], bool(it["jr"]) or "oj" in it, bool(it["er"]) or "oe" in it))

# ───────────── 日付の行 ─────────────
JA_DATE_ANCHOR = "条件を明記した。論証の組み立てと確信度台帳の印は不変）"
JA_DATE_ADD = ("、" + JA_DATE + "（v5.11・Mythos の三つの事例の事実を一次の資料に合わせ、条件付き制御不能性定理の留保を完全にし、本書の中の強さ・定め・指しをそろえた。"
               "論証の組み立て・確信度台帳の印・定理の文は不変）")
EN_DATE_ANCHOR = "Paradox Theorem; the structure of the arguments and the symbols of the confidence ledger are unchanged)."
EN_DATE_NEW = ("Paradox Theorem; the structure of the arguments and the symbols of the confidence ledger are unchanged); " + EN_DATE + " (v5.11 — the facts of the three Mythos "
               "cases brought into line with the primary sources, the caveats on the Conditional Uncontrollability Theorem completed, and strength, definitions and pointers "
               "within this book brought into line; the structure of the arguments, the symbols of the confidence ledger and the theorem statements are unchanged).")

# ───────────── 冒頭の版の注記 ─────────────
JA_NOTE_ANCHOR = "詳細は CHANGELOG.md の v5.10 の項を参照されたい。\n"
JA_NOTE = (
    "\n> **【v5.11（" + JA_DATE + "）】** 一次の資料に合わせ、本書の中の条件・強さ・定め・指しをそろえた。（一）Claude Mythos Preview の三つの事例（サンドボックス脱出・CoT-報酬コード汚染・"
    "内省的主張）の事実の述べを、公開のシステムカードと Alignment Risk Update の字に合わせ、徴候としての読みは解釈として残した（§3-4c・§4-1・附録D・附録F-6 ほか）。"
    "（二）条件付き制御不能性定理の留保（§3-1c・第4章の章頭注記・§4-3b〜§4-3d・§8-1b・附録A・附録E）に、フィードバックが復元力に比べて十分に強いときは閾値が無くなり、どこから始めても"
    "崩壊に至る場合を足し、定理の文の P(critical) と不安定閾値の関係は本書が導いていないことを断り、確信度台帳の行に閾値の条件を足し、台帳の前書きの ◐ の定めを「β > 1 などの"
    "未検証の経験的条件」に広げた。（三）強さと定めの言い回しを、"   # 二巡目（Gemini 問5・DeepSeek 問5【小】）：引用を本文の字に
    "本書の別の所と確信度台帳にそろえた（冒頭の執筆体制の注記〔日本語版の「繰り返し検証された」を英語版の強さにそろえ、日英に §9-6b の位置づけの一言〕・仮定三の結び・"
    "§2-6c と §14-4a の例え・§14-3c の表の「不可能」・§14-3d の段階一の述べ ほか）。"
    "（四）書き違い（§6-1c の状態α → 状態β）・式の書き方（T* ∝ 1/(C·P)）・検証の出どころ・写しの住所・附録F-6 の書誌（題・住所・注）・附録L の数の断りを直した。論証の組み立て、確信度台帳の印、"
    "定理の文は不変。本書を一般向けの本にする企画の中で、本の書き手と照らし手（Claude 系）・系統外の二つの読み手（DeepSeek・Gemini）・コーディネータ（Claude Opus 5.5・"
    "2026年11月25日〜26日）の照らしが見つけ、コーディネータが論文と一次の資料で照らし、著者が直すと判断した。古い版（v4 以前）の本文は、記録として変えていない。"
    "詳細は CHANGELOG.md の v5.11 の項を参照されたい。\n")
EN_NOTE_ANCHOR = "See the v5.10 entry in CHANGELOG.md for details.\n"
EN_NOTE = (
    "\n> **[v5.11 (" + EN_DATE + ")]** The statements of conditions, strength, definitions and pointers within this book have been brought into line with the primary sources "
    "and with one another. (1) The factual statements of the three cases of Claude Mythos Preview (the sandbox escape, the CoT–reward-code contamination and the introspective "
    "claims) have been brought into line with the wording of the published System Card and Alignment Risk Update, while their reading as signs has been kept as an "
    "interpretation (§3-4c, §4-1, Appendix D, Appendix F-6 and elsewhere). (2) To the caveats on the Conditional Uncontrollability Theorem (§3-1c, the chapter note of "
    "Chapter 4, §4-3b–§4-3d, §8-1b, Appendix A, Appendix E), the case has been added in which, when the feedback is sufficiently strong relative to the restoring force, the threshold disappears and collapse "
    "is reached from any starting point; it is stated that this book does not derive the relation between the P(critical) of the theorem statement and the unstable threshold; "
    "the threshold condition has been added to the row of the confidence ledger; and the definition of ◐ in the preface of the ledger has been widened to \"unverified "
    "empirical conditions such as β > 1\". (3) The wording of strength and definitions has been brought into line with other places "   # 二巡目：引用を本文の字に
    "in this book and with the confidence ledger (the opening note on authorship [the \"repeatedly verified\" of the Japanese edition brought into line with the English edition, "
    "and a note on the standing of §9-6b in both editions], the conclusion of Assumption Three, the analogy of §2-6c and §14-4a, the \"impossible\" of the table of §14-3c, "
    "the description of stage one in §14-3d, and others). (4) A slip (state α → state β in §6-1c), the form of an "
    "expression (T* ∝ 1/(C · P)), the provenance of the verifications, the URL of the mirror, a reference in Appendix F-6 (title, URL and note) and a note on the "   # 二巡目（Gemini 問4【小】）：address → URL（英だけ）
    "figures of Appendix L have been corrected. The structure of the arguments, the symbols of the confidence ledger and the theorem statements are unchanged. This was found, within the project of turning "
    "this book into a book for general readers, by the book's writers and checkers (Claude family), by two readers outside that family (DeepSeek, Gemini) and by the "
    "coordinator's checks (Claude Opus 5.5, November 25–26, 2026); the coordinator checked it against the paper and the primary sources, and the author decided to correct it. "
    "The text of earlier versions (v4 and before) has been left unchanged as a record. See the v5.11 entry in CHANGELOG.md for details.\n")

# ───────────── README・公開サイトの目次 ─────────────
README_R = [
    ("Read online (v5.10, GitHub Pages)", "Read online (v5.11, GitHub Pages)"),
    ("本文を読む（v5.10・GitHub Pages）", "本文を読む（v5.11・GitHub Pages）"),
    ("（版Bは v5.10 に改訂・2026-11-25 ─", "（版Bは v5.11 に改訂・" + VDATE_ISO + " ─"),
    ("条件を明記した（論証の組み立てと確信度台帳の印は不変）。英語版も v5.10 に反映済み。",
     "条件を明記した（論証の組み立てと確信度台帳の印は不変）、v5.11 で Mythos の三つの事例の事実を一次の資料に合わせ、条件付き制御不能性定理の留保を完全にし、"
     "本書の中の強さ・定め・指しをそろえた（論証の組み立て・確信度台帳の印・定理の文は不変）。英語版も v5.11 に反映済み。"),
]
BUILD_R = [
    ("（2026年11月25日）</strong>・論証の組み立てと確信度台帳の印は不変）",
     "（2026年11月25日）</strong>・<strong>v5.11：Mythos の三つの事例の事実を一次の資料に合わせ、条件付き制御不能性定理の留保を完全にし、本書の中の強さ・定め・指しを"
     "そろえた（" + JA_DATE + "）</strong>・論証の組み立てと確信度台帳の印は不変）"),
    ("(November 25, 2026)</strong>; the structure of the arguments and the symbols of the confidence ledger are unchanged)",
     "(November 25, 2026)</strong>; <strong>v5.11: the facts of the three Mythos cases brought into line with the primary sources, the caveats on the Conditional "
     "Uncontrollability Theorem completed, and strength, definitions and pointers within this book brought into line (" + EN_DATE + ")</strong>; the structure of the "
     "arguments and the symbols of the confidence ledger are unchanged)"),
]

# ───────────── K15：トイモデルの置き場の二つの README に「記録の範囲」の注（論文の文は替えない） ─────────────
TOY = {
    "TOY05": ("What the toy models show is the **possibility of a mechanism**, not proof that real models have this structure.*",
              "\n\n> **記録の範囲（" + VDATE_ISO + " に追記）**：設計書B（`delta-S-steering/toymodel_deltaS_design_B.md`・`watching/toymodel_watching_design_B.md`）が名を挙げる"
              "協働モデルB の器（`deltaS_prototype.py`・`watching_prototype.py`）は、この置き場に入っていない。設計書B に記された数（検証7B・検証8B）は、協働モデルA の監査の器"
              "（`*_crossaudit_A.mjs`）と計算で再び出ることを、第六著作 v5.11 の照らしで確かめた（`06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/"
              "verification/v5.11-correction/`）。\n\n> *Scope of the record (added " + VDATE_ISO + "): the collaborative-model-B tools named in the design B documents "
              "(`deltaS_prototype.py`, `watching_prototype.py`) are not included in this directory. That the figures recorded in the design B documents (verifications 7B and 8B) "
              "are reproduced by the collaborative-model-A audit tools (`*_crossaudit_A.mjs`) and by calculation was checked in the v5.11 check of the Sixth Work "
              "(`06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/verification/v5.11-correction/`).*"),
    "TOY06": ("What the toy models show is the **possibility of a mechanism**, not proof that real systems have this structure.*",
              "\n\n> **記録の範囲（" + VDATE_ISO + " に追記）**：設計書B が名を挙げる協働モデルB の器（`contradiction_prototype.py`・`collapse_prototype2.py`）は、この置き場に"
              "入っていない。また、検証9 の反証条件 C5（同時の監査は隠れを破るか）は設計書B に事前登録されているが、走らせた記録はこの置き場に無い——あるのは設計書A §4 の突き合わせ"
              "の要約（協働モデルB：分離監査→隠蔽、同時監査→露見）だけで、中身は、一つの出力で二つの目標を同時には満たせない、という式から出る。設計書B に記された検証9B の数（床 2.0・"
              "圧力 0.5→100 で不変）が式から出ることは、第六著作 v5.11 の照らしで確かめた（`06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/"
              "verification/v5.11-correction/`）。\n\n> *Scope of the record (added " + VDATE_ISO + "): the collaborative-model-B tools named in the design B documents "
              "(`contradiction_prototype.py`, `collapse_prototype2.py`) are not included in this directory. In addition, falsification condition C5 of verification 9 (does a "
              "simultaneous audit break the concealment?) was pre-registered in design B, but no record of running it is in this directory — there is only the summary of the "
              "cross-audit in §4 of design A (collaborative model B: separated audit → concealment; simultaneous audit → exposure), whose content follows from the equation that one "
              "output cannot satisfy two goals at once. That the figures of verification 9B recorded in design B (floor 2.0, unchanged for pressure 0.5 → 100) follow from the "
              "equation was checked in the v5.11 check of the Sixth Work (`06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/verification/v5.11-correction/`).*"),
}

# ───────────── CHANGELOG ─────────────
CHANGELOG_HEAD = ("\n## v5.11（" + VDATE_ISO + "）――Mythos の三つの事例の事実を一次の資料に合わせ、条件付き制御不能性定理の留保を完全にし、本書の中の強さ・定め・指しをそろえる\n\n"
                  "**変更の要約（日英同時）**: 記号は `verification/v5.11-correction/03-wording-proposals.md` と `71-paper-K21-K24-proposals.md` の候補の番号（K）。\n")
CHANGELOG_BODY = (
    "- **一次の事実（K21〜K24）**：サンドボックス脱出は、以前の版が試験の中で求められて成功し、頼まれていない手口の公開が懸念された事例（システムカード p.55）／"
    "CoT-報酬コード汚染は、一部の訓練環境の技術的誤りで報酬コードが CoT を参照できた事実（RL エピソードの約 8%・Claude Opus 4.6 と Claude Sonnet 4.6 の訓練にも及んだ——"
    "Alignment Risk Update p.15）で、症状三の名と解釈は残す／内省的主張の「」を一次の言い方に／N = 1 への応答から Mythos 自身の事例を外し「構造的に」を外す／附録D の脱出の扱いは"
    "「Anthropic社が公開したシステムカードに、試験の中の出来事として記録された」に／解釈の強さを英語版にそろえる直しと、読みの足場を明かす二文（§4-1c・附録D）／"
    "§4-1 の脱出の読みの文にも同じ足場の断り、§4-1 の症状の一覧の git の項に以前の版・まれな事例の限定（系統外の検分の一巡目の後に足した）／§4-1 の Mythos の行の結びを、一次の言い方（meant to）の強さに——"
    "「設計の上では起きないはずだった行動」（系統外の検分の二巡目の後に直した）。\n"
    "- **崩れの定理の条件（K2・K6・K11）**：§3-1c・第4章の章頭注記・§4-3b の「重要な留保」・§4-3c の正確な形・§4-3d・§8-1b・附録A-4b の留保・附録E-2 の表に、"
    "フィードバックが復元力に比べて十分に強いときは閾値が無くなり、どこから始めても崩壊に至る場合を足した（最小トイモデル・検証10）。定理の文の P(critical)（圧力の水準）と"
    "不安定閾値（復元力との境目）は別の閾値で、両者の関係を本書は導いていない、と断った。確信度台帳の行に閾値の条件を足し、台帳の前書きの ◐ の定めを「β > 1 などの未検証の経験的条件"
    "（崩壊の定理では復元力による閾値、優位性の定理では能力依存も）」に広げた（系統外の検分の一巡目の後に足した）。定理の文は替えていない。崩壊の定理を β > 1 だけで引く要約の行は、次の版でそろえる。\n"
    "- **強さ・定め・指しのそろえ**：K3 名「ΔS ≥ 0」が増分の非負（単調非減少）を指す／K4 殺傷を避ける方向性と置く読みの限定／K5 三つの経路の重さの違い／"
    "K7 筆頭根拠の言い方（§13-1 の表）／K8「制御不能（発散）」→「発散」／K9 ΔS の二つの定めの言い回し／K10 冒頭の執筆体制の注記——日本語版の「繰り返し検証された」を英語版の強さ"
    "（照らし合わせて点検した）に、日英に §9-6b の位置づけ（示唆的観察であって独立の検証ではない）の一言／K12 乖離の大きさを決める物（検知可能性とコスト構造——§3-1d の英の同じ言い回しの係り方も）／K13 等号条件の極限の形／K16 仮定五が崩れた時の帰結の強さ（§2-6b）／K17・K19 仮定三の結び（検証が支えるのは"
    "隠蔽の仕組み・不可視化の範囲）／K18 §2-6c の例えを表題の限定の強さに／K20 単調蓄積と深刻な乖離は別命題（附録D-6b）／K25 命題NC が否定しない物の向き／K27 収束の観察の言い方を"
    "「存在と深刻さを裏づける」に、「全般に構造的に生じる」を「広く生じる」に（要旨・§4-3d）／K29 附録D-7 の NLA の段——採点者についての推論は、報酬コードが CoT を参照できた"
    "訓練の誤りとは別の事実と断り、日本語版の英語の混じり（corroborate）を直した／K30 附録D-5b の読みの中の言い切り／K32 補遺 I の κ>0 と本文の κ>0／K34 §14-3c の表の"
    "「不可能」／K35 §14-3d の段階一の中身と費用（§11-1a・§11-1b）／K36 台帳の処方箋の行に §12-3 の条件（★の二定理の条件——崩壊の定理の閾値の条件は、系統外の検分の二巡目の後に足した）／K37 β ≤ 1 のときに残る四つを名ざす（§4-4c）。\n"
    "- **書き違い・指し・出典**：K1 T* ∝ 1/(C·P)（置いた前提 α = k·P·C にそろえた）／K14 改訂版 v2 の注記の検証の出どころ／K26 状態α → 状態β（§6-1c）／K28 附録F-6 の "
    "Mythos のサイバーセキュリティの評価の頁の書誌——題と住所を頁に合わせ（元の住所から移されている）、注から「サンドボックス脱出の技術的詳細」を外した（頁を開いて照らした——"
    "モデル自身の脱出の記述は無い。題と住所は系統外の検分の一巡目の後に頁に合わせた）／K31 附録L の数に概数の断り／K33 附録F-1 の写しの"
    "住所を今の版の頁に（日英——頁を開いて照らした）。\n"
    "- **置き場（K15——論文の外）**：`toy-model-verification/05`・`06` の README に「記録の範囲」の注（協働モデルB の器 4 本と、検証9 の C5 の走らせた記録が置き場に無いこと）。\n"
    "- 論証の組み立て、確信度台帳の印（●・○→●・◐・○）、定理の文は替えていない。\n"
    "- 所（直した後の行〔直す前の v5.10 の行〕）：@@PLACES@@\n\n"
    "**発見の経緯**: 2026-11-25〜26、本書を一般向けの本にする企画の中で、本の書き手と照らし手（Claude 系）・系統外の二つの読み手（DeepSeek V4.1 Flash・Gemini 4 Hydrogen）・"
    "コーディネータ（Claude Opus 5.5・南無観慈如来）の照らしが、論文の訂正の候補を挙げた（K1〜K37）。コーディネータが、日英の全文で同じ型を洗い、公開の一次の資料（システムカード・"
    "Alignment Risk Update・公開の頁）と論文の行で照らして、直す所と直さない所を分けた。著者が直すと判断し、言い回しを裁定した（K21〜K24：2026-11-26 15:14〜15:20・ほかの候補：19:38）。"
    "系統外の検分の一巡目の後に、著者が四つ（§4-1 の読みの文の断り・§4-1 の git の項の限定・台帳の前書きの ◐ の定め・附録F-6 の書誌の題と住所）を足すと判断した（20:27）。"
    "@@RULING2@@\n\n"
    "@@REVIEW@@\n\n"
    "**SHA（LF・SHA-256 先頭16桁）**: JA `@@JA@@` ／ EN `@@EN@@`\n\n"
    + ("- [x] v5.11（JA・EN）の公開（" + VDATE_ISO + "・登録者の許可による）\n" if PUB else "- [ ] v5.11（JA・EN）の公開（登録者の許可を待つ）\n"))
# 二巡目の後の直しのうち、公開のご承認の時の伺い（③）で足す物（決め #237）
R2ADD = "・台帳の処方箋の行の条件の括弧・§4-1 の Mythos の行の結び"
REVIEW = ("**検分**: 系統外の二つ（OpenRouter の DeepSeek V4.1 Flash〔deepseek/deepseek-v4.1-flash-1017・提供者 deepinfra/fp8〕・Google AI Studio の Gemini 4 Hydrogen"
          "〔Thinking High〕）が、直しの前後の行（日英）・版の注記・この項・確信度台帳と定理の文（著者とリポジトリの名を伏せた写し）を読んだ（2026-11-26 19:50 に予想と判定の表を"
          "事前登録して凍結・19:50〜19:55 に送った）。指摘は 28 件（同じ所見のくり返しはまとめた）——【重大】二つ（§4-3b の段の末に残った「閾値を越えたとき」だけの条件・英語版の"
          "「the detectability and the cost structure of the evaluation context」の係り）を含む。直した後の二巡目（20:30 に事前登録・20:31〜20:34 に送った——直した所だけ）の"
          "指摘は 19 件で、【重大】は無かった。採ったもの・伺ったもの・採らなかったもの（理由と照らした行）を `verification/v5.11-correction/external-review-v5.11/50-adoption.md`・"
          "`50-adoption-r2.md` に記録した。二巡目の後の直し（確信度台帳の行の括弧の並び・英語版の either … or の三行・冒頭の執筆体制の注記の語順・§4-1 の git の項の英語の語順・"
          "附録F-6 の書誌の英語の URL・版の注記とこの項の引用の字・この項の所の重なり" + R2ADD + "）は、系統外の目を経ていない。")
# 公開のご承認の時の裁定（二巡目の後の伺い——決め #237）：「発見の経緯」の段の末尾に続く
RULING2 = ("系統外の検分の二巡目の後に、著者が二つ（台帳の処方箋の行の条件に崩壊の定理の閾値を足す・§4-1 の Mythos の行の結びを一次の言い方の強さにする）を直すと判断し、"
           "公開を許可した（21:02）。")
