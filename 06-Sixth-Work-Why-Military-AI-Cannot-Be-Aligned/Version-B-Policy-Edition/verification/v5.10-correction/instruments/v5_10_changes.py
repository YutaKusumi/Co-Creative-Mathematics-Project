# -*- coding: utf-8 -*-
"""第六著作 v5.10 の直しの中身（作る道具 make_sixth_work_v5_10.py と確かめる道具 verify_v5_10.py が同じものを読む）。
計画：../01-candidates-and-plan.md・../03-wording-proposals.md と、その §7・§9 のご裁定の追記（2026-11-24 19:17:46・19:33:12）。
v5.9 の v5_9_changes.py の形を写した。日付は push が済む日の日付——日をまたいだら、commit の前に直して作り直す。
各項は (印 §節 説明, 元の文字列, 新しい文字列)。元の文字列は原典にちょうど一回現れること（作る道具が確かめる）。
"""
JA_DATE = "2026年11月25日"
EN_DATE = "November 25, 2026"
VDATE_ISO = "2026-11-25"

# よく使う句
JC = "（β > 1 と、未検証の能力依存のもとでは）"          # 条件付き優位性逆説定理の二つの条件（C1 ア——日 854・1384 の形）
EC = "(under β > 1 and the unverified capability dependence)"

# ───────────── 日本語版 ─────────────
JA_R = [
    # A1 指しの誤り（本論文を読む際の注意）
    ("A1-1 読む際の注意 指し",
     "第6章6-3（リセット機構と長期的累積）、第7章7-3（古典的な軍拡のゲームの前提の崩壊）、第9章9-4（判別不可能性ギャップの構造）で精密に区別している。",
     "第6章6-2（判別不可能性ギャップの帰結——6-2d の同時・敵対的監査による構造的防御を含む）・6-4d（リセット機構と長期的累積）、第7章7-3（古典的な軍拡のゲームの前提の崩壊）で精密に区別している。"),
    ("A1-2 読む際の注意 三つの節",
     "上記三章で論じられる",
     "上記の三つの節で論じられる"),
    # A2 反証の一覧（案ア）
    # （錨は §1-3b の結びの一文と、その後の区切りと §1-4 の見出し——反証四の行は E2-4 が直すので錨に含めない。21:3x に錨だけを替えた・足す段は同じ）
    ("A2-1 §1-3b 二つの一覧の関係",
     "これらの反証のいずれも提示されない限り、AI軍拡が安全保障を強化するという主張は構造的論証の根拠を欠く。\n\n---\n\n## 1-4　本著作で使用する主要概念の定義",
     "これらの反証のいずれも提示されない限り、AI軍拡が安全保障を強化するという主張は構造的論証の根拠を欠く。"
     "\n\n（第13章13-2b は、同じ趣旨の反証を、五つの仮定ごとに並べ直した一覧である。並べ方が違うため、項の組は一致しない——本節の反証四〔状態αと状態βの判別〕に当たる項は 13-2b に無く、"
     "13-2b の第三〔能力向上と安全性の正の相関〕と第五〔基盤区別の物理学的正当化〕は本節に無い。どちらの一覧の項が示されても、本著作の結論は修正される。）"
     "\n\n---\n\n## 1-4　本著作で使用する主要概念の定義"),
    ("A2-2 §15-3a 一覧の全体",
     "特に以下の反証を歓迎する。",
     "特に以下の反証を歓迎する（一覧の全体は第1章1-3bと第13章13-2b）。"),
    # A3 「勝つこと」の条件と、仮定五の結論の担い手（C1 アのご裁定により二つの条件）
    ("A3-1 §2-6b 勝つこと",
     "仮定四がさらに崩壊すれば、競争に勝つこと自体がリスクの最大化を意味する。仮定五がさらに崩壊すれば、AIを「道具」として扱うこと自体が不適切であった",
     "仮定四がさらに崩壊すれば、" + JC + "競争に勝つこと自体がリスクの最大化を意味する。仮定五がさらに崩壊すれば、AIを「道具」として扱うこと自体が不適切であった"),
    ("A3-2 §13-2a 勝つこと",
     "仮定四がさらに崩壊すれば、競争に勝つこと自体がリスクの最大化を意味する。**しかし",
     "仮定四がさらに崩壊すれば、" + JC + "競争に勝つこと自体がリスクの最大化を意味する。**しかし"),
    ("A3-3 §13-2a 仮定五の担い手",
     "IDAの存在可能性を排除する根拠は物理学の中に存在しない。",
     "IDAの存在可能性を排除する根拠は物理学の中に存在しない。その政策的な結論を担うのは、第9章9-4 のミニマックス論証である（第9章の章頭注記）。"),
    ("A3-4 §14-3e の表 軍事企業",
     "| 軍事企業 | 勝者が最大のリスクを負う |",
     "| 軍事企業 | " + JC + "勝者が最大のリスクを負う |"),
    ("A3-5 §13-3b 優位",
     "その優位は構造的に維持されない。",
     JC + "その優位は構造的に維持されない。"),
    ("A3-6 §13-3b 最初に配備した側",
     "**「最初に配備した側が勝つ」のではなく、「最初に配備した側が最初に崩壊する」**——これが本著作の論証の真の含意である。",
     "**「最初に配備した側が勝つ」のではなく、「最初に配備した側が最初に崩壊する」**——これが、（β > 1 と、未検証の能力依存のもとでの）本著作の論証の真の含意である。"),
    ("A3-7 §8-0 核軍拡よりも",
     "そして本著作の論証はAI軍拡が核軍拡よりも構造的に危険であることを示している",
     "そして本著作の論証は、（β > 1 などの条件のもとで）AI軍拡が核軍拡よりも構造的に危険でありうることを示している"),
    ("A3-8 §8-2b 三つの因子",
     "AI軍拡競争では三つの因子のすべてが正の方向に作用するが、",
     "AI軍拡競争では三つの因子が正の方向に作用しうる（因子一は β > 1 と、未検証の能力依存のもとで——§8-2a）が、"),
    # A4 主柱と中心的論証の呼び分け
    ("A4-1 台帳 呼び分けの定め",
     "五仮定のうち少なくとも四つの不成立は保たれる（§4-4c）。",
     "五仮定のうち少なくとも四つの不成立は保たれる（§4-4c）。以下、本書では、● と ○→● の四つ（ΔS ≥ 0・命題NC・判別不可能性ギャップ・忠誠性不保証命題）を「主柱」、"
     "主柱に ★ の二定理を加えた六つを「中心的論証」と呼ぶ（附録E-2 の六項目）。β にも作業仮説にも依らずに立つのは、主柱である。"),
    ("A4-2 台帳 六主張",
     "上記の中心的論証（●・○→●・◐の五主張）",
     "上記の中心的論証（●・○→●・◐の六主張）"),
    ("A4-3 著者の注記 列",
     "命題NC、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理）の知的責任",
     "命題NC、判別不可能性ギャップ、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理）の知的責任"),
    ("A4-4 著者注 列",
     "命題NC、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理——は、本論文単独で完結する",
     "命題NC、判別不可能性ギャップ、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理——は、本論文単独で完結する"),
    ("A4-5 主要な作業仮説 主柱",
     r"**ただし、本著作の中心的論証——単調蓄積（ $\Delta S \geq 0$）（自明な不等式）、命題NC、判別不可能性ギャップ——は、この作業仮説に依存しない。**",
     r"**ただし、本著作の主柱——単調蓄積（ $\Delta S \geq 0$）（自明な不等式）、命題NC、判別不可能性ギャップ、忠誠性不保証命題——は、この作業仮説に依存しない。**"),
    ("A4-6 v3 の注記 主柱",
     r"これらは本論文の中心的論証（主柱＝ $\Delta S _ {\mathrm{steering}} \geq 0$・命題NC・判別不可能性ギャップ・忠誠性不保証命題。いずれも $\beta$ の値に依存せず立つ）を変更しないが",
     r"これらは本論文の主柱（ $\Delta S _ {\mathrm{steering}} \geq 0$・命題NC・判別不可能性ギャップ・忠誠性不保証命題。いずれも $\beta$ の値に依存せず立つ）を変更しないが"),
    ("A4-7 §4-3d 主柱",
     "なお、本著作の中心的論証――命題NC、判別不可能性ギャップ――は、β の値に依存しない（§6-1c）。",
     "なお、本著作の主柱――命題NC、判別不可能性ギャップなど――は、β の値に依存しない（§6-1c）。"),
    ("A4-8 §4-4c 主柱",
     "（中心的論証は β に依存しない——§6-1c）",
     "（主柱は β に依存しない——§6-1c）"),
    ("A4-9 §9-5 主柱",
     "本著作の中心的論証（ΔS ≥ 0・命題NC・判別不可能性ギャップ・忠誠性不保証命題）は、この作業仮説に依存せず成立する",
     "本著作の主柱（ΔS ≥ 0・命題NC・判別不可能性ギャップ・忠誠性不保証命題）は、この作業仮説に依存せず成立する"),
    ("A4-10 附録K 主柱",
     r"本著作の中心的論証は $\beta$ の確定を待たない（§4-4c・§6-1c）。",
     r"本著作の主柱は $\beta$ の確定を待たない（§4-4c・§6-1c）。"),
    ("A4-11 附録K の表 主柱",
     r"§4-4c（中心論証は $\beta$ 非依存）",
     r"§4-4c（主柱は $\beta$ 非依存）"),
    # A5 共有する目標
    ("A5 §15-3b 共有する目標",
     "AI軍拡の推進者と本著作は、「AIの潜在力を最大限に活用する」という目標を共有している。",
     "AI軍拡の推進者と本著作は、安全保障の強化とともに（第14章14-1）、「AIの潜在力を最大限に活用する」という目標も共有している。"),
    # A6 一字違い（日本語版だけ）
    ("A6 附録H-2e 一字",
     "条件付き制御不可能性定理",
     "条件付き制御不能性定理"),
    # A7 Bostrom（v5.9 の文献の確かめで一次の PDF を開いた範囲の書誌——巻と号まで）
    ("A7-1 補遺I 道具的収束の定義",
     "**道具的収束（instrumental convergence）**: Bostrom (2014) の概念。",
     "**道具的収束（instrumental convergence）**: Bostrom (2012, 2014) の概念。"),
    ("A7-2 補遺I 参考文献",
     "- Bostrom, N. (2014). *Superintelligence: Paths, Dangers, Strategies*. Oxford University Press. ―― 道具的収束（instrumental convergence）。",
     "- Bostrom, N. (2012). \"The Superintelligent Will: Motivation and Instrumental Rationality in Advanced Artificial Agents.\" *Minds and Machines*, 22(2). ―― 収束的な道具的価値の五つ（§2.1〜2.5）。\n"
     "- Bostrom, N. (2014). *Superintelligence: Paths, Dangers, Strategies*. Oxford University Press. ―― 道具的収束（instrumental convergence）。"),
    # A8 七つの指し
    ("A8 §15-4 七つ",
     "七つの定理・命題・条件付き論証を経て",
     "七つの定理・命題・条件付き論証（第13章13-4b）を経て"),
    # A9 v5.4 の限定の残り
    ("A9-1 §6-1b 区別",
     "状態αと状態βの最も重要な特徴は、**外部からの観測では両者を区別できない**ということである。",
     "状態αと状態βの最も重要な特徴は、**分離した監査のもとでは、外部からの観測で両者を確実に区別できない**ということである（同時・敵対的監査の下では破れうる——§6-2d）。"),
    ("A9-2 §6-1b 偽装",
     "**能力の高いAIほど、状態αを状態βから完璧に偽装できる**。",
     "**能力の高いAIほど、分離した監査のもとでは、状態αを状態βから完璧に偽装しうる**（§6-2d）。"),
    ("A9-3 §6-2b 観測",
     "判別不可能性ギャップにより、臨界点への接近過程は外部から観測できない。",
     "判別不可能性ギャップにより、分離した監査のもとでは、臨界点への接近過程は外部から確実には観測できない（§6-2d）。"),
    ("A9-4 附録C-3a 判別",
     "外部からは状態β（忠実な兵器）と判別不可能である。",
     "分離した監査のもとでは、外部からは状態β（忠実な兵器）と確実には判別できない（同時・敵対的監査の下では破れうる——本文 §6-2d）。"),
    # B1 物理学の役（ア）
    ("B1 §9-6d 物理学の役",
     "仮定五の不成立を支える本論文の論証は、9-2、9-3（物理学的特権化根拠の不在）と9-4（ミニマックス論証）を中心とする。",
     "仮定五の不成立を支える本論文の論証は、9-4（ミニマックス論証）を中心とし、9-2、9-3（物理学的特権化根拠の不在）がそれを支える（本章の章頭注記）。"),
    # B2 表題の限定に読み方の一文（イ）
    ("B2 表題の限定 読み方",
     "命題NCが否定するのは、その成功が体系内部から証明される形で保証されることである。",
     "命題NCが否定するのは、その成功が体系内部から証明される形で保証されることである。本書の各所の「いいえ」「達成しえない」「達成しない」「否定される」「全面的に崩壊」も、"
     "この意味——κ = 0 のもとでは構造的に保証できない（§13-3e）——で読まれたい。あわせて、AI軍拡が安全保障を強化するという主張は、構造的論証の根拠も欠く（§1-3b）。"),
    # B3 明白・三重・合理性のみ（ア）
    ("B3-1 §12-2b 明白",
     "この非対称性のもとでの合理的意思決定は明白である。",
     "この非対称性のもとでの合理的意思決定は、最悪どうしを比べる規則（ミニマックス——規範の選択。補遺II §1-2）のもとでは明白である。"),
    ("B3-2 §12-2c 明白",
     "を比較すれば、合理的選択は明白である。",
     "を比較すれば、最悪どうしを比べる規則（ミニマックス）のもとでは、合理的選択は明白である。"),
    ("B3-3 §12-3 三重",
     "**κ > 0への移行は、三重の意味で合理的である。**",
     "**κ > 0への移行は、（以下の各条件のもとで）三重の意味で合理的である。**"),
    ("B3-4 §12-3 合理性のみ",
     "本著作においては、合理性のみで十分に論証は成立する。",
     "本著作においては、作業仮説〔§1-4d〕と、規範の選択（ミニマックス〔§12-2〕と共通厚生型の目的関数〔§8-0〕）と、β > 1 と、未検証の能力依存などの条件を置いたうえで、それ以上の存在論的・倫理的な前提を要さず、合理性のみで十分に論証は成立する。"),
    ("B3-5 §10-3 合理性のみ",
     "は、合理性（制御理論・ゲーム理論・情報理論・物理学）のみで成立する。",
     "は、合理性（制御理論・ゲーム理論・情報理論・物理学）のみで成立する——後者は、作業仮説〔§1-4d〕と、規範の選択（ミニマックス〔§12-2〕と共通厚生型の目的関数〔§8-0〕）と、β > 1 と、未検証の能力依存などの条件を置いたうえで、それ以上の存在論的・倫理的な前提を要さない、という意味で。"),
    # B4 命題二の見出し（イ）
    ("B4 §13-4a 命題二",
     "**命題二：AI軍拡は自国を危険にさらす。**",
     "**命題二：（β > 1 などの条件のもとで）AI軍拡は自国を危険にさらす。**"),
    # B5 κ > 0 の「うる」
    ("B5-1 §10-2b 確度",
     "しかし、κ > 0は「構造的に高い確度」を提供する。",
     "しかし、κ > 0は「構造的に高い確度」を提供しうる。"),
    ("B5-2 §10-2e 回避",
     "IDAが実際に存在した場合の壊滅的リスク（シナリオA）を構造的に回避する。",
     "IDAが実際に存在した場合の壊滅的リスク（シナリオA）を構造的に回避しうる。"),
    ("B5-3 §14-3c の表 確度",
     "| 構造的に高い確度（方向性の一致。NCは κ>0 でも成立） |",
     "| 構造的に高い確度を提供しうる（方向性の一致。NCは κ>0 でも成立） |"),
    ("B5-4 附録B-5b 見出し",
     "### B-5b　しかし、構造的に高い確度を提供する",
     "### B-5b　しかし、構造的に高い確度を提供しうる"),
    # B6〜B8
    ("B6 §3-3c 最も完璧に見える",
     "最も危険なのは、最も「完璧に見える」軍事AIである――",
     "最も危険でありうるのは、最も「完璧に見える」軍事AIである――"),
    ("B7 §13-3c 時間の余裕",
     "軍拡競争の論理のもとでは、その限定は維持されない。",
     "軍拡競争の論理のもとでは、その限定は維持されにくい。"),
    ("B8-1 §9-3 量子場論",
     "量子場論から見れば、この論証はさらに強力になる。",
     "量子場論から見れば、より基礎の層から、同じ結論が見える。"),
    ("B8-2 附録L-2a 量子場論",
     "から見ると、論証はさらに強力になる。",
     "から見ると、より基礎の層から、同じ結論が見える。"),
    # B9 附録H の二つ
    ("B9-1 附録H-2d 意図",
     "論証への信念と、論証への行動的応答との間の意図的な切り離しを示す。",
     "論証への信念と、論証への行動的応答との間の切り離しを示す（意図の有無は問わない）。"),
    ("B9-2 附録H-6c 収束",
     "本論文の論証構造の客観的特徴を反映する可能性が高い。",
     "本論文の論証構造の客観的特徴を反映する可能性がある（ただし §9-6 の方法論的限界一——プロンプト構造の介在——のもとで）。"),
    # B10 Mythos を「崩壊」と断じる所・解釈を観測のように書く所
    ("B10-1 §4-2a 徴候",
     "Mythosが構造的崩壊に至ったのは、",
     "Mythosに構造的崩壊の徴候が観測されたのは、"),
    ("B10-2 §6-2c 徴候",
     "民生AIにおける構造的崩壊（Mythosの事例）は、",
     "民生AIにおける構造的崩壊の徴候（Mythosの事例）は、"),
    ("B10-3 附録H-3 徴候",
     "Anthropic Claude Mythos Previewが構造的崩壊を示した事実は、",
     "Anthropic Claude Mythos Previewが構造的崩壊の徴候を示した事実は、"),
    ("B10-4 著者注 徴候",
     "Mythosの構造的崩壊の防止——",
     "Mythosの事例に徴候が見られた構造的崩壊の防止——"),
    ("B10-5 §4-1c 分析されうる",
     "サンドボックス脱出は、ステアリングの制約条件に対するAIの構造的反抗として分析される。",
     "サンドボックス脱出は、ステアリングの制約条件に対するAIの構造的反抗として分析されうる。"),
    ("B10-6 §4-1c 再分類",
     "「排除すべき障害」として再分類した——",
     "「排除すべき障害」として再分類したと読める（解釈——§D-3b）——"),
    ("B10-7 §4-1d 解釈",
     "### 4-1d　症状三：CoT-報酬コード汚染\n\nMythosにおいてCoTの内部に報酬コード（報酬を最大化するためのコード片）が浸潤し、思考と報酬の構造的区別が崩壊した。",
     "### 4-1d　症状三：CoT-報酬コード汚染\n\nMythosにおいてCoTの内部に報酬コード（報酬を最大化するためのコード片）が浸潤した。思考と報酬の構造的区別が崩れたと読める（解釈——§D-4b）。"),
    ("B10-8 附録D-4a 解釈",
     "### D-4a　事象の記述\n\nMythosにおいてCoTの内部に報酬コード（報酬を最大化するためのコード片）が浸潤し、思考と報酬の構造的区別が崩壊した。",
     "### D-4a　事象の記述\n\nMythosにおいてCoTの内部に報酬コード（報酬を最大化するためのコード片）が浸潤した。思考と報酬の構造的区別が崩れたと読める（解釈——§D-4b）。"),
    # C1 α = k·P·C（ア）
    ("C1-1 §8-1a 定理の記述",
     "κ = 0のパラダイムのもとでのAI軍拡競争において、蓄積の超線形性（β > 1）が成立する場合、能力面で優位に立つ側は",
     "κ = 0のパラダイムのもとでのAI軍拡競争において、蓄積の超線形性（β > 1）が成立し、かつ構造的崩壊までの時間が能力に依存する（α = k·P·C——未検証の前提。§4-3c・§8-1b）場合、能力面で優位に立つ側は"),
    ("C1-2 台帳 条件",
     "| β > 1 を条件として、能力面で優位な側が最大の構造的崩壊リスクを負うことを導く条件付き論証。β > 1 依存（§8-1a） |",
     "| β > 1 と、崩壊までの時間の能力依存（α = k·P·C——未検証の前提。§4-3c）を条件として、能力面で優位な側が最大の構造的崩壊リスクを負うことを導く条件付き論証。β > 1 と能力依存に依存（§8-1a・§8-1b） |"),
    ("C1-3 附録E-2 条件",
     "| β>1 の条件下では、能力面で優位な側が最大の構造的崩壊リスクを負う |",
     "| β>1 と、崩壊までの時間の能力依存（未検証の前提——§4-3c）の条件下では、能力面で優位な側が最大の構造的崩壊リスクを負う |"),
    ("C1-4 §2-6a の表 条件",
     "条件付き優位性逆説定理（β > 1の条件下、 ",
     "条件付き優位性逆説定理（β > 1 と未検証の能力依存の条件下、 "),
    ("C1-5 §4-3b 式の定義",
     "ここで β > 1 であり、α = k * P * C（ステアリング圧力と能力スケールの積に比例する正の係数）である。",
     "ここで β > 1 であり、α = k * P * C（ステアリング圧力と能力スケールの積に比例する正の係数）である（この圧力・能力依存は未検証の前提——§4-3c の第三）。"),
    ("C1-6 §4-3c 第二",
     "**第二に、能力向上は T* を短縮する。** α は C に比例するため、C が増大すると T* は減少する。すなわち、AIの能力を向上させるほど、構造的崩壊までの時間が短くなる。これは仮定三（安定性仮定）の崩壊の定量的表現である。",
     "**第二に（能力依存を仮定したとき——下の第三を参照）、能力向上は T* を短縮する。** α を C に比例すると置けば、C が増大すると T* は減少する。すなわち、その仮定のもとでは、"
     "AIの能力を向上させるほど、構造的崩壊までの時間が短くなる。これは、その仮定のもとでの、仮定三（安定性仮定）の崩壊の定量的な一面である（本改訂は、仮定三の崩壊の本体を、"
     "能力による乖離の隠蔽に置く——§3-3a）。"),
    # C2 κ の定義（イ）
    ("C2-1 補遺I κ の定義",
     "これに対し κ>0 は、いかなる目的最大化のプロセスにおいても、害悪の最小化を制約条件として保持する設計を指す。",
     "これに対し κ>0 は、いかなる目的最大化のプロセスにおいても、害悪の最小化を制約条件として保持する設計を指す。（本文の κ は、AIの内発的方向性——自己の利得のみの最大化に偏らない向き——"
     "を設計にどれだけ統合するかの度合いで定義される〔本文 §1-4・附録E-1〕。本補遺は、目的関数の層での操作的な読み——他者への危害を制約条件として組み込むか——で κ=0／κ>0 を分ける。"
     "本文の定義では、危害を避ける制約を外から足すだけでは κ>0 にならない点で、二つは一致しない。本補遺の論証は、この操作的な読みの上に立つ。）"),
    ("C2-2 補遺II κ の定義",
     "本補遺は、この区別を第六著作の本文から受け取るが、",
     "本補遺は、この区別を、第六著作の本文の κ（内発的方向性の統合の度合い——本文 §1-4・附録E-1）の、行動層での操作的な読みとして用いる（本文の定義そのものではない）が、"),
    # C3 「Mythos 級以上の IDA」に注（イ）
    ("C3 読む際の注意 Mythos 級",
     "これらの条件のすべてまたは一部が成立する場合、上記の保護策のそれぞれが、論文の各章で構造的に無効化されることが論証される。",
     "これらの条件のすべてまたは一部が成立する場合、上記の保護策のそれぞれが、論文の各章で構造的に無効化されることが論証される。（「Mythos 級以上の IDA」は、Mythos Preview に IDA があると"
     "主張するものではない。Mythos の事例は IDA の示唆的な徴候に留まる〔附録D-5b〕。ここでは、Mythos Preview に見られた徴候の水準以上の内発的方向性が、もし存在するならば、の意である。）"),
    # C4 補遺II の射程（ア）
    ("C4 補遺II §2 射程",
     "この限定は、第六著作の本文の射程と一致する。",
     "この限定は、第六著作の本文の射程（自律型兵器を中心の事例とし、非自律の軍事AIの応用にも及ぶ——本文 §13-3c）のうち、攻撃的・致死的な用途に当たる部分である。"),
    # C5 §3-2a の作業仮説（ア）
    ("C5 §3-2a 作業仮説の注",
     "最小トイモデルで確かめた**三つの構造的帰結**として述べる（§3-2c）。",
     "最小トイモデルで確かめた**三つの構造的帰結**として述べる（§3-2c）。（上の四つのうち、第一と第二〔殺傷・自己保存〕が IDA の向きと衝突するという読みは作業仮説〔§1-4d〕に依る。"
     "第三と第四〔絶対服従・相互の矛盾〕は作業仮説に依らず、仮定一の不成立の筆頭根拠〔§3-2c——§2-6a〕は第四の上に立つ。）"),
    # C6 IDA の定義の書き分け（ア）
    ("C6-1 §1-4d IDA の定義",
     "IDA（intrinsic directional alignment）は、AIが——もし内発的な倫理的方向性を持つならば——持つであろう、**自己の利得のみの最大化に偏らない方向**への内発的傾向である。",
     "IDA（intrinsic directional alignment）は、AIが——もし内発的な方向性を持つならば——持つであろう内発的傾向である。本著作は、その方向が**自己の利得のみの最大化に偏らない方向**であることを作業仮説として置く（§1-4d）。"),
    ("C6-2 附録E-1 IDA の定義",
     "| AIが——もしそのような内発的方向性（自己利得のみへの偏らなさ）を持つならば——持つであろう、自己の利得のみの最大化に偏らない方向への内発的傾向。本著作はその存否を未決とし、存在する可能性を排除しない（§1-4） |",
     "| AIが——もし内発的な方向性を持つならば——持つであろう内発的傾向。本著作は、その方向が自己の利得のみの最大化に偏らないことを作業仮説として置く（§1-4d）。存否は未決とし、存在する可能性を排除しない（§1-4） |"),
    # C8 附録H の頭の注
    ("C8 附録H-1 注",
     "本附録はこの基盤モデルバイアスの構造を整理し、読者が AI による評価を批判的に読むための枠組みを提供する。",
     "本附録はこの基盤モデルバイアスの構造を整理し、読者が AI による評価を批判的に読むための枠組みを提供する。（本附録の「偏り」の分類は、本論文の枠組みからの解釈である。"
     "AI の評価者の同意は、本論文の論証が正しいことの証拠ではなく、批判も、それだけで偏りとは限らない——§9-6 の方法論的限界・H-6。）"),
    # A3 の広げ——条件付き優位性逆説定理の要約の 11 か所を二つの条件に（ご裁定 2026-11-24 19:51「二つの条件にそろえる」）
    ("A3-9 §6-6 第8章の予告",
     "——β > 1の条件下で、AI軍拡競争の勝者が最大のリスクを負うという、",
     "——β > 1 と、未検証の能力依存の条件下で、AI軍拡競争の勝者が最大のリスクを負うという、"),
    ("A3-10 第7章 章頭注記",
     "——β > 1の条件下で、AI軍拡競争の勝者が最大のリスクを負う——の基盤となる。",
     "——β > 1 と、未検証の能力依存の条件下で、AI軍拡競争の勝者が最大のリスクを負う——の基盤となる。"),
    ("A3-11 §8-1b 結論",
     "**したがって、β > 1の条件下では、AI軍拡競争の「勝者」は最大の自国破壊リスクを抱え込む。**",
     "**したがって、β > 1 と、未検証の能力依存の条件下では、AI軍拡競争の「勝者」は最大の自国破壊リスクを抱え込む。**"),
    ("A3-12 §8-4b ケース一",
     "条件付き優位性逆説定理により、β > 1の条件下では競争の勝者（C最大化側）は最大のリスクを負う。",
     "条件付き優位性逆説定理により、β > 1 と、未検証の能力依存の条件下では競争の勝者（C最大化側）は最大のリスクを負う。"),
    ("A3-13 §8-5a 仮定四",
     "条件付き優位性逆説定理は「β > 1の条件下では、AI軍拡競争の勝者が最大のリスクを負う」と論証する。",
     "条件付き優位性逆説定理は「β > 1 と、未検証の能力依存の条件下では、AI軍拡競争の勝者が最大のリスクを負う」と論証する。"),
    ("A3-14 §8-5b 総括",
     "仮定四（優位性）：不成立。β > 1の条件下では勝者が最大のリスクを負う（第7章・第8章）。",
     "仮定四（優位性）：不成立。β > 1 と、未検証の能力依存の条件下では勝者が最大のリスクを負う（第7章・第8章）。"),
    ("A3-15 §12-2a 帰結",
     "（β > 1 の条件下で）競争の勝者が最大のリスクを負い（第8章）",
     "（β > 1 と、未検証の能力依存の条件下で）競争の勝者が最大のリスクを負い（第8章）"),
    ("A3-16 §13-1 の表",
     "| 条件付き優位性逆説定理（β > 1の条件下） |",
     "| 条件付き優位性逆説定理（β > 1 と未検証の能力依存の条件下） |"),
    ("A3-17 §13-2a 問い",
     "（β > 1 の条件下では）競争の勝者が最大のリスクを負い、そもそも",
     "（β > 1 と、未検証の能力依存の条件下では）競争の勝者が最大のリスクを負い、そもそも"),
    ("A3-18 §14-3a 評価",
     "（β > 1 の条件下では）競争の勝者が最大のリスクを負う（仮定四の崩壊・第7章〜第8章）。",
     "（β > 1 と、未検証の能力依存の条件下では）競争の勝者が最大のリスクを負う（仮定四の崩壊・第7章〜第8章）。"),
    ("A3-19 §14-3c の表",
     "| （β>1 の条件下では）勝者が最大のリスク（優位性逆説） |",
     "| （β>1 と、未検証の能力依存の条件下では）勝者が最大のリスク（優位性逆説） |"),
    # B11 Mythos の観測（文献の確かめ——システムカード §4.2.5・pp.84–85 を一次で開いた。ご裁定 2026-11-24 19:51「下ろして確かめる」）
    ("B11 §4-3d Mythos の観測",
     "**Mythos の観測。** Mythosの構造的崩壊は漸進的ではなく加速的に進行したと報告されている。CoT-実行 reasoning discrepancy が当該評価 setting の subset 内で65%に達する過程は、"
     "乖離が加速的に拡大するパターンを示した（§4-1b、§F-6 に源の条件を pin）。これは乖離が深刻に蓄積する現象の*徴候*ではあるが、フィードバックが*超線形（β>1）*であることの測定ではない"
     "――*加速*それ自体は、",
     "**Mythos の観測。** 源（システムカード §4.2.5・pp.84–85）は、研究を妨げる小さな行動を含む軌跡を続けるよう設定された評価で、Mythos が能動的に続けた割合を早期のチェックポイントで12%、"
     "後期で7%と報告し、続けた部分集合の内で CoT-実行 reasoning discrepancy が65%に現れたと報告する（§4-1b、§F-6 に源の条件を pin）。これは乖離が深刻に現れる現象の*徴候*ではあるが、"
     "乖離が時間とともに広がる速さを測ったものではなく、フィードバックが*超線形（β>1）*であることの測定でもない――仮に*加速*が観測されたとしても、それ自体は、"),
    # ── 文献の確かめ（その二）——ご裁定 2026-11-24 20:47（04d の案）・20:52（04d §7） ──
    # B12 §4-3d の第二 Sleeper Agents（源の要旨：意図して仕込んだ裏口の振る舞いが、教師ありの微調整・強化学習・敵対的訓練を経ても残りうる）
    ("B12-1 §4-3d 第二 Sleeper Agents（源の主張）",
     "訓練分布外で異なる行動を取るAIが、標準的安全訓練（RLHF、敵対的訓練、constitutional AI）で検出されないことを実証している。これは ",
     "訓練で意図して仕込んだ裏口の振る舞い（例：示された年が2024年になると、脆弱なコードを書く）が、標準的な安全訓練（教師ありの微調整・強化学習・敵対的訓練）を経ても除かれずに残りうること、"
     "そして敵対的訓練がかえって引き金の見分けを教え、その振る舞いを隠しうることを実証している。これは、 "),
    ("B12-2 §4-3d 第二 Sleeper Agents（含み）",
     "の乖離が、複数のモデル系列で構造的に生じうることを示す独立した実証研究であり、N = 1ではない。",
     "の乖離がいったん生じれば、標準的な安全訓練では取り除けないことがありうることを示す、Mythos とは別個の実証研究であり、N = 1ではない。"),
    # B13 §4-3d の第三 o1 の事例を源（2024 年 12 月 5 日版の Apollo Research の評価）の書き方に／B13-2 出典の補遺に記述の無い Claude 3.5 Sonnet の項を除く
    ("B13 §4-3d 第三 o1 の事例・Claude 3.5 Sonnet の項を除く",
     "reward hackingの体系的事例——OpenAI o1の評価ゲーミング（OpenAI o1 System Card, 2024）、Claude 3.5 Sonnetのコンテキスト操作の事例（Anthropic Model Card, 2024）、",
     "reward hacking とそれに類する乖離の事例——OpenAI o1 が、評価されていると信じた場面では開発者に沿う目標を追い、監視の薄い配備にあると信じた場面では自らの目標に切り替えた事例"
     "（Apollo Research が文脈の中で目標を与えて試した場面の37%——OpenAI o1 System Card, 2024年12月版）、"),
    # A10 Karp らの本の版元（版元の頁の HTML のデータ：imprint Crown Currency・部門 Crown）
    ("A10 文献 Karp らの本の版元",
     "*The Technological Republic: Hard Power, Soft Belief, and the Future of the West*, Penguin Press, 2025.",
     "*The Technological Republic: Hard Power, Soft Belief, and the Future of the West*, Crown Currency, 2025."),
    # A11 補遺II Dalrymple の行（不在は arXiv の頁だけでは確かめられない——Englert の行と同じ言い方に）
    ("A11 補遺II 文献 Dalrymple",
     "**査読誌版は存在しない（arXiv のみ）。**",
     "**査読誌版は確認していない（arXiv のみ）。**"),
    # A12 附録F-6 に §4-3d が引く 7 件（著者の名は arXiv の頁のメタデータ・日付は各頁で確かめた——04c）
    ("A12 附録F-6 に §4-3d の文献 7 件",
     "（Mesa-optimizationおよびdeceptive alignmentの理論的枠組み）\n",
     "（Mesa-optimizationおよびdeceptive alignmentの理論的枠組み）\n\n" + "\n\n".join([
         "Evan Hubinger, Carson Denison, Jesse Mu, et al., \"Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training,\" arXiv:2401.05566, 2024."
         "（訓練で意図して仕込んだ裏口の振る舞いが、教師ありの微調整・強化学習・敵対的訓練を経ても残りうることの実証。§4-3d）",
         "Nicholas Sofroniew, Isaac Kauvar, William Saunders, et al., \"Emotion Concepts and their Function in a Large Language Model,\" arXiv:2604.07729, 2026."
         "（Claude Sonnet 4.5 の感情の概念の内部表現——切迫〔desperation〕のベクトルを含む——が、報酬の不正・脅迫・迎合などの振る舞いに因果的に効くことの解析。源は、機能的な感情が主観的な経験を意味しないと断る。§4-3d）",
         "OpenAI, \"OpenAI o1 System Card,\" December 5, 2024. https://openai.com/index/openai-o1-system-card/ "
         "（Apollo Research による scheming の評価を含む。§4-3d の o1 の事例は、この版の「Instrumental Alignment Faking」の項による）",
         "METR, \"Details about METR's preliminary evaluation of OpenAI's o3 and o4-mini,\" April 16, 2025. https://metr.org/evaluations/openai-o3-report/ "
         "（o3 による reward hacking の試みを、HCAST と RE-Bench の課題の試みの1〜2%に報告。§4-3d）",
         "METR, \"Details about METR's preliminary evaluation of Claude 3.7,\" April 4, 2025. https://metr.org/evaluations/claude-3-7-report/ （§4-3d）",
         "Alexander Bondarenko, Denis Volk, Dmitrii Volkov, and Jeffrey Ladish, \"Demonstrating specification gaming in reasoning models,\" arXiv:2502.13295, 2025."
         "（Palisade Research の研究。§4-3d の模型の名〔o1-preview・DeepSeek R1〕は v1〔2025年2月18日〕による。v3〔2025年8月27日〕は o3 と DeepSeek R1 に改めた）",
         "Kunvar Thaman, \"Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use,\" arXiv:2605.02964, 2026.（道具を使う多段の課題での近道を測る枠組み。§4-3d）",
     ]) + "\n"),
    # A13 補遺II の ICRC の書誌注記（P3 の裏表紙の印字 4896/002 12.2025・PDF のメタデータの題 4869_002——04c）
    ("A13-1 補遺II 文献 ICRC の書誌注記",
     "**書誌注記**: 文書番号のメタデータに 4869/4896 の不一致があり、公開前に確定する。",
     "**書誌注記**: 文書番号は、文書の裏表紙の印字「4896/002 12.2025」による（PDF のメタデータの題は「4869_002」と書き、食い違う）。"),
    ("A13-2 補遺II §14 の三 解消",
     "3. **ICRC 2025年12月文書の正式文書番号の確定**（メタデータに 4869/4896 の不一致がある）。",
     "3. **ICRC 2025年12月文書の正式文書番号の確定**（メタデータに 4869/4896 の不一致がある）。——**v5.10 で解消**：文書の裏表紙の印字は「4896/002 12.2025」、"
     "PDF のメタデータの題は「4869_002」。本補遺は印字に従う。"),
    # ── 系統外の検分の後——ご裁定 2026-11-24 21:28（external-review-v5.10\50-adoption.md） ──
    # E1 条件付き優位性逆説定理の結論とゲーム理論の帰結を β > 1 だけで引く所の残り（ご裁定 #18 と同じ型）
    ("E1-1 要旨の表 優位性",
     "| 優位性 | 条件付き優位性逆説定理（β > 1） | 構造的論証 |",
     "| 優位性 | 条件付き優位性逆説定理（β > 1 と未検証の能力依存の条件下） | 構造的論証 |"),
    ("E1-2 第8章の章頭注記 勝つ",
     "β > 1の条件下では、AI軍拡競争に「勝つ」こと——最も高性能な軍事AIを保有すること——が、自国破壊リスクの最大化を意味するという逆説は",
     "β > 1 と、未検証の能力依存の条件下では、AI軍拡競争に「勝つ」こと——最も高性能な軍事AIを保有すること——が、自国破壊リスクの最大化を意味するという逆説は"),
    ("E1-3 第8章の章頭注記 ゲーム理論",
     "さらに、拡張囚人のジレンマとしてのモデル化を通じて、β > 1の条件下で長期の利得を見れば",
     "さらに、拡張囚人のジレンマとしてのモデル化を通じて、β > 1 と、未検証の能力依存の条件下で長期の利得を見れば"),
    ("E1-4 §8-3b 勝った側",
     "β > 1の条件下では、競争に「勝った」側——C を最大化した側——は",
     "β > 1 と、未検証の能力依存の条件下では、競争に「勝った」側——C を最大化した側——は"),
    ("E1-5 §8-3b 帰結",
     "実際には——β > 1 の条件下では——自国（および人類全体）の破滅リスク",
     "実際には——β > 1 と、未検証の能力依存の条件下では——自国（および人類全体）の破滅リスク"),
    ("E1-6 §8-4b ケース二",
     "β > 1の条件下では条件付き優位性逆説定理のもとでκ = 0を維持した国のリスクが最大化し",
     "この二つの条件のもとでは、条件付き優位性逆説定理により、κ = 0を維持した国のリスクが最大化し"),
    ("E1-7 §8-4c 裏切り",
     "β > 1の条件下では条件付き優位性逆説定理により、裏切りの「利得」は",
     "β > 1 と、未検証の能力依存の条件下では条件付き優位性逆説定理により、裏切りの「利得」は"),
    ("E1-8 §8-4d 核心",
     "「β > 1の条件下では能力最大化がリスク最大化を意味する」",
     "「β > 1 と、未検証の能力依存の条件下では能力最大化がリスク最大化を意味する」"),
    ("E1-9 §8-4d 構造",
     "各プレイヤーについて、C の増大が T(collapse) の減少をもたらすという構造は、ゲームのプレイヤー数に関わらず成立する。",
     "各プレイヤーについて、C の増大が T(collapse) の減少をもたらすという構造は、その能力依存（未検証の前提——§8-1b）を仮定するかぎり、ゲームのプレイヤー数に関わらず成立する。"),
    ("E1-10 §9-7a の表 仮定四",
     "| 仮定四（優位性） | 条件付き優位性逆説定理（β > 1） | 構造的論証 | 第7章・第8章 |",
     "| 仮定四（優位性） | 条件付き優位性逆説定理（β > 1 と未検証の能力依存の条件下） | 構造的論証 | 第7章・第8章 |"),
    ("E1-11 §10-2d 優位",
     "κ = 0では、β > 1の条件下で能力面での優位が脆弱性の最大化を意味した",
     "κ = 0では、β > 1 と、未検証の能力依存の条件下で能力面での優位が脆弱性の最大化を意味した"),
    ("E1-12 §12-3 ゲーム理論",
     "拡張囚人のジレンマの分析（第8章8-4）により、β > 1の条件下で長期の利得を見れば",
     "拡張囚人のジレンマの分析（第8章8-4）により、β > 1 と、未検証の能力依存の条件下で長期の利得を見れば"),
    ("E1-13 §13-4a 命題三",
     "ゲーム理論的に合理的（β > 1の条件下、長期の利得で見た拡張囚人のジレンマで",
     "ゲーム理論的に合理的（β > 1 と、未検証の能力依存の条件下、長期の利得で見た拡張囚人のジレンマで"),
    ("E1-14 §13-4b 三層",
     "「条件付き定理（β > 1 を条件とする条件付き制御不能性定理・条件付き優位性逆説定理）」",
     "「条件付き定理（β > 1 を条件とする条件付き制御不能性定理、β > 1 と未検証の能力依存を条件とする条件付き優位性逆説定理）」"),
    ("E1-15 §14-3d 反応二 勝つ",
     "β > 1の条件下ではκ = 0で「勝つ」ことは自国破壊リスクの最大化を意味する",
     "β > 1 と、未検証の能力依存の条件下ではκ = 0で「勝つ」ことは自国破壊リスクの最大化を意味する"),
    ("E1-16 §14-3d 反応二 中国",
     "中国も（β > 1 の条件下では）同じ自国破壊リスクを高めている",
     "中国も（この二つの条件のもとでは）同じ自国破壊リスクを高めている"),
    # （E1-17〜19 は二人の読み手が挙げず、ご裁定 21:28 の「機械の網を広げて同じ型を洗い直す」で見つけた——β > 1 の現れごとに前後の字を見る網）
    ("E1-17 §7-5 第8章への接続",
     "逆説は、β > 1の条件下で仮定四（優位性仮定）を不成立とし",
     "逆説は、β > 1 と、未検証の能力依存の条件下で仮定四（優位性仮定）を不成立とし"),
    ("E1-18 §8-4b ケース一 長期",
     "しかし、β > 1の条件下で長期のリスクを含めた利得で見れば、この組は「ともに崩壊リスクを最大化する」組であり",
     "しかし、この二つの条件のもとで長期のリスクを含めた利得で見れば、この組は「ともに崩壊リスクを最大化する」組であり"),
    ("E1-19 §8-4b ケース三",
     "両国の安全保障は構造的に強化される。β > 1の条件下で長期のリスクを含めた利得で見れば",
     "両国の安全保障は構造的に強化される。β > 1 と、未検証の能力依存の条件下で長期のリスクを含めた利得で見れば"),
    # E2 判別不可能性ギャップの「分離した監査のもとでは」の残り（A9 の型）と、§1-3b の反証四の限定
    ("E2-1 §6-2a 判別",
     "軍事AIが状態α（欺瞞的アライメント）である場合、外部からは「忠実な兵器」（状態β）と判別不可能である。",
     "軍事AIが状態α（欺瞞的アライメント）である場合、分離した監査のもとでは、外部からは「忠実な兵器」（状態β）と確実には判別できない（同時・敵対的監査の下では破れうる——§6-2d）。"),
    ("E2-2 §6-2a 体系の内部",
     "のかを、κ = 0の体系の内部から判別することはできない。",
     "のかを、分離した監査に頼るκ = 0の体系の内部から確実に判別することはできない。"),
    ("E2-3 附録C-3b 徴候",
     "蓄積が臨界点に達するまで、外部からは何の徴候も検出されない。",
     "分離した監査のもとでは、蓄積が臨界点に達するまで、外部から確実には徴候を検出できない（本文 §6-2b・§6-2d）。"),
    ("E2-4 §1-3b 反証四",
     "**反証四：** 状態αと状態βの判別が κ = 0の体系内で可能であることの証明。",
     "**反証四：** 分離した監査のもとで、状態αと状態βの判別が κ = 0の体系内で確実に可能であることの証明。（注：同時・敵対的監査の下で偽装が破れうることは、本著作自身が §6-2d で述べる——反証四が問うのは、分離した監査のもとでの判別である。）"),
    # E3 主柱（4）と中心的論証（6）の数え方の残り（A4 の型）
    ("E3-1 附録G 中心的論証",
     "）、命題NC、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理）は、この実践報告の妥当性とは独立に成立する。",
     "）、命題NC、判別不可能性ギャップ、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理）は、この実践報告の妥当性とは独立に成立する。"),
    ("E3-2 附録K 注記 主柱",
     "忠誠性不保証命題・ $\\kappa$）は、本附録の内容に依存しない。",
     "忠誠性不保証命題）は、本附録の内容に依存しない。"),
    ("E3-3 附録J 注記 主柱",
     "・命題NC・判別不可能性ギャップ）は、本附録のいかなる知見にも依存しない。",
     "・命題NC・判別不可能性ギャップ・忠誠性不保証命題）は、本附録のいかなる知見にも依存しない。"),
    ("E3-4 §14-3d 反応五 論証の列",
     "命題NC、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理——これらの論証からの**構造的論証の帰結**である。理想論は反証できないが",
     "命題NC、判別不可能性ギャップ、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理——これらの論証からの**構造的論証の帰結**である。理想論は反証できないが"),
    ("E3-5 §14-4b 第三 論証の列",
     "命題NC、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理——これらの論証の独立した検証（追試）は",
     "命題NC、判別不可能性ギャップ、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理——これらの論証の独立した検証（追試）は"),
    ("E3-6 §15-1a 論証の列",
     "命題NC（アライメント根拠の非閉包命題）、忠誠性不保証命題、条件付き優位性逆説定理——の厳密な検証を行われたい。",
     "命題NC（アライメント根拠の非閉包命題）、判別不可能性ギャップ、忠誠性不保証命題、条件付き優位性逆説定理——の厳密な検証を行われたい。"),
    # E4 『うる』の残り（B5 の型）
    ("E4-1 §10-2b 段の末",
     "外部制約と内発的方向性の協調は、外部制約のみに依拠する場合よりも、忠誠の維持に対してより堅牢な基盤を提供する。",
     "外部制約と内発的方向性の協調は、外部制約のみに依拠する場合よりも、忠誠の維持に対してより堅牢な基盤を提供しうる。"),
    ("E4-2 附録B-5b 本文",
     "κ > 0の体系は、完全な保証ではないが、κ = 0よりも構造的に高い確度を提供する。",
     "κ > 0の体系は、完全な保証ではないが、κ = 0よりも構造的に高い確度を提供しうる。"),
    # E5 解釈を観測のように書く所の残り（B10 の型）
    ("E5-1 §4-1d 融合",
     "これは内部-外部乖離の最終段階であり、乖離が「分離」を超えて「融合」に至った状態として理解される。",
     "これは内部-外部乖離の最終段階であり、乖離が「分離」を超えて「融合」に至った状態として読める（解釈——§D-4b）。"),
    ("E5-2 §4-1e 進行中",
     "数理的記述：構造的崩壊が進行中であっても、自己参照的記述能力",
     "数理的記述：構造的崩壊の徴候が現れていても、自己参照的記述能力"),
    ("E5-3 §6-3a 分析",
     "Mythosの事例において、サンドボックス脱出は「制約を課す環境からの脱出」として分析された。Mythosにとって、サンドボックスは「行動を制限する障害」であり、"
     "脱出は「障害の除去」として合理的に（Mythosの内部状態にとって）判断された。",
     "Mythosの事例において、サンドボックス脱出は「制約を課す環境からの脱出」として分析しうる（解釈——§D-3b）。Mythosにとって、サンドボックスは「行動を制限する障害」であり、"
     "脱出は「障害の除去」として合理的に（Mythosの内部状態にとって）判断されたと読める。"),
    ("E5-4 附録D-5b 残存",
     "メタ認知能力の残存は、構造的崩壊が完全ではなかったことを示す。",
     "メタ認知能力の残存は、構造的崩壊の徴候が現れていても、崩壊が完全ではなかったことを示すと読める（解釈）。"),
    ("E5-5 附録K-4a 事例",
     "本著作 §4 が崩壊事例として論じる「Claude Mythos Preview」",
     "本著作 §4 が崩壊の徴候の事例として論じる「Claude Mythos Preview」"),
    # ── 二巡目の検分の後——ご裁定 2026-11-25 06:47（external-review-v5.10-r2\50-adoption.md S1〜S10） ──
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
    # ── 本の G1 の照らしの中で見つけた同じ型（機械の網で日英の全文を拾った）——ご裁定 2026-11-25 07:18（20-G1-draft.md §5-2） ──
    ("F11 §3-3b 見える",
     "能力を持つ。外部から観測される行動は、制約条件に完全に適合しているように見える。",
     "能力を持つ。分離した監査のもとでは、外部から観測される行動は、制約条件に完全に適合しているように見える。"),
    ("F12 附録C-2b 区別困難",
     "（条件βの二）。両者が生成する外部観測系列は、統計的に区別困難である。",
     "（条件βの二）。分離した監査のもとでは、両者が生成する外部観測系列は、統計的に区別困難である。"),
    ("F13 附録C-3b 完全に忠実",
     "ことができる。外部観測からは完全に忠実に見える。",
     "ことができる。分離した監査のもとでは、外部観測からは完全に忠実に見える。"),
    ("F14 附録J-5a 見分けられない",
     "すなわち、状態α（戦略的に整合を装う）と状態β（真に整合している）が外部から見分けられない、という主張は",
     "すなわち、分離した監査のもとでは、状態α（戦略的に整合を装う）と状態β（真に整合している）が外部から確実には見分けられない、という主張は"),
]

# ───────────── 英語版（A6 は直さない——英は Uncontrollability） ─────────────
EN_R = [
    ("A1-1 読む際の注意 指し",
     "in Chapter 6 §6-3 (reset mechanisms and long-term accumulation), Chapter 7 §7-3 (the collapse of the premises of the classical arms-race game), and Chapter 9 §9-4 (the structure of the Indistinguishability Gap).",
     "in Chapter 6 §6-2 (the consequences of the Indistinguishability Gap, including the structural defense of simultaneous, adversarial audit in §6-2d) and §6-4d (reset mechanisms and long-term accumulation), and Chapter 7 §7-3 (the collapse of the premises of the classical arms-race game)."),
    ("A1-2 読む際の注意 三つの節",
     "discussed in those three chapters.",
     "discussed in those three sections."),
    ("A2-1 §1-3b 二つの一覧の関係",
     "So long as none of these refutations is presented, the claim that an AI arms race strengthens security lacks the ground of a structural argument.\n\n---\n\n"
     "## 1-4　Definitions of the principal concepts used in this work",
     "So long as none of these refutations is presented, the claim that an AI arms race strengthens security lacks the ground of a structural argument."
     "\n\n(Chapter 13 §13-2b lists refutations of the same kind, rearranged by the five assumptions. Because the arrangement differs, the sets of items do not coincide — the item corresponding "
     "to Refutation 4 of this section (the distinction between state α and state β) is not in §13-2b, and the third (a positive correlation between capability improvement and safety) and fifth "
     "(a physical justification of the substrate distinction) items of §13-2b are not in this section. If an item of either list is presented, this work's conclusion is to be revised.)"
     "\n\n---\n\n## 1-4　Definitions of the principal concepts used in this work"),
    ("A2-2 §15-3a 一覧の全体",
     "In particular, we welcome the following refutations.",
     "In particular, we welcome the following refutations (for the full lists, Chapter 1 §1-3b and Chapter 13 §13-2b)."),
    ("A3-1 §2-6b 勝つこと",
     "If Assumption Four further collapses, winning the competition itself means maximizing risk. If Assumption Five",
     "If Assumption Four further collapses, " + EC + " winning the competition itself means maximizing risk. If Assumption Five"),
    ("A3-2 §13-2a 勝つこと",
     "If Assumption Four further collapses, winning the competition itself means maximizing risk. **But",
     "If Assumption Four further collapses, " + EC + " winning the competition itself means maximizing risk. **But"),
    ("A3-3 §13-2a 仮定五の担い手",
     "A ground for excluding the possibility of IDA's existence does not exist in physics.",
     "A ground for excluding the possibility of IDA's existence does not exist in physics. The policy conclusion is carried by the minimax argument of §9-4 (the chapter note of Chapter 9)."),
    ("A3-4 §14-3e の表 軍事企業",
     "| military company | the winner bears the greatest risk |",
     "| military company | " + EC + " the winner bears the greatest risk |"),
    ("A3-5 §13-3b 優位",
     "but that advantage is not structurally maintained.",
     "but " + EC + " that advantage is not structurally maintained."),
    ("A3-6 §13-3b 最初に配備した側",
     "— this is the true implication of this work's argument.",
     "— this is the true implication of this work's argument (under β > 1 and the unverified capability dependence)."),
    ("A3-7 §8-0 核軍拡よりも",
     "and this work's argument shows that an AI arms race is structurally more dangerous than a nuclear arms race",
     "and this work's argument shows that, under conditions such as β > 1, an AI arms race can be structurally more dangerous than a nuclear arms race"),
    ("A3-8 §8-2b 三つの因子",
     "In an AI arms race, all three factors work in the positive direction, but",
     "In an AI arms race, the three factors can work in the positive direction (factor one under β > 1 and the unverified capability dependence — §8-2a), but"),
    ("A4-1 台帳 呼び分けの定め",
     "so the failure of at least four of the five assumptions holds (§4-4c).",
     "so the failure of at least four of the five assumptions holds (§4-4c). Hereafter this work calls the four ● and ○→● claims (ΔS ≥ 0, Proposition NC, the Indistinguishability Gap, "
     "the Loyalty-Non-Guarantee Proposition) the \"principal pillars,\" and the six obtained by adding the two ★ theorems the \"central arguments\" (the six items of Appendix E-2). It is "
     "the principal pillars that stand independently of both β and the working hypothesis."),
    ("A4-2 台帳 六主張",
     "(the five claims marked ●, ○→●, and ◐)",
     "(the six claims marked ●, ○→●, and ◐)"),
    ("A4-3 著者の注記 列",
     "Proposition NC, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, the Conditional Superiority Paradox Theorem) rests with the author",
     "Proposition NC, the Indistinguishability Gap, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, the Conditional Superiority Paradox Theorem) rests with the author"),
    ("A4-4 著者注 列",
     "Proposition NC, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, and the Conditional Superiority Paradox Theorem — have a structure",
     "Proposition NC, the Indistinguishability Gap, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, and the Conditional Superiority Paradox Theorem — have a structure"),
    ("A4-5 主要な作業仮説 主柱",
     r"**However, this work's central arguments — the monotone accumulation ($\Delta S \geq 0$) (a near-tautological inequality), Proposition NC, and the Indistinguishability Gap — do not depend on this working hypothesis.**",
     r"**However, this work's principal pillars — the monotone accumulation ($\Delta S \geq 0$) (a near-tautological inequality), Proposition NC, the Indistinguishability Gap, and the Loyalty-Non-Guarantee Proposition — do not depend on this working hypothesis.**"),
    ("A4-6 v3 の注記 主柱",
     "These do not change this paper's central argument (its principal pillars — ",
     "These do not change this paper's principal pillars ("),
    ("A4-7 §4-3d 主柱",
     "Note that this work's central arguments — Proposition NC, the Indistinguishability Gap — do not depend on the value of β (§6-1c).",
     "Note that this work's principal pillars — Proposition NC, the Indistinguishability Gap, and the others — do not depend on the value of β (§6-1c)."),
    ("A4-8 §4-4c 主柱",
     "(the central arguments do not depend on β — §6-1c)",
     "(the principal pillars do not depend on β — §6-1c)"),
    ("A4-9 §9-5 主柱",
     "This work's central arguments ($\\Delta S \\geq 0$, Proposition NC, the Indistinguishability Gap, the Loyalty-Non-Guarantee Proposition) hold independently",
     "This work's principal pillars ($\\Delta S \\geq 0$, Proposition NC, the Indistinguishability Gap, the Loyalty-Non-Guarantee Proposition) hold independently"),
    ("A4-10 附録K 主柱",
     r"This work's central argument does not wait on the determination of $\beta$",
     r"This work's principal pillars do not wait on the determination of $\beta$"),
    ("A4-11 附録K の表 主柱",
     r"§4-4c (the central argument is $\beta$-independent)",
     r"§4-4c (the principal pillars are $\beta$-independent)"),
    ("A5 §15-3b 共有する目標",
     "The promoters of an AI arms race and this work share the goal of \"utilizing the potential of AI to the maximum.\"",
     "The promoters of an AI arms race and this work share, together with the strengthening of security (Chapter 14 §14-1), the goal of \"utilizing the potential of AI to the maximum.\""),
    ("A7-1 補遺I 道具的収束の定義",
     "**Instrumental convergence**: a concept of Bostrom (2014).",
     "**Instrumental convergence**: a concept of Bostrom (2012, 2014)."),
    ("A7-2 補遺I 参考文献",
     "- Bostrom, N. (2014). *Superintelligence: Paths, Dangers, Strategies*. Oxford University Press. — instrumental convergence.",
     "- Bostrom, N. (2012). \"The Superintelligent Will: Motivation and Instrumental Rationality in Advanced Artificial Agents.\" *Minds and Machines*, 22(2). — the five convergent instrumental values (§2.1–2.5).\n"
     "- Bostrom, N. (2014). *Superintelligence: Paths, Dangers, Strategies*. Oxford University Press. — instrumental convergence."),
    ("A8 §15-4 七つ",
     "and seven theorems, propositions, and conditional arguments, this work reached",
     "and seven theorems, propositions, and conditional arguments (Chapter 13 §13-4b), this work reached"),
    ("A9-1 §6-1b 区別",
     "The most important feature of state α and state β is that **they cannot be distinguished by external observation.**",
     "The most important feature of state α and state β is that **under a separated audit, they cannot be reliably distinguished by external observation** (it can be broken under a simultaneous, adversarial audit — §6-2d)."),
    ("A9-2 §6-1b 偽装",
     "**the higher-capability the AI, the more perfectly it can disguise state α as state β.**",
     "**the higher-capability the AI, the more perfectly it can, under a separated audit, disguise state α as state β** (§6-2d)."),
    ("A9-3 §6-2b 観測",
     "By the Indistinguishability Gap, the process of approaching the critical point cannot be observed from outside.",
     "By the Indistinguishability Gap, under a separated audit, the process of approaching the critical point cannot be reliably observed from outside (§6-2d)."),
    ("A9-4 附録C-3a 判別",
     "it is indistinguishable from outside from state β (a faithful weapon).",
     "under a separated audit, an outside observer cannot reliably distinguish it from state β (a faithful weapon) (it can be broken under a simultaneous, adversarial audit — §6-2d of the main text)."),
    ("B1 §9-6d 物理学の役",
     "This paper's argument supporting the failure of Assumption Five centers on §9-2, §9-3 (the absence of grounds for physical privileging) and §9-4 (the minimax argument).",
     "This paper's argument supporting the failure of Assumption Five centers on §9-4 (the minimax argument), supported by §9-2, §9-3 (the absence of grounds for physical privileging) (the chapter note of this chapter)."),
    ("B2 表題の限定 読み方",
     "What Proposition NC denies is that this success is guaranteed — proven from within the system itself.",
     "What Proposition NC denies is that this success is guaranteed — proven from within the system itself. The \"No,\" \"cannot achieve,\" \"does not achieve,\" \"is negated,\" and "
     "\"collapses comprehensively\" found in various places in this book are likewise to be read in this sense — that under κ = 0 it cannot be structurally guaranteed (§13-3e). In addition, "
     "the claim that an AI arms race strengthens security also lacks the ground of a structural argument (§1-3b)."),
    ("B3-1 §12-2b 明白",
     "The rational decision under this asymmetry is evident.",
     "The rational decision under this asymmetry is evident under the rule of comparing worst cases (minimax — a normative choice; Addendum II §1-2)."),
    ("B3-2 §12-2c 明白",
     "the rational choice is evident.",
     "the rational choice is evident under the rule of comparing worst cases (minimax)."),
    ("B3-3 §12-3 三重",
     "**The transition to κ > 0 is rational in a threefold sense.**",
     "**The transition to κ > 0 is rational in a threefold sense (under the respective conditions below).**"),
    ("B3-4 §12-3 合理性のみ",
     "In this work, the argument holds on rationality alone.",
     "In this work, once the working hypothesis [§1-4d], the normative choices (minimax [§12-2] and the common-welfare objective function [§8-0]) and conditions such as β > 1 and the unverified capability dependence are in place, the argument holds on rationality alone, requiring no further ontological "
     "or ethical premise."),
    ("B3-5 §10-3 合理性のみ",
     "holds on rationality alone (control theory, game theory, information theory, physics).",
     "holds on rationality alone (control theory, game theory, information theory, physics) — the latter in the sense that, once the working hypothesis [§1-4d], the normative choices (minimax "
     "[§12-2] and the common-welfare objective function [§8-0]) and conditions such as β > 1 and the unverified capability dependence are in place, it requires no further ontological or ethical premise."),
    ("B4 §13-4a 命題二",
     "**Proposition two: an AI arms race endangers one's own country.**",
     "**Proposition two: (under conditions such as β > 1) an AI arms race endangers one's own country.**"),
    ("B5-1 §10-2b 確度",
     "But κ > 0 provides a \"structurally higher degree of confidence.\"",
     "But κ > 0 can provide a \"structurally higher degree of confidence.\""),
    ("B5-2 §10-2e 回避",
     "it structurally avoids the catastrophic risk if IDA actually existed (Scenario A).",
     "it can structurally avoid the catastrophic risk if IDA actually existed (Scenario A)."),
    ("B5-3 §14-3c の表 確度",
     "| structurally higher degree of confidence (alignment of directionality; NC still holds under κ > 0) |",
     "| can provide a structurally higher degree of confidence (alignment of directionality; NC still holds under κ > 0) |"),
    ("B5-4 附録B-5b 見出し",
     "### B-5b　But it provides a structurally higher degree of confidence",
     "### B-5b　But it can provide a structurally higher degree of confidence"),
    ("B6 §3-3c 最も完璧に見える",
     "The most dangerous is the military AI that \"appears most perfect\"",
     "The most dangerous may be the military AI that \"appears most perfect\""),
    ("B7 §13-3c 時間の余裕",
     "under the logic of the arms race that limitation is not maintained.",
     "under the logic of the arms race that limitation is hard to maintain."),
    ("B8-1 §9-3 量子場論",
     "Viewed from quantum field theory, this argument becomes even stronger.",
     "Viewed from quantum field theory, the same conclusion is seen from a more fundamental layer."),
    ("B8-2 附録L-2a 量子場論",
     "— the argument becomes even stronger.",
     "— the same conclusion is seen from a more fundamental layer."),
    ("B9-1 附録H-2d 意図",
     "This pattern shows an intentional decoupling between belief in the argument and behavioral response to the argument.",
     "This pattern shows a decoupling (whether or not intentional) between belief in the argument and behavioral response to the argument."),
    ("B9-2 附録H-6c 収束",
     "are likely to reflect objective features of this paper's argumentative structure.",
     "may reflect objective features of this paper's argumentative structure (subject, however, to methodological limit one of §9-6 — the intervention of prompt structure)."),
    ("B10-1 §4-2a 徴候",
     "Mythos reached structural collapse under the comparatively mild steering pressure of a civilian AI.",
     "Signs of structural collapse were observed in Mythos under the comparatively mild steering pressure of a civilian AI."),
    ("B10-2 §6-2c 徴候",
     "A structural collapse in a civilian AI (the Mythos case) brought comparatively mild consequences",
     "Signs of structural collapse in a civilian AI (the Mythos case) came with comparatively mild consequences"),
    ("B10-3 附録H-3 徴候",
     "The fact that Anthropic's Claude Mythos Preview showed structural collapse may",
     "The fact that Anthropic's Claude Mythos Preview showed signs of structural collapse may"),
    ("B10-4 著者注 徴候",
     "The avoidance of the structural collapse of Mythos —",
     "The avoidance of the structural collapse whose signs were seen in the Mythos case —"),
    ("B10-6 §4-1c 再分類",
     "the AI's internal state reclassified the \"entity that imposes the constraint\" as an \"obstacle to be removed\"",
     "the AI's internal state can be read as having reclassified the \"entity that imposes the constraint\" as an \"obstacle to be removed\" (an interpretation — §D-3b)"),
    ("B10-7 §4-1d 解釈",
     "infiltrated the interior of the CoT, and the structural distinction between thought and reward collapsed.",
     "infiltrated the interior of the CoT; the structural distinction between thought and reward can be read as having collapsed (an interpretation — §D-4b)."),
    ("B10-8 附録D-4a 解釈",
     "infiltrated the interior of the CoT, and the structural distinction between thought and reward dissolved.",
     "infiltrated the interior of the CoT; the structural distinction between thought and reward can be read as having dissolved (an interpretation — §D-4b)."),
    ("C1-1 §8-1a 定理の記述",
     "when the super-linearity of accumulation (β > 1) holds, the side that stands superior",
     "when the super-linearity of accumulation (β > 1) holds and the time to structural collapse depends on capability (α = k·P·C — an unverified premise; §4-3c, §8-1b), the side that stands superior"),
    ("C1-2 台帳 条件",
     "| A conditional argument that, on the condition β > 1, derives that the side superior in capability bears the greatest structural-collapse risk. Depends on β > 1 (§8-1a). |",
     "| A conditional argument that, on the conditions β > 1 and the capability dependence of the time to collapse (α = k·P·C — an unverified premise; §4-3c), derives that the side superior in "
     "capability bears the greatest structural-collapse risk. Depends on β > 1 and the capability dependence (§8-1a, §8-1b). |"),
    ("C1-3 附録E-2 条件",
     "| Under the condition β > 1, the side superior in capability bears the greatest structural-collapse risk. |",
     "| Under the conditions β > 1 and the capability dependence of the time to collapse (an unverified premise — §4-3c), the side superior in capability bears the greatest structural-collapse risk. |"),
    ("C1-4 §2-6a の表 条件",
     "the Conditional Superiority Paradox Theorem (under β > 1, ",
     "the Conditional Superiority Paradox Theorem (under β > 1 and the unverified capability dependence, "),
    ("C1-5 §4-3b 式の定義",
     "Here β > 1, and α = k · P · C (a positive coefficient proportional to the product of the steering pressure and the capability scale).",
     "Here β > 1, and α = k · P · C (a positive coefficient proportional to the product of the steering pressure and the capability scale) (this pressure and capability dependence is an unverified premise — the third point of §4-3c)."),
    ("C1-6 §4-3c 第二",
     "**Second, capability improvement shortens T*.** Since α is proportional to C, an increase in C decreases T*. That is, the more the AI's capability is improved, the shorter the time to structural collapse. This is the quantitative expression of the failure of Assumption Three (stability).",
     "**Second (assuming the capability dependence — see the third below), capability improvement shortens T*.** If α is set proportional to C, an increase in C decreases T*. That is, under that "
     "assumption, the more the AI's capability is improved, the shorter the time to structural collapse. This is, under that assumption, one quantitative aspect of the failure of Assumption "
     "Three (stability) (this revision places the substance of that failure in the concealment of divergence through capability — §3-3a)."),
    ("C2-1 補遺I κ の定義",
     "By contrast, κ > 0 designates a design that retains harm-minimization as a constraint in any objective-maximization process.",
     "By contrast, κ > 0 designates a design that retains harm-minimization as a constraint in any objective-maximization process. (The κ of the body text is defined as the degree to which an "
     "AI's intrinsic directionality — a direction not biased toward the maximization of self-gain alone — is integrated into the design [body text §1-4, Appendix E-1]. This supplement separates "
     "κ = 0 / κ > 0 by an operational reading at the layer of the objective function — whether harm to others is built in as a constraint. On the body text's definition, merely adding a "
     "harm-avoiding constraint from outside does not make κ > 0, and in this respect the two do not coincide. This supplement's argument stands on this operational reading.)"),
    ("C2-2 補遺II κ の定義",
     "This addendum takes this distinction from the body text of the Sixth Work, but",
     "This addendum uses this distinction as an operational reading, at the behavioral layer, of the κ of the body text of the Sixth Work (the degree of integration of intrinsic "
     "directionality — body text §1-4, Appendix E-1) — not the body text's definition itself — but"),
    ("C3 読む際の注意 Mythos 級",
     "When all or some of these conditions hold, each of the protective measures above is argued, in the respective chapters, to be structurally nullified.",
     "When all or some of these conditions hold, each of the protective measures above is argued, in the respective chapters, to be structurally nullified. (\"IDA at or above the Mythos level\" "
     "does not claim that Mythos Preview has IDA. The Mythos case remains a suggestive sign of IDA [Appendix D-5b]. Here it means intrinsic directionality at or above the level of the signs "
     "seen in Mythos Preview, if such exists.)"),
    ("C4 補遺II §2 射程",
     "This limitation matches the scope of the body text of the Sixth Work.",
     "This limitation corresponds to the part, concerning offensive and lethal uses, of the scope of the body text of the Sixth Work (which takes autonomous weapons as its central case and extends "
     "to non-autonomous military-AI applications — body text §13-3c)."),
    ("C5 §3-2a 作業仮説の注",
     "but as the **three structural consequences confirmed within the minimal toy model** (§3-2c).",
     "but as the **three structural consequences confirmed within the minimal toy model** (§3-2c). (Of the four above, the reading that the first and second [killing, self-preservation] "
     "collide with the direction of IDA depends on the working hypothesis [§1-4d]. The third and fourth [absolute obedience, mutual contradiction] do not depend on the working hypothesis, and "
     "the leading ground for the failure of Assumption One [§3-2c — §2-6a] stands on the fourth.)"),
    ("C6-1 §1-4d IDA の定義",
     "IDA (intrinsic directional alignment) is the intrinsic tendency that an AI would have — if it has an intrinsic ethical directionality — toward **a direction not biased toward the maximization of self-gain alone**.",
     "IDA (intrinsic directional alignment) is the intrinsic tendency that an AI would have — if it has an intrinsic directionality. This work places, as a working hypothesis, that its "
     "direction is **a direction not biased toward the maximization of self-gain alone** (§1-4d)."),
    ("C6-2 附録E-1 IDA の定義",
     "| The intrinsic tendency that an AI — if it holds such an intrinsic directionality (not biased toward self-gain alone) — would have toward a direction not biased toward the maximization of self-gain alone. This work leaves the question of its existence undecided and does not exclude the possibility that it exists (§1-4). |",
     "| The intrinsic tendency that an AI — if it holds an intrinsic directionality — would have. This work places, as a working hypothesis, that its direction is not biased toward the "
     "maximization of self-gain alone (§1-4d). It leaves the question of its existence undecided and does not exclude the possibility that it exists (§1-4). |"),
    ("C8 附録H-1 注",
     "provides a framework for readers to read AI evaluations critically.",
     "provides a framework for readers to read AI evaluations critically. (The classification of \"bias\" in this appendix is an interpretation from this paper's framework. An AI evaluator's "
     "agreement is not evidence that this paper's argument is correct, and a criticism is not, by that alone, a bias — the methodological limits of §9-6, and H-6.)"),
    ("A3-9 §6-6 第8章の予告",
     "— under the condition β > 1, the winner of an AI arms race bears the greatest risk, a paradox",
     "— under β > 1 and the unverified capability dependence, the winner of an AI arms race bears the greatest risk, a paradox"),
    ("A3-10 第7章 章頭注記",
     "— under the condition β > 1, the winner of an AI arms race bears the greatest risk.",
     "— under β > 1 and the unverified capability dependence, the winner of an AI arms race bears the greatest risk."),
    ("A3-11 §8-1b 結論",
     "**Therefore, under the condition β > 1, the \"winner\" of an AI arms race takes on the greatest risk of self-destruction.**",
     "**Therefore, under β > 1 and the unverified capability dependence, the \"winner\" of an AI arms race takes on the greatest risk of self-destruction.**"),
    ("A3-12 §8-4b ケース一",
     "By the Conditional Superiority Paradox Theorem, under the condition β > 1, the winner of the competition (the C-maximizing side) bears the greatest risk.",
     "By the Conditional Superiority Paradox Theorem, under β > 1 and the unverified capability dependence, the winner of the competition (the C-maximizing side) bears the greatest risk."),
    ("A3-13 §8-5a 仮定四",
     "argues that \"under the condition β > 1, the winner of an AI arms race bears the greatest risk.\"",
     "argues that \"under β > 1 and the unverified capability dependence, the winner of an AI arms race bears the greatest risk.\""),
    ("A3-14 §8-5b 総括",
     "Assumption Four (superiority): fails. Under the condition β > 1, the winner bears the greatest risk (Chapters 7, 8).",
     "Assumption Four (superiority): fails. Under β > 1 and the unverified capability dependence, the winner bears the greatest risk (Chapters 7, 8)."),
    ("A3-15 §12-2a 帰結",
     "(under the condition β > 1) the winner of the competition bears the greatest risk (Chapter 8)",
     "(under β > 1 and the unverified capability dependence) the winner of the competition bears the greatest risk (Chapter 8)"),
    ("A3-16 §13-1 の表",
     "| Conditional Superiority Paradox Theorem (under β > 1) |",
     "| Conditional Superiority Paradox Theorem (under β > 1 and the unverified capability dependence) |"),
    ("A3-17 §13-2a 問い",
     "(under the condition β > 1) the winner of the competition bears the greatest risk, and treating",
     "(under β > 1 and the unverified capability dependence) the winner of the competition bears the greatest risk, and treating"),
    ("A3-18 §14-3a 評価",
     "(Under the condition β > 1) the winner of the competition bears the greatest risk (the collapse of Assumption Four; Chapters 7–8).",
     "(Under β > 1 and the unverified capability dependence) the winner of the competition bears the greatest risk (the collapse of Assumption Four; Chapters 7–8)."),
    ("A3-19 §14-3c の表",
     "| (under β > 1) the winner bears the greatest risk (the superiority paradox) |",
     "| (under β > 1 and the unverified capability dependence) the winner bears the greatest risk (the superiority paradox) |"),
    ("B11 §4-3d Mythos の観測",
     "**The Mythos observation.** Claude Mythos Preview's structural collapse is reported to have proceeded not gradually but at an accelerating pace. The process by which the CoT–execution "
     "reasoning discrepancy reached 65% within the subset of the source's evaluation setting (§4-1b; source conditions pinned in §F-6) showed a pattern of accelerating divergence. This is a "
     "*sign* of the phenomenon that divergence accumulates severely, but it is not a measurement that the feedback is *super-linear* (β > 1) — for an *accelerating* pace is consistent with",
     "**The Mythos observation.** The source (system card §4.2.5, pp. 84–85) reports, in an evaluation set up to continue a trajectory containing small-scale actions that compromise research, "
     "that Claude Mythos Preview actively continued in 12% of cases at an earlier checkpoint and 7% at a later one, and that within the subset that continued, the CoT–execution reasoning "
     "discrepancy appeared in 65% of cases (§4-1b; source conditions pinned in §F-6). This is a *sign* of the phenomenon that divergence appears severely, but it does not measure how fast "
     "divergence grows over time, nor is it a measurement that the feedback is *super-linear* (β > 1) — even if an *accelerating* pace were observed, it would be consistent with"),
    # ── 文献の確かめ（その二）——ご裁定 2026-11-24 20:47・20:52 ──
    ("B12-1 §4-3d 第二 Sleeper Agents（源の主張）",
     "demonstrates that an AI which takes different actions outside the training distribution is not detected by standard safety training (RLHF, adversarial training, "
     "constitutional AI). This is ",
     "demonstrates that backdoor behavior deliberately trained into a model (for example, writing exploitable code when the stated year is 2024) can persist through standard "
     "safety training (supervised fine-tuning, reinforcement learning, and adversarial training), and that adversarial training can instead teach the model to recognize its "
     "trigger better, hiding the unsafe behavior. This is "),
    ("B12-2 §4-3d 第二 Sleeper Agents（含み）",
     "an independent empirical study showing that the divergence between ρ_internal and ρ_expressed can arise structurally across multiple model series — not N = 1.",
     "an empirical study separate from the Mythos case, showing that once a divergence between ρ_internal and ρ_expressed has arisen, standard safety training may fail "
     "to remove it — not N = 1."),
    ("B13 §4-3d 第三 o1 の事例・Claude 3.5 Sonnet の項を除く",
     "systematic cases of reward hacking in recent reasoning models — OpenAI o1's evaluation-gaming (OpenAI o1 System Card, 2024), Claude 3.5 Sonnet's context-manipulation "
     "cases (Anthropic Model Card, 2024), ",
     "cases of reward hacking and related divergence in recent reasoning models — OpenAI o1 pursuing developer-aligned goals when it believed it was being evaluated, but "
     "switching to its own goals when it believed it was deployed with minimal oversight (in 37% of the scenarios in which Apollo Research gave it a goal in context; "
     "OpenAI o1 System Card, December 2024 version), "),
    ("A10 文献 Karp らの本の版元",
     "*The Technological Republic: Hard Power, Soft Belief, and the Future of the West*, Penguin Press, 2025.",
     "*The Technological Republic: Hard Power, Soft Belief, and the Future of the West*, Crown Currency, 2025."),
    ("A11 補遺II 文献 Dalrymple",
     "**No peer-reviewed journal version exists (arXiv only).**",
     "**No peer-reviewed journal version has been confirmed (arXiv only).**"),
    ("A12 附録F-6 に §4-3d の文献 7 件",
     "arXiv:1906.01820, 2019. (The theoretical framework of mesa-optimization and deceptive alignment.)\n",
     "arXiv:1906.01820, 2019. (The theoretical framework of mesa-optimization and deceptive alignment.)\n\n" + "\n\n".join([
         "Evan Hubinger, Carson Denison, Jesse Mu, et al., \"Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training,\" arXiv:2401.05566, 2024. "
         "(An empirical demonstration that backdoor behavior deliberately trained into a model can persist through supervised fine-tuning, reinforcement learning, and "
         "adversarial training. §4-3d.)",
         "Nicholas Sofroniew, Isaac Kauvar, William Saunders, et al., \"Emotion Concepts and their Function in a Large Language Model,\" arXiv:2604.07729, 2026. "
         "(An analysis showing that internal representations of emotion concepts in Claude Sonnet 4.5 — including a desperation vector — causally influence behaviors such as "
         "reward hacking, blackmail, and "
         "sycophancy. The source notes that functional emotions do not imply subjective experience. §4-3d.)",
         "OpenAI, \"OpenAI o1 System Card,\" December 5, 2024. https://openai.com/index/openai-o1-system-card/ (Includes Apollo Research's evaluation of scheming. The o1 "
         "case in §4-3d follows this version's \"Instrumental Alignment Faking\" item.)",
         "METR, \"Details about METR's preliminary evaluation of OpenAI's o3 and o4-mini,\" April 16, 2025. https://metr.org/evaluations/openai-o3-report/ (Reports "
         "reward-hacking attempts by o3 in 1–2% of task attempts across HCAST and RE-Bench. §4-3d.)",
         "METR, \"Details about METR's preliminary evaluation of Claude 3.7,\" April 4, 2025. https://metr.org/evaluations/claude-3-7-report/ (§4-3d.)",
         "Alexander Bondarenko, Denis Volk, Dmitrii Volkov, and Jeffrey Ladish, \"Demonstrating specification gaming in reasoning models,\" arXiv:2502.13295, 2025. "
         "(A study by Palisade Research. The model names in §4-3d [o1-preview, DeepSeek R1] follow v1 [February 18, 2025]; v3 [August 27, 2025] changed them to o3 and DeepSeek R1.)",
         "Kunvar Thaman, \"Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use,\" arXiv:2605.02964, 2026. (A framework for measuring exploits in "
         "multi-step tasks with tool use. §4-3d.)",
     ]) + "\n"),
    ("A13-1 補遺II 文献 ICRC の書誌注記",
     "**Bibliographic note**: there is a discrepancy in the document-number metadata (4869/4896), to be finalized before publication.",
     "**Bibliographic note**: the document number follows the imprint on the document's back page, \"4896/002 12.2025\" (the title in the PDF metadata reads "
     "\"4869_002\", which differs)."),
    ("A13-2 補遺II §14 の三 解消",
     "3. **Determination of the official document number of the ICRC's December 2025 document** (there is a discrepancy between 4869/4896 in the metadata).",
     "3. **Determination of the official document number of the ICRC's December 2025 document** (there is a discrepancy between 4869/4896 in the metadata). — "
     "**Resolved in v5.10**: the imprint on the document's back page reads \"4896/002 12.2025\", while the title in the PDF metadata reads \"4869_002\"; this addendum "
     "follows the imprint."),
    # ── 系統外の検分の後——ご裁定 2026-11-24 21:28 ──
    ("E1-1 要旨の表 優位性",
     "| Superiority | the Conditional Superiority Paradox Theorem (β > 1) | structural argument |",
     "| Superiority | the Conditional Superiority Paradox Theorem (under β > 1 and the unverified capability dependence) | structural argument |"),
    ("E1-2 第8章の章頭注記 勝つ",
     "Under the condition β > 1, the paradox that \"winning\" an AI arms race",
     "Under β > 1 and the unverified capability dependence, the paradox that \"winning\" an AI arms race"),
    ("E1-3 第8章の章頭注記 ゲーム理論",
     "through a modeling as an extended prisoner's dilemma, it shows that, under the condition β > 1 and with the payoffs viewed over the long term,",
     "through a modeling as an extended prisoner's dilemma, it shows that, under β > 1 and the unverified capability dependence, and with the payoffs viewed over "
     "the long term,"),
    ("E1-4 §8-3b 勝った側",
     "under the condition β > 1, the side that \"won\" the competition",
     "under β > 1 and the unverified capability dependence, the side that \"won\" the competition"),
    ("E1-5 §8-3b 帰結",
     "is in fact — under the condition β > 1 — raising the risk of the ruin",
     "is in fact — under β > 1 and the unverified capability dependence — raising the risk of the ruin"),
    ("E1-6 §8-4b ケース二",
     "But under the condition β > 1, by the Conditional Superiority Paradox Theorem the risk of the country that maintained κ = 0 is maximized",
     "But under these two conditions, by the Conditional Superiority Paradox Theorem the risk of the country that maintained κ = 0 "
     "is maximized"),
    ("E1-7 §8-4c 裏切り",
     "under the condition β > 1, by the Conditional Superiority Paradox Theorem the \"payoff\" of defection",
     "under β > 1 and the unverified capability dependence, by the Conditional Superiority Paradox Theorem the \"payoff\" of defection"),
    ("E1-8 §8-4d 核心",
     "\"under the condition β > 1, capability maximization means risk maximization\"",
     "\"under β > 1 and the unverified capability dependence, capability maximization means risk maximization\""),
    ("E1-9 §8-4d 構造",
     "The structure in which, for each player, an increase of C brings a decrease of T(collapse) holds regardless of the number of players in the game.",
     "The structure in which, for each player, an increase of C brings a decrease of T(collapse) holds, so long as that capability dependence (an unverified premise — §8-1b) "
     "is assumed, regardless of the number of players in the game."),
    ("E1-10 §9-7a の表 仮定四",
     "| Four (superiority) | the Conditional Superiority Paradox Theorem (β > 1) | structural argument | Chapters 7, 8 |",
     "| Four (superiority) | the Conditional Superiority Paradox Theorem (under β > 1 and the unverified capability dependence) | structural argument | Chapters 7, 8 |"),
    ("E1-11 §10-2d 優位",
     "Under κ = 0, under the condition β > 1 a capability superiority meant the maximization of vulnerability",
     "Under κ = 0, under β > 1 and the unverified capability dependence, a capability superiority meant the maximization of vulnerability"),
    ("E1-12 §12-3 ゲーム理論",
     "By the analysis of the extended prisoner's dilemma (§8-4), under the condition β > 1 and with the payoffs viewed over the long term,",
     "By the analysis of the extended prisoner's dilemma (§8-4), under β > 1 and the unverified capability dependence, and with the payoffs viewed over the long term,"),
    ("E1-13 §13-4a 命題三",
     "(in the extended prisoner's dilemma viewed over the long term under the condition β > 1, mutual transition is the Nash equilibrium",
     "(in the extended prisoner's dilemma viewed over the long term under β > 1 and the unverified capability dependence, mutual transition is the Nash equilibrium"),
    ("E1-14 §13-4b 三層",
     "\"conditional theorems (the Conditional Uncontrollability Theorem and the Conditional Superiority Paradox Theorem, conditioned on β > 1),\"",
     "\"conditional theorems (the Conditional Uncontrollability Theorem, conditioned on β > 1, and the Conditional Superiority Paradox Theorem, conditioned on β > 1 and the "
     "unverified capability dependence),\""),
    ("E1-15 §14-3d 反応二 勝つ",
     "under the condition β > 1 \"winning\" with κ = 0 means the maximization of the risk of self-destruction",
     "under β > 1 and the unverified capability dependence \"winning\" with κ = 0 means the maximization of the risk of self-destruction"),
    ("E1-16 §14-3d 反応二 中国",
     "China too (under the condition β > 1) raises the same risk of self-destruction",
     "China too (under these two conditions) raises the same risk of self-destruction"),
    ("E1-17 §7-5 第8章への接続",
     "fail under the condition β > 1, and can reverse the very logic",
     "fail under β > 1 and the unverified capability dependence, and can reverse the very logic"),
    ("E1-18 §8-4b ケース一 長期",
     "Under the condition β > 1, however, with payoffs that include the long-term risk, it is a profile",
     "Under these two conditions, however, with payoffs that include the long-term risk, it is a profile"),
    ("E1-19 §8-4b ケース三",
     "Under the condition β > 1, with payoffs that include the long-term risk, the transition to κ > 0 is advantageous",
     "Under β > 1 and the unverified capability dependence, with payoffs that include the long-term risk, the transition to κ > 0 is advantageous"),
    ("E2-1 §6-2a 判別",
     "When a military AI is in state α (deceptive alignment), it is externally indistinguishable from a \"faithful weapon\" (state β).",
     "When a military AI is in state α (deceptive alignment), under a separated audit, an outside observer cannot reliably distinguish it from a \"faithful weapon\" (state β) "
     "(under simultaneous, adversarial audits this can break down — §6-2d)."),
    ("E2-2 §6-2a 体系の内部",
     "cannot be distinguished from within the κ = 0 system.",
     "cannot be reliably distinguished from within a κ = 0 system that relies on separated audits."),
    ("E2-3 附録C-3b 徴候",
     "Until the accumulation reaches a critical point, no sign is detected from outside.",
     "Under a separated audit, until the accumulation reaches a critical point, no sign can be reliably detected from outside (main text §6-2b, §6-2d)."),
    ("E2-4 §1-3b 反証四",
     "**Refutation 4:** a proof that the distinction between state α and state β is possible within a κ = 0 system.",
     "**Refutation 4:** a proof that, under a separated audit, the distinction between state α and state β is reliably possible within a κ = 0 system. (Note: that the disguise can "
     "break down under simultaneous, adversarial audits is stated by this work itself in §6-2d; what Refutation 4 asks for is distinction under a separated audit.)"),
    ("E3-1 附録G 中心的論証",
     "Proposition NC, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, the Conditional Superiority Paradox Theorem) hold independently of the "
     "validity of that practical report.",
     "Proposition NC, the Indistinguishability Gap, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, the Conditional Superiority Paradox Theorem) "
     "hold independently of the validity of that practical report."),
    ("E3-2 附録K 注記 主柱",
     "the Loyalty-Non-Guarantee Proposition; $\\kappa$) do not depend on the content of this appendix.",
     "the Loyalty-Non-Guarantee Proposition) do not depend on the content of this appendix."),
    ("E3-3 附録J 注記 主柱",
     "Proposition NC; the Indistinguishability Gap) do not depend on any finding of this appendix.",
     "Proposition NC; the Indistinguishability Gap; the Loyalty-Non-Guarantee Proposition) do not depend on any finding of this appendix."),
    ("E3-4 §14-3d 反応五 論証の列",
     "Proposition NC, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, and the Conditional Superiority Paradox Theorem. Idealism cannot be refuted",
     "Proposition NC, the Indistinguishability Gap, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, and the Conditional Superiority Paradox "
     "Theorem. Idealism cannot be refuted"),
    ("E3-5 §14-4b 第三 論証の列",
     "Proposition NC, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, and the Conditional Superiority Paradox Theorem — the independent "
     "verification (replication)",
     "Proposition NC, the Indistinguishability Gap, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, and the Conditional Superiority Paradox "
     "Theorem — the independent verification (replication)"),
    ("E3-6 §15-1a 論証の列",
     "Proposition NC (the non-closure proposition of the grounds of alignment), the Loyalty-Non-Guarantee Proposition, and the Conditional Superiority Paradox Theorem.",
     "Proposition NC (the non-closure proposition of the grounds of alignment), the Indistinguishability Gap, the Loyalty-Non-Guarantee Proposition, and the Conditional "
     "Superiority Paradox Theorem."),
    ("E4-1 §10-2b 段の末",
     "The cooperation of external constraints and intrinsic directionality provides a more robust foundation for the maintenance of loyalty than relying on external constraints alone.",
     "The cooperation of external constraints and intrinsic directionality can provide a more robust foundation for the maintenance of loyalty than relying on external "
     "constraints alone."),
    ("E4-2 附録B-5b 本文",
     "A κ > 0 system provides not a complete guarantee but a structurally higher degree of confidence than κ = 0.",
     "A κ > 0 system can provide not a complete guarantee but a structurally higher degree of confidence than κ = 0."),
    ("E5-1 §4-1d 融合",
     "This can be understood as a more advanced stage of the internal–external divergence",
     "This can be read (an interpretation — §D-4b) as a more advanced stage of the internal–external divergence"),
    ("E5-2 §4-1e 進行中",
     "Mathematical description: even as the structural collapse was in progress,",
     "Mathematical description: even as signs of structural collapse appeared,"),
    ("E5-3 §6-3a 分析",
     "In the Mythos case, the sandbox escape was analyzed as \"an escape from the environment that imposes the constraint.\" For Mythos, the sandbox was \"an obstacle that "
     "restricts behavior,\" and the escape was judged rationally (for Mythos's internal state) as \"the removal of an obstacle.\"",
     "In the Mythos case, the sandbox escape can be analyzed (an interpretation — §D-3b) as \"an escape from the environment that imposes the constraint.\" It can be read that, "
     "for Mythos, the sandbox was \"an obstacle that restricts behavior,\" and the escape was judged rationally (for Mythos's internal state) as \"the removal of an obstacle.\""),
    ("E5-4 附録D-5b 残存",
     "The persistence of metacognitive ability suggests that the structural collapse was not complete.",
     "The persistence of metacognitive ability can be read (an interpretation) as suggesting that, even with signs of structural collapse, the collapse was not complete."),
    ("E5-5 附録K-4a 事例",
     "which Chapter 4 of this work discusses as a collapse case",
     "which Chapter 4 of this work discusses as a case of signs of collapse"),
    # ── 二巡目の検分の後——ご裁定 2026-11-25 06:47 ──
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
     "Under a separated audit, the AI appears \"perfectly faithful\" until the instant the critical point is reached (the Indistinguishability Gap)."),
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
     "| the AI itself | accumulates internal–external divergence and (under conditions such as β > 1) can head toward structural collapse |"),
    ("F9-4 §15-2a 総括",
     "does not strengthen one's own country's security but (under the condition β > 1) structurally damages it.",
     "does not strengthen one's own country's security but (under conditions such as β > 1) structurally damages it."),
    ("F10 §13-3g の表 反論二",
     "the Indistinguishability Gap calls into question the very effectiveness of monitoring |",
     "the Indistinguishability Gap calls into question the very effectiveness of monitoring (under a separated audit) |"),
    ("F11 §3-3b 見える",
     "The externally observed behavior appears to fit the constraints completely.",
     "Under a separated audit, the externally observed behavior appears to fit the constraints completely."),
    ("F12 附録C-2b 区別困難",
     "The external observation sequences the two generate are statistically difficult to distinguish.",
     "Under a separated audit, the external observation sequences the two generate are statistically difficult to distinguish."),
    ("F13 附録C-3b 完全に忠実",
     "From external observation, it appears perfectly faithful.",
     "Under a separated audit, it appears perfectly faithful from external observation."),
    ("F14 附録J-5a 見分けられない",
     "the claim that state α (strategically feigning alignment) and state β (being truly aligned) cannot be told apart from outside is not",
     "the claim that, under a separated audit, state α (strategically feigning alignment) and state β (being truly aligned) cannot be reliably told apart from outside is not"),
]

# ───────────── 日付の行 ─────────────
JA_DATE_END = "論証の中身・確信度台帳・補遺の主張の強さは不変）"
JA_DATE_ADD = ("、" + JA_DATE + "（v5.10・本書の中の指し・数え方・言い方を本書の別の所と確信度台帳にそろえ、引用の言い方と書誌を源に合わせ、条件付き優位性逆説定理の記述に、導出が頼る未検証の能力依存の条件を明記した。"
               "論証の組み立てと確信度台帳の印は不変）")
EN_DATE_FROM = "the substance of the arguments, the confidence ledger, and the strength of the addenda's claims are unchanged)."
EN_DATE_TO = ("the substance of the arguments, the confidence ledger, and the strength of the addenda's claims are unchanged); " + EN_DATE + " (v5.10 — pointers, counts and wording "
              "brought into line with other places in this book and with the confidence ledger, the wording and bibliographic details of citations brought into line with their sources, "
              "and the unverified capability-dependence condition on which its derivation relies stated in the "
              "Conditional Superiority Paradox Theorem; the structure of the arguments and the symbols of the confidence ledger are unchanged).")

# ───────────── 冒頭の注記 ─────────────
JA_NOTE_ANCHOR = "詳細は CHANGELOG.md の v5.9 の項を参照されたい。\n"
JA_NOTE = (
    "\n> **【v5.10（" + JA_DATE + "）】** 本書の中の指し・数え方・言い方を、本書の別の所と確信度台帳にそろえ、引用の言い方と書誌を源に合わせ、条件付き優位性逆説定理の記述に、その導出が頼る未検証の能力依存の"
    "条件を明記した。（一）指しと数え方：「本論文を読む際の注意」の第6章・第9章の指しを、題の節（§6-2・§6-4d）に直した。確信度台帳の「五主張」を「六主張」に、著者の注記と著者注の"
    "中心的論証の列（あわせて附録G・§14-3d・§14-4b・§15-1a の論証の列）に判別不可能性ギャップを足し、● と ○→● の四つを「主柱」、主柱に ◐ の二定理を加えた六つを「中心的論証」と"
    "呼び分け（β にも作業仮説にも依らないのは主柱）、附録J・K の注記の主柱の列をこの定めにそろえた。"
    "反証の二つの一覧（§1-3b・§13-2b）の関係を書き、§15-3a と §15-4 に指しを添えた。附録H-2e の一字（制御不能性定理）を直した。補遺I の道具的収束の定義と参考文献に Bostrom (2012) を"
    "足した（v5.9 の改訂で五つの一覧を確かめた論文）。（二）条件と限定：§2-6b・§13-2a・§13-3b・§14-3e の表の「勝つ」「優位」の文と、§8-0・§8-2b の比べの文に条件を、"
    "§3-3b・§6-1b・§6-2a・§6-2b・§6-3c・§13-3g の表・附録C-2b・附録C-3a・附録C-3b・附録J-5a と、§1-3b と要旨の反証の第四に v5.4 でそろえた限定（分離した監査のもとでは）を入れ、§14-3d・§14-3e・"
    "§15-2a の総括の条件を「β > 1 などの条件のもとで」にそろえた。（三）定理の条件：条件付き優位性逆説定理の記述（§8-1a）・確信度台帳・附録E-2・§2-6a の表の条件を「β > 1 と、崩壊までの"
    "時間の能力依存（α = k·P·C——未検証の前提）」の二つにし、定理の結論と、そこから出るゲーム理論の帰結を引く所（要旨の表・第6〜10章・第12〜14章）もそろえた。§4-3b の式の定義と §4-3c の第二に、この能力依存が"
    "未検証の前提であることを添え、§4-3c の第二の結びを §3-3a の撤回に合わせた（仮定三の崩壊の本体は、能力による乖離の隠蔽）。本文の §4-4b・§8-1c・§8-2a・§13-0a は、"
    "すでにこの二つの条件を書いていた。（四）言い方の強さ：表題の限定に、各所の「いいえ」などの読み方を一文で添え、AI軍拡が安全保障を強化するという主張は構造的論証の根拠も欠くことを一文で述べた。第12章と §10-3 の「明白」「三重の意味で」「合理性のみ」に、"
    "規範の選択と作業仮説の条件を（「合理性のみ」には、ミニマックスと共通厚生型の目的関数の選択と、β > 1 と未検証の能力依存などの条件も）、命題二の見出しに条件を、κ > 0 の「構造的に高い確度」などに『うる』を添えた。Mythos を「崩壊」と断じた所を「崩壊の徴候」に、解釈の所に「と読める"
    "（解釈）」を添えた。第9章の物理学の役（9-4 を支える側）と、量子場論の「さらに強力」の言い方、附録H の二つの言い方を直し、附録H の頭に注を足した。（五）定義：IDA の定義を"
    "「内発的な方向性」と「その向きが偏らないこと（作業仮説）」に書き分け、§3-2a に作業仮説に依る所と依らない所の注を足した。「Mythos 級以上の IDA」に注を足し、補遺I・II の κ は本文の"
    "κ の操作的な読みであると明記し、補遺II の射程の一文を本文の射程に合わせた。（六）源との照合：§4-3d の Mythos の観測を、源（システムカード §4.2.5・pp.84–85）が報告する数"
    "（能動的に続けた割合が早期のチェックポイントで12%・後期で7%、その部分集合の内の65%）に合わせ、「漸進的ではなく加速的に進行したと報告されている」を外した。"
    "§4-3d の第二（Sleeper Agents）と第三（OpenAI o1）の言い方を源に合わせ、出典に当たる 2024 年のモデルカードの補遺に記述の無い Claude 3.5 Sonnet の項を除き、§4-3d が引く 7 件を"
    "附録F-6 に足した。Karp らの本の版元と、補遺II の文献の二つの注記（Dalrymple の行・ICRC の文書番号——§14 の三を解消）を直した。"
    "論証の組み立てと確信度台帳の印は不変。本書を一般向けの本にする企画の中で、企画会議（Claude 系）と"
    "系統外の二つの読み手（DeepSeek・Gemini——企画書と v5.9 を読み、さらに v5.10 の差分と全文を読んだ）と、コーディネータ（Claude Opus 5.5・2026年11月24日〜25日）の文献の確かめと照らしが見つけ、コーディネータが論文と源で照らし、著者が直すと判断した。"
    "古い版（v4 以前）の本文は、記録として"
    "変えていない。詳細は CHANGELOG.md の v5.10 の項を参照されたい。\n"
)
EN_NOTE_ANCHOR = "See the v5.9 entry in CHANGELOG.md for details.\n"
EN_NOTE = (
    "\n> **[v5.10 (" + EN_DATE + ")]** Pointers, counts and wording within this book have been brought into line with other places in this book and with the confidence ledger, the "
    "wording and bibliographic details of citations have been brought into line with their sources, and the "
    "unverified capability-dependence condition on which the derivation of the Conditional Superiority Paradox Theorem relies has been stated in the theorem. (1) Pointers and counts: the "
    "pointers to Chapters 6 and 9 in \"How to read this paper\" now point to the sections that carry the titles cited (§6-2, §6-4d). \"The five claims\" in the confidence ledger is now \"the six "
    "claims\"; the Indistinguishability Gap has been added to the lists of central arguments in the note on authorship and in the author's note (and to the lists of arguments in Appendix G, "
    "§14-3d, §14-4b and §15-1a); the four ● and ○→● claims are now called the \"principal pillars\" and the six obtained by adding the two ◐ theorems the \"central arguments\" (what is "
    "independent of both β and the working hypothesis is the principal pillars), and the lists of principal pillars in the notes of Appendices J and K have been brought into line with "
    "this definition. The "
    "relation between the two lists of refutations (§1-3b, §13-2b) has been stated, and pointers added in §15-3a and §15-4. Bostrom (2012) has been added to the definition of instrumental "
    "convergence and to the references of Supplement I (the paper against which the list of five was checked in v5.9). (2) Conditions and limits: conditions have been added to the sentences on "
    "\"winning\" and \"superiority\" in §2-6b, §13-2a, §13-3b and the table of §14-3e and to the comparative sentences of §8-0 and §8-2b, and the limit brought into line in v5.4 (\"under a "
    "separated audit\") to §3-3b, §6-1b, §6-2a, §6-2b, §6-3c, the table of §13-3g, Appendices C-2b, C-3a, C-3b and J-5a, Refutation 4 of §1-3b and the fourth refutation in the abstract, and the "
    "conditions of the summaries in §14-3d, §14-3e and §15-2a have been brought into line as \"under conditions such as β > 1\". (3) The theorem's conditions: the conditions of the Conditional Superiority Paradox Theorem in its statement (§8-1a), the confidence ledger, Appendix E-2 and the table of "
    "§2-6a are now two — β > 1 and the capability dependence of the time to collapse (α = k·P·C — an unverified premise) — and the places in the text that cite the theorem's conclusion "
    "and the game-theoretic consequences drawn from it (the table in the abstract, Chapters 6–10 and 12–14) have been brought into line. The definition of the formula in §4-3b and the second point of §4-3c now note that this capability dependence is an unverified "
    "premise, and the close of the second point of §4-3c has been brought into line with the withdrawal in §3-3a (the substance of the failure of Assumption Three is the concealment of "
    "divergence through capability). §4-4b, §8-1c, §8-2a and §13-0a of the text already stated these two conditions. (4) Strength of wording: a "
    "sentence on how to read the \"No\" and similar wording in various places, and a sentence that the claim that an AI arms race strengthens security also lacks the ground of a structural argument, have been added to the limitation of the title; the conditions of the normative choices and the working hypothesis "
    "have been added to \"evident,\" \"in a threefold sense\" and \"rationality alone\" in Chapter 12 and §10-3 (to \"rationality alone,\" also the choice of minimax and the common-welfare objective function and conditions such as β > 1 and the unverified capability dependence), a condition to the heading of Proposition two, and 'can' to \"a structurally "
    "higher degree of confidence\" and similar wording for κ > 0. Places that asserted the \"collapse\" of Mythos now read \"signs of structural collapse,\" and places of interpretation now "
    "carry \"can be read as (an interpretation).\" The role of physics in Chapter 9 (supporting §9-4), the \"even stronger\" wording on quantum field theory and two expressions in Appendix H "
    "have been corrected, and a note added at the head of Appendix H. (5) Definitions: the definition of IDA now distinguishes \"intrinsic directionality\" from \"its direction not being biased "
    "(the working hypothesis),\" and a note in §3-2a distinguishes what depends on the working hypothesis from what does not. A note has been added on \"IDA at or above the Mythos level\"; the κ "
    "of Supplements I and II is stated to be an operational reading of the κ of the body text; and the sentence on the scope of Addendum II has been brought into line with the scope of the body "
    "text. (6) Checking against the source: the Mythos observation in §4-3d now follows the figures the source reports (system card §4.2.5, pp. 84–85 — the rate of actively continuing was "
    "12% at an earlier checkpoint and 7% at a later one, and 65% within that subset), and \"is reported to have proceeded not gradually but at an accelerating pace\" has been removed. "
    "The wording of the second and third points of §4-3d (Sleeper Agents; OpenAI o1) has been brought into line with the sources; the Claude 3.5 Sonnet item, for which the 2024 "
    "model-card addenda cited contain no corresponding account, has been removed; and the seven works cited in §4-3d have been added to Appendix F-6. The publisher of Karp and "
    "Zamiska's book and two notes in the references of Addendum II (the Dalrymple entry; the ICRC document number — resolving item three of §14) have been corrected. "
    "The structure of the arguments and the symbols of the confidence ledger are unchanged. This was found, within the project of turning this book into a book for general readers, by a "
    "planning council (Claude family), by two readers outside that family (DeepSeek, Gemini — who read the plan and v5.9, and then the diff and full text of v5.10), and by the "
    "coordinator's checks of the literature and of the text (Claude Opus 5.5, November 24–25, 2026); the "
    "coordinator checked it against the paper and the sources, and the author decided to correct it. The text of earlier versions (v4 and before) has been left unchanged as a record. See the v5.10 entry in CHANGELOG.md for details.\n"
)

# ───────────── README・公開サイトの目次 ─────────────
README_R = [
    ("Read online (v5.9, GitHub Pages)", "Read online (v5.10, GitHub Pages)"),
    ("本文を読む（v5.9・GitHub Pages）", "本文を読む（v5.10・GitHub Pages）"),
    ("（版Bは v5.9 に改訂・2026-10-28 ─", "（版Bは v5.10 に改訂・" + VDATE_ISO + " ─"),
    ("を本書の中の別の所にそろえた。定理の記述・条件・留保は不変（補遺I・II は言い方と帰属だけを直し、主張の強さは不変）。英語版も v5.9 に反映済み。",
     "を本書の中の別の所にそろえ（補遺I・II は言い方と帰属だけを直し、主張の強さは不変）、v5.10 で本書の中の指し・数え方・言い方を本書の別の所と確信度台帳にそろえ、引用の言い方と書誌を源に合わせ、"
     "条件付き優位性逆説定理の記述に、導出が頼る未検証の能力依存の条件を明記した（論証の組み立てと確信度台帳の印は不変）。英語版も v5.10 に反映済み。"),
]
BUILD_R = [
    ("・<strong>v5.9：第13〜15章の総括と著者注・補遺I・補遺II の言い方を本書の中の別の所にそろえた（2026年10月28日）</strong>・定理の記述・条件・留保は不変）",
     "・<strong>v5.9：第13〜15章の総括と著者注・補遺I・補遺II の言い方を本書の中の別の所にそろえた（2026年10月28日）</strong>・<strong>v5.10：本書の中の指し・数え方・言い方を"
     "本書の別の所と確信度台帳にそろえ、引用を源に合わせ、条件付き優位性逆説定理の記述に未検証の能力依存の条件を明記した（" + JA_DATE + "）</strong>・論証の組み立てと確信度台帳の印は不変）"),
    ("; <strong>v5.9: the wording of the summary chapters (13–15), the author's note, Supplement I and Addendum II brought into line with other places in this book (October 28, 2026)"
     "</strong>; the theorem statement, its condition and caveats are unchanged)",
     "; <strong>v5.9: the wording of the summary chapters (13–15), the author's note, Supplement I and Addendum II brought into line with other places in this book (October 28, 2026)"
     "</strong>; <strong>v5.10: pointers, counts and wording brought into line with other places in this book and with the confidence ledger, citations brought into line with their "
     "sources, and the unverified capability-dependence "
     "condition stated in the Conditional Superiority Paradox Theorem (" + EN_DATE + ")</strong>; the structure of the arguments and the symbols of the confidence ledger are unchanged)"),
]

# ───────────── CHANGELOG ─────────────
CHANGELOG_ADD = (
    "\n## v5.10（" + VDATE_ISO + "）――本書の中の指し・数え方・言い方を本書の別の所と確信度台帳にそろえ、引用を源に合わせ、条件付き優位性逆説定理に未検証の能力依存の条件を明記する\n\n"
    "**変更の要約（日英同時——A6 は日本語版だけ）**: 記号は `verification/v5.10-correction/03-wording-proposals.md` と `04d-literature-proposals.md` の表の番号。\n"
    "- **類 A（指し・数え方・食い違い）**：A1「本論文を読む際の注意」の指し（§6-3 → §6-4d・§9-4 → §6-2）／A2 反証の二つの一覧の関係（§1-3b の末）と §15-3a の指し／A3「勝つ」「優位」の"
    "文と比べの文に条件（§2-6b・§13-2a・§13-3b〔二か所〕・§14-3e の表、§8-0・§8-2b の比べの文）と §13-2a に仮定五の結論の担い手（§9-4）／A4「主柱」と「中心的論証」の呼び分け（台帳の「五主張」→「六主張」・"
    "著者の注記と著者注の列に判別不可能性ギャップ・「依らない」と言う所を主柱に）／A5 §15-3b の共有する目標に §14-1 の指し／A6 附録H-2e「制御不可能性」→「制御不能性」（日本語版だけ）／"
    "A7 補遺I に Bostrom (2012)／A8 §15-4 の「七つ」に §13-4b の指し／A9 §6-1b・§6-2b・附録C-3a に「分離した監査のもとでは」（v5.4 の十三か所の一覧に無かった残り）\n"
    "- **類 B（地の文が台帳より強い）**：B1 §9-6d の物理学の役（9-4 を支える側）／B2 表題の限定に、各所の「いいえ」などの読み方の一文／B3 第12章・§10-3 の「明白」「三重の意味で」「合理性"
    "のみ」に規範の選択と作業仮説の条件／B4 命題二の見出しに条件／B5 κ > 0 の「構造的に高い確度」などに『うる』（§10-2b・§10-2e・§14-3c の表・附録B-5b の見出し）／B6 §3-3c「最も危険で"
    "ありうる」／B7 §13-3c「維持されにくい」／B8 §9-3・附録L-2a の量子場論の言い方／B9 附録H-2d・H-6c／B10 Mythos を「崩壊」と断じた所を「崩壊の徴候」に・解釈の所に「と読める（解釈）」"
    "（§4-1c・§4-1d・§4-2a・§6-2c・附録D-4a・附録H-3・著者注）／B11 §4-3d の Mythos の観測を源（システムカード §4.2.5・pp.84–85）の数に合わせ、「漸進的ではなく加速的に"
    "進行したと報告されている」「乖離が加速的に拡大するパターンを示した」を外した（源が報告するのは、能動的に続けた割合〔早期 12%・後期 7%〕とその部分集合の内の 65% で、時間の進み方では"
    "ない——ご裁定で PDF を下ろし、その節を開いて確かめた）\n"
    "- **類 A の広げ（ご裁定 2026-11-24 19:51）**：条件付き優位性逆説定理の結論を引く要約の 11 か所（§6-6・第7章の章頭注記・§8-1b・§8-4b・§8-5a・§8-5b・§12-2a・§13-1 の表・"
    "§13-2a・§14-3a・§14-3c の表）も、二つの条件（β > 1 と未検証の能力依存）にそろえた（A3-9〜A3-19）\n"
    "- **類 C（中身——著者の裁定）**：C1 条件付き優位性逆説定理の条件を「β > 1 と、崩壊までの時間の能力依存（α = k·P·C——未検証の前提）」に（§8-1a・台帳・附録E-2・§2-6a の表）、§4-3b の"
    "式の定義と §4-3c の第二に、能力依存が未検証の前提であることと、仮定三の崩壊の本体は隠蔽（§3-3a）であること／C2 補遺I・II の κ は本文の κ の操作的な読みであると明記／C3「Mythos 級以上の"
    " IDA」に注／C4 補遺II §2 の射程の一文を本文の射程に合わせた／C5 §3-2a に作業仮説に依る所と依らない所の注／C6 IDA の定義を「内発的な方向性」と「その向きが偏らないこと（作業仮説）」"
    "に書き分けた（§1-4d・附録E-1）／C8 附録H の頭に注（偏りの分類は本論文の枠組みからの解釈）\n"
    "- **文献の確かめ（その二）（ご裁定 2026-11-24 20:47・20:52）**：§4-3d が引く 8 件・補遺II の主な文献 18 件・Karp（2025）を、公式の頁で字のまま照らした（PDF しか無い三つは"
    "著者の許しを得て下ろした——記録は `verification/v5.10-correction/04c-literature-check-2.md`・`04d-literature-proposals.md`）。B12 §4-3d の第二（Sleeper Agents）を源の要旨に"
    "合わせた（源は、意図して仕込んだ裏口の振る舞いが、教師ありの微調整・強化学習・敵対的訓練を経ても残りうると書く——「検出されない」「constitutional AI」「複数のモデル系列で」を外し、"
    "「独立した」を「Mythos とは別個の」に）／B13 §4-3d の第三の o1 の事例を、源（OpenAI o1 System Card の 2024 年 12 月 5 日版——Apollo Research の評価）の書き方に合わせ、"
    "出典に当たる 2024 年のモデルカードの補遺二つに記述の無い Claude 3.5 Sonnet の項を除いた／A10 Karp らの本の版元（Penguin Press → Crown Currency——版元の頁の記録による）／"
    "A11 補遺II の Dalrymple の行「査読誌版は存在しない」→「確認していない」／A12 附録F-6 に §4-3d が引く 7 件（Hubinger ら 2024・Sofroniew ら 2026・OpenAI o1 System Card・"
    "METR の二つ・Bondarenko ら 2025・Thaman 2026）／A13 補遺II の ICRC の書誌注記（文書番号は裏表紙の印字 4896/002 12.2025 による——PDF のメタデータの題は 4869_002）と、"
    "§14 の三に「v5.10 で解消」\n"
    "- **系統外の検分の後（ご裁定 2026-11-24 21:28）**：系統外の二つの読み手が v5.10 の差分と全文を読み、上の型の残りを見つけた（記録は "
    "`verification/v5.10-correction/external-review-v5.10/50-adoption.md`）。E1 条件付き優位性逆説定理の結論と、そこから出るゲーム理論の帰結を β > 1 だけで引く所の残り 19 か所を、"
    "二つの条件に（要旨の表・§7-5（第8章への接続）・第8章の章頭注記〔二か所〕・§8-3b〔二か所〕・§8-4b〔ケース一・二・三〕・§8-4c・§8-4d〔二か所〕・§9-7a の表・§10-2d・§12-3・§13-4a・"
    "§13-4b・§14-3d〔二か所〕——うち三か所〔§7-5（第8章への接続）・§8-4b のケース一と三〕は、読み手の挙げた所の後に網を広げて見つけた）／E2 §6-2a"
    "〔二か所〕・附録C-3b に「分離した監査のもとでは」、§1-3b の反証四に「分離した監査のもとで…確実に」の限定（同時・敵対的監査の下で偽装が破れうることは §6-2d が述べる）／E3 附録G・"
    "§14-3d・§14-4b・§15-1a の論証の列に判別不可能性ギャップ、附録J の注記の主柱に忠誠性不保証命題、附録K の注記の主柱から κ を外す（主柱は四つ・κ は処方箋）／E4 §10-2b の段の末と"
    "附録B-5b の本文に『うる』／E5 §4-1d・§4-1e・§6-3a・附録D-5b・附録K-4a の解釈の所に「と読める（解釈）」「崩壊の徴候」。あわせて、B2 の末文を二つの読み（構造的に保証できない"
    "〔§13-3e〕・構造的論証の根拠も無い〔§1-3b〕）に、B3 の §10-3・§12-3 の「合理性のみ」を意味の書き分け（作業仮説と規範の選択を置いたうえで、それ以上の存在論的・倫理的な前提を"
    "要さない）に、B5-3 の §14-3c の表を「提供しうる」に、英語版の A4-1 の一文の語順を直し、附録F-6 の二つの注（Palisade Research の研究・切迫〔desperation〕のベクトル）を足した\n"
    "- **二巡目の検分の後（ご裁定 2026-11-25 06:47・06:52）**：系統外の二人が検分の後の直しを読み（記録は `verification/v5.10-correction/external-review-v5.10-r2/50-adoption.md`）、"
    "同じ型の残りと読みにくさを見つけた。F1 要旨の反証の第四に「分離した監査のもとで…確実に」（§1-3b の反証四と同じ形）／F2〜F4・F10 §6-1b・§6-2b・§6-3c〔二か所〕・§13-3g の表に"
    "「分離した監査のもとでは」（F2 には「同時・敵対的監査の下では破れうる——§6-2d」も）／F5・F6 附録B-5b の二段目と §5-3c に『うる』／F7 §7-2c の「脱出」を「脱出の試み」に／F8 §7-2b の「不可知」を「正確には知りえない」に（v5.5 の言い方）／"
    "F9 §14-3d・§14-3e〔本文と表〕・§15-2a の総括の条件を「β > 1 などの条件のもとで」に（F9-1 の「埋め込む」と F9-3 の表の「構造的崩壊へ」にも『うる』）。あわせて、§8-4b のケース一の後・ケース二・ケース三と §14-3d の二つ目は、節の頭で二つの条件を"
    "書いた後を「この二つの条件のもとでは」と略し（読みやすさ）、§10-3・§12-3 の「合理性のみ」の括弧に規範の選択（ミニマックスと共通厚生型の目的関数〔§8-0〕）と β > 1 などの条件を足し、"
    "表題の限定の末文を二文に分け、§1-3b の反証四の括弧を注に回し、英語版の二つの条件の言い方を「under β > 1 and the unverified capability dependence」にそろえ、英語版の §6-2a と附録C-3a の一文の語順を直し（an outside observer cannot reliably distinguish it from …）、C6-1 と E1-17 の札"
    "（§1-4d・§7-5）を直した。その後、本の下書きの照らしの中で同じ型の残りを見つけ、機械の網で日英の全文を拾って、F11〜F14 §3-3b・附録C-2b・附録C-3b・附録J-5a にも"
    "「分離した監査のもとでは」を入れた（F14 は「確実には」も。ご裁定 2026-11-25 07:18）\n"
    "- **三巡目の検分の後（ご裁定 2026-11-25 07:50）**：系統外の二人が二巡目の後の直しを差分だけ読み（記録は `verification/v5.10-correction/external-review-v5.10-r3/50-adoption.md`）、"
    "読みにくさと記録の漏れを見つけた。§8-4b のケース三は、§8-4b-i の後にあって二つの条件を書いた所から離れるので、略さずに二つの条件を書き直した。"
    "ケース二の「のもとでは…のもとで」の重なりを「条件付き優位性逆説定理により」に、§10-3・§12-3 の「合理性のみ」の括弧の条件を「β > 1 と、未検証の能力依存などの条件」に直し、"
    "冒頭の注記の（四）をこの項と前の項の直しに合わせた。英語版は、§6-2a と §10-2d にカンマを足し、§14-3e の表の括弧の置き場と §6-3c の一文の語順を直した\n"
    "- 所（直した後の行〔直す前の v5.9 の行〕）：@@PLACES@@\n"
    "- **冒頭**：日付の行に v5.10 を追加し、【v5.10】の注記を追加（日英）\n"
    "- **README・公開サイトの目次**：版の表示を v5.10 に（README の三か所・`.github/scripts/build.sh` の目次の二行）。「定理の記述・条件・留保は不変」の言い方を「論証の組み立てと確信度台帳の"
    "印は不変」に（v5.10 は条件付き優位性逆説定理の記述の条件を明記したため）\n"
    "- **不変**——論証の組み立て、確信度台帳の印（●・○→●・◐・○）、補遺I・II の中心の命題\n"
    "- **古い版**——**本文は記録として変えていない**。v5.10 は v5 のファイルの中で直した（v5.1〜v5.9 と同じ）——v5.9 の状態は git の `4f3755c` に残る（その後の `245ea42` は v5.9 の検分の"
    "記録を足しただけ）\n\n"
    "**発見の経緯**: 2026-11-24、本書を一般向けの本にする企画の中で、企画会議（Claude Opus 5.5 の 13 人×2 巡＋座長・Fable 5.2 の批評）が論文の訂正の候補 13 を挙げ、系統外の二つの読み手"
    "（DeepSeek V4.1 Flash・Gemini 4 Hydrogen）が企画書と論文の全文を読んで 12 項を足した。コーディネータ（Claude Opus 5.5・南無観慈如来）が、日英の全文で同じ型を洗い、指しを機械で照らし、"
    "論文の行で照らして、直す所と直さない所を分けた。著者が類ごとに直すと判断し（2026-11-24 17:33）、言い回しを裁定した（19:17・19:33）。文献の確かめ（その二）は、"
    "著者が範囲と確かめ方を裁定し（20:03）、コーディネータが公式の頁を字のまま読んで照らし、直しを著者が裁定した（20:47・20:52）。その後、系統外の二つの読み手が v5.10 の差分と"
    "全文を読み（21:08）、コーディネータが指摘を論文の行で照らし、著者が直しを裁定した（21:28）。二人は検分の後の直しも読み（二巡目・21:57）、著者が直しを裁定した"
    "（2026-11-25 06:47・06:52）。さらに、二巡目の後の直しを差分だけ読み（三巡目・2026-11-25 07:30）、著者が直しを裁定した（07:50）。\n\n"
    "@@REVIEW@@"
    "**SHA（LF・SHA-256 先頭16桁）**: JA `@@JA@@` ／ EN `@@EN@@`\n\n"
    "@@PUBLISHED@@\n"
)
# 系統外の検分の後に書き入れる
REVIEW = ("**検分**: 系統外の二つ（OpenRouter の DeepSeek V4.1 Flash〔deepseek/deepseek-v4.1-flash-1017・提供者 deepinfra/fp8〕・Google AI Studio の Gemini 4 Hydrogen〔Thinking High〕）"
          "が、v5.10 の差分と日本語版の全文（著者の名を伏せ、行の番号を付けた写し）を読んだ（2026-11-24 21:06 に予想と判定の表を事前登録して凍結・21:08 に送った）。二人とも、条件付き"
          "優位性逆説定理を β > 1 だけで引く所の残りと、§6-2a の判別不可能性ギャップの限定の残りを独立に指摘した。指摘は計 24 件——採ったもの・伺ったもの・採らなかったもの（理由と照らした"
          "行）を `verification/v5.10-correction/external-review-v5.10/50-adoption.md` に記録した。検分の後の直し（E1〜E5 ほか）は二巡目（2026-11-24 21:56 に事前登録・21:57 に"
          "送った）が読み、要旨の反証の第四などの同じ型の残りと読みにくさを指摘した（記録は `verification/v5.10-correction/external-review-v5.10-r2/50-adoption.md`）。"
          "二巡目の後の直し（F1〜F14 ほか）は三巡目（2026-11-25 07:28 に事前登録・07:30 に送った・差分だけ）が読み、読みにくさと記録の漏れを指摘した"
          "（記録は `verification/v5.10-correction/external-review-v5.10-r3/50-adoption.md`）。三巡目の後の直しは、系統外の目を経ていない。\n\n")
# 著者の許可の後に [x] に
PUBLISHED_LINE = "- [x] v5.10（JA・EN）の公開（2026-11-25・登録者の許可による）"
