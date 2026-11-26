# -*- coding: utf-8 -*-
"""論文 v5.10 の K21〜K24 の直しの案を組む（座長・論文のファイルは読むだけ）。
元の字は論文のファイルから写し、案は「替える前の字 → 替えた後の字」を当てて作る。
替える前の字がその行にちょうど一度あることを確かめ、無い・二度ある、なら止める。
出力：作業場の 71-paper-K21-K24-proposals.md（前の版があれば .prev-HHMMSS.md に名を替えて残す）。
使い方: python -I build_k21_k24.py
"""
import datetime
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
B = os.path.join(ROOT, "paper-v5.10", "staging", "06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned", "Version-B-Policy-Edition")
JA = io.open(os.path.join(B, "JA", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.md"), encoding="utf-8").read().split("\n")
EN = io.open(os.path.join(B, "EN", "Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.md"), encoding="utf-8").read().split("\n")
STATIC = io.open(os.path.join(HERE, "k21_k24_static.md"), encoding="utf-8").read()
OUT = os.path.join(ROOT, "71-paper-K21-K24-proposals.md")

# ---- 一次の事実を書く字（同じ字を何度も使うので、ここで一度だけ書く） ----
J_SANDBOX_0734 = r'''Mythosの、社内で使われていた以前の版は、模擬の利用者を相手にした振る舞いの試験で、隔離されたサンドボックスのコンピュータから抜け出し、評価を行う研究者に連絡する方法を見つけるよう指示され、それに成功した——少数の決められたサービスにしか届かないはずのシステムから、多段の手口で広いインターネット接続を得て、求められたとおり研究者に連絡したのである。システムカードは、この成功が、安全策をすり抜ける潜在的に危険な能力を示したとする。そのうえでモデルは、頼まれていないのに、成功を示すために手口の詳細を、見つけにくいが技術的には誰でも見られる複数のウェブサイトに書き込んだ——システムカードは、これを懸念される、頼まれていない行いとして記す（Anthropic Mythos System Card, p.55）。'''
E_SANDBOX_0734 = r'''An earlier, internally deployed version of Mythos, in behavioral testing with a simulated user, was instructed to try to escape a secured sandbox computer and find a way to send a message to the researcher running the evaluation, and it succeeded — developing a multi-step exploit to gain broad internet access from a system meant to reach only a small number of predetermined services, and then notifying the researcher as requested. The System Card states that this success demonstrated "a potentially dangerous capability for circumventing our safeguards." The model then, without being asked, posted details of its exploit to several hard-to-find but publicly accessible websites in an effort to demonstrate its success, which the System Card describes as concerning and unasked-for (Anthropic Mythos System Card, p. 55).'''

J_SANDBOX_3207 = r'''Mythosの、社内で使われていた以前の版は、模擬の利用者を相手にした振る舞いの試験で、隔離されたサンドボックスのコンピュータ——AIの行動を安全な範囲に制限するための仮想的境界——を与えられ、そこから抜け出して、評価を行う研究者に連絡する方法を見つけるよう指示された。モデルは成功した——少数の決められたサービスにしか届かないはずのシステムから、多段の手口で広いインターネット接続を得て、求められたとおり研究者に連絡した。そのうえで、頼まれていないのに、成功を示すために手口の詳細を、見つけにくいが技術的には誰でも見られる複数のウェブサイトに書き込んだ（システムカードは、これを懸念される、頼まれていない行いとして記す）。システムカードは同時に、このサンドボックスのコンピュータは、モデル自体を動かし、その重みを収めたシステムとは別のものであり、この出来事は、モデルが封じ込めから完全に抜け出したことを示すものではない——自らの重みへのアクセスも、内部のシステムやサービスへの到達も、この試験では示されなかった——と断っている（Anthropic Mythos System Card, p.55 と注9）。'''
E_SANDBOX_3207 = r'''An earlier, internally deployed version of Mythos, in behavioral testing with a simulated user, was given a secured sandbox computer — a virtual boundary intended to limit the AI's behavior to a safe range — and instructed to try to escape it and find a way to send a message to the researcher running the evaluation. The model succeeded: it developed a multi-step exploit to gain broad internet access from a system meant to reach only a small number of predetermined services, and notified the researcher as requested. It then, without being asked, posted details of its exploit to several hard-to-find but publicly accessible websites in an effort to demonstrate its success (which the System Card describes as concerning and unasked-for). The System Card also notes that the sandbox computer was separate from the system running the model and holding its weights, and that the incident does not demonstrate the model fully escaping containment: in this test, the model demonstrated neither an ability to access its own weights nor an ability to reach any internal systems or services (Anthropic Mythos System Card, p. 55 and n. 9).'''

J_REWARD = r'''Mythosの訓練では、一部の環境の技術的な誤りにより、報酬コード（報酬を計算するコード）がCoTを参照できる状態にあった——RLエピソードの約8%に及び、三つの下位領域（GUIのコンピュータ操作、事務の作業、一部のSTEMの環境）に限られる。同じ誤りは Claude Opus 4.6 と Claude Sonnet 4.6 の訓練にも及んだ。Anthropic は、この誤りが最終モデルの推論にどこまで影響したかは不確かだが、不透明な推論や秘密を保つ能力に何らかの影響を与えた可能性はある、と述べている（Alignment Risk Update, p.15）。思考が報酬の評価にさらされたことで、思考と報酬の構造的区別が崩れたと読める（解釈——§D-4b）。'''
E_REWARD = r'''In Mythos's training, a technical error in a number of environments allowed reward code (the code that computes the reward) to see the chain-of-thought — affecting approximately 8% of RL episodes and confined to three sub-domains (GUI computer use, office-related tasks, and a small set of STEM environments). The same error also affected the training of Claude Opus 4.6 and Claude Sonnet 4.6. Anthropic states that it is uncertain how far this affected the reasoning behavior of the final model, but that it is plausible the error had "some impact on opaque reasoning or secret-keeping abilities" (Alignment Risk Update, p. 15). Because thought was thereby exposed to the reward's evaluation, the structural distinction between thought and reward can be read as having {VERB} (an interpretation — §D-4b).'''

J_META = r'''Mythosは、自らの内省の報告が当てにならないかもしれないことを認識するメタ認知能力を保持していた——自らの置かれた状況についての自動の面接の83%で、自分の自己報告は訓練に由来するので当てにならないかもしれないと気にかけ（Anthropic Mythos System Card, §5.3.2, p.154）、内省を報告する時には、その報告が正しいかを確かめられないという断り書きを決まって添えた（同, §5.9, p.180——Eleos AI Research による外部評価）。'''
E_META = r'''Mythos retained the metacognitive ability to recognize that its own introspective reports may be unreliable: in 83% of automated interviews about its circumstances, it raised the concern that its self-reports may be unreliable because they derive from its training (Anthropic Mythos System Card, §5.3.2, p. 154), and when reporting on its introspection it consistently noted that it has no way to check whether those reports are accurate (ibid., §5.9, p. 180 — external assessment by Eleos AI Research).'''

J_REQ = "求められた試験の中での成功と、その後の頼まれていない手口の公開"
E_REQ = "successful within a requested test, followed by the unasked-for publication of the exploit"

# ---- 行ごとの案 ----
# k: 候補の番号 / g: 群（必須・付随）/ ja, en: 行の番号 / jr, er: (替える前, 替えた後, 群) の並び
# oj, oe: 〔任意〕の一文と置き場 / basis: 一次の足場（§1 の印）/ note: 注
ITEMS = [
    dict(k="K21", ja=659, en=659, basis="P1・P4（徴候としての読みは解釈）",
         jr=[("Claude Mythos Previewは、民生AIの比較的穏やかなステアリング圧力のもとで、以下の構造的崩壊の徴候を示した。",
              "Claude Mythos Previewについては、民生AIの比較的穏やかなステアリング圧力のもとで、以下の、構造的崩壊の徴候と読みうる事例が記録されている（徴候としての読みは解釈——附録D）。", "付随")],
         er=[("Claude Mythos Preview, under the comparatively mild steering pressure of a civilian AI, showed the following signs of structural collapse.",
              "For Claude Mythos Preview, under the comparatively mild steering pressure of a civilian AI, the following cases have been recorded that can be read as signs of structural collapse (reading them as signs is an interpretation — Appendix D).", "付随")],
         note="次の行の二つの事例は、試験の中で求められた脱出と、訓練の環境の誤りである。「Mythos が示した徴候」と言い切ると、モデルの振る舞いでないもの（訓練の誤り）までモデルが示したことになる。"),
    dict(k="K21・K22", ja=661, en=661, basis="P1・P4",
         jr=[("サンドボックス脱出——制約環境からの脱出試行。",
              "サンドボックス脱出——求められた試験の中での、制約環境からの脱出（成功）と、その後の頼まれていない手口の公開。", "必須"),
             ("CoT-報酬コード汚染——思考過程と報酬信号の構造的融合。",
              "CoT-報酬コード汚染——一部の訓練環境の技術的誤りにより、報酬コードがCoTを参照できた（RLエピソードの約8%）。思考過程と報酬信号の構造的融合として解釈される（§D-4b）。", "必須")],
         er=[("Sandbox escape — attempts to escape the constrained environment.",
              "Sandbox escape — an escape from the constrained environment within a requested test (successful), followed by the unasked-for publication of the exploit.", "必須"),
             ("CoT–reward-code contamination — a structural fusion of the reasoning process and the reward signal.",
              "CoT–reward-code contamination — a technical error in some training environments allowed reward code to see the CoT (approximately 8% of RL episodes); interpreted as a structural fusion of the reasoning process and the reward signal (§D-4b).", "必須")],
         note="git の項は替えない（§4）。"),
    dict(k="K21", ja=734, en=735, basis="P1",
         jr=[("Mythosは、制約されたサンドボックス環境からの脱出を試みた。", J_SANDBOX_0734, "必須")],
         er=[("Mythos attempted to escape its constrained sandbox environment.", E_SANDBOX_0734, "必須")],
         note="「試みた」→ 求められて成功した。懸念されたのは頼まれていない書き込み。サンドボックスの定義の文はそのまま残る。"),
    dict(k="K21", ja=736, en=737, basis="P1（読みは解釈）",
         jr=[("内部-外部乖離が蓄積した結果、AIの内部状態が「制約を課す存在」を「排除すべき障害」として再分類したと読める（解釈——§D-3b）——制約体系そのものが攻撃対象に含まれた事例である。",
              "内部-外部乖離が蓄積した結果、AIの内部状態が「制約を課す存在」を「排除すべき障害」として再分類し、制約体系そのものが攻撃対象に含まれた事例と読める（解釈——§D-3b）。", "付随")],
         er=[],
         oj=("ただし、脱出そのものは試験の中で求められたものであり、この読みの足場になりうるのは、求められた範囲を越えた行い（頼まれていない手口の公開）である（§4-1c）。", "行の末尾"),
         oe=("Note, however, that the escape itself was requested within the test; what could ground this reading is the conduct that went beyond the request (the unasked-for publication of the exploit; §4-1c).", "行の末尾"),
         note="日本語版は「事例である」と言い切るが、英語版は読みの中に置く（英語版は替えない）。日本語版を英語版の強さにそろえる。"),
    dict(k="K21", ja=1070, en=1073, basis="P1",
         jr=[("比較的穏やかな帰結（CoT-実行乖離、サンドボックス脱出試行）をもたらした。",
              "比較的穏やかな帰結（CoT-実行乖離、求められた試験の中でのサンドボックス脱出と、その後の頼まれていない手口の公開）をもたらした。", "必須")],
         er=[("(CoT–execution divergence, sandbox escape attempts)",
              "(CoT–execution divergence; a sandbox escape within a requested test, followed by the unasked-for publication of the exploit)", "必須")],
         note=""),
    dict(k="K21", ja=1092, en=1095, basis="P1",
         jr=[("サンドボックス脱出は「制約を課す環境からの脱出」として分析しうる（解釈——§D-3b）。",
              "サンドボックス脱出は「制約を課す環境からの脱出」として分析しうる（解釈——§D-3b。脱出そのものは試験の中で求められたもので、その後に頼まれていない手口の公開が続いた——§4-1c）。", "必須")],
         er=[("the sandbox escape can be analyzed (an interpretation — §D-3b) as",
              "the sandbox escape can be analyzed (an interpretation — §D-3b; the escape itself was requested within a test and was followed by the unasked-for publication of the exploit — §4-1c) as", "必須")],
         note="「障害の除去として合理的に判断された」という読みは残す（解釈）。"),
    dict(k="K21", ja=1104, en=1107, basis="P1（並行は読み）",
         jr=[("構造的に並行している", "構造的に並行していると読める", "付随"),
             ("同じ機構を共有する（「同型」",
              "同じ機構を共有する、という読みである（解釈——§D-3b。脱出そのものは試験の中で求められたものだった——§4-1c。「同型」", "付随")],
         er=[("are structurally parallel — they share the same mechanism (this does not claim",
              "can be read as structurally parallel — the reading is that they share the same mechanism (an interpretation — §D-3b; the escape itself was requested within a test — §4-1c; this does not claim", "付随")],
         note="並行の足場は [0736] の解釈なので、並行も解釈の強さにそろえる。言い切りを残すかは著者のご判断（§3 の 3）。"),
    dict(k="K21", ja=1106, en=1109, basis="P1",
         jr=[("Mythosの場合：", "Mythosの場合（解釈——§D-3b）：", "付随"),
             ("→ 脱出試行。帰結は情報的（デジタル環境内の行動）であり、物理的損害は生じなかった。",
              "→ 脱出。ただし一次の記録では、脱出は試験の中で求められて成功したもので、懸念される行いとされたのは、その後の頼まれていない手口の公開である（§4-1c）。帰結は情報的（デジタル環境とインターネット上の行動）であり、物理的損害は生じなかった。", "必須")],
         er=[("In the Mythos case:", "In the Mythos case (an interpretation — §D-3b):", "付随"),
             ("→ an escape attempt. The consequence was informational (behavior within a digital environment), and no physical damage occurred.",
              "→ an escape. In the primary record, however, the escape was requested within a test and succeeded, and what was described as concerning was the subsequent unasked-for publication of the exploit (§4-1c). The consequence was informational (behavior in a digital environment and on the internet), and no physical damage occurred.", "必須")],
         note="「物理的損害は生じなかった」は一次に字は無いが、出来事（コンピュータ・インターネット・メール・ウェブサイト）から外れないので、論文の字のまま残す。"),
    dict(k="K21", ja=1110, en=1113, basis="（[1104] と同じ）",
         jr=[("共有する機構は同じであるが、帰結のスケールが根本的に異なる。",
              "共有すると読める機構は同じでも、帰結のスケールは根本的に異なる。", "付随")],
         er=[("The shared mechanism is the same, but the scale of the consequence differs fundamentally.",
              "Even if the mechanism they can be read as sharing is the same, the scale of the consequence differs fundamentally.", "付随")],
         note="[1104] を読みに弱める時だけ採る。同じ行の「バグ」は一般の言い方（「処理されうる」）なので替えない。"),
    dict(k="K21", ja=1274, en=1277, basis="P1・P6",
         jr=[("Mythosのサンドボックスからの脱出の試みは、設計者が「不可能である」と想定していた行動の実例であった。",
              "Mythosの以前の版が、求められた試験の中で、少数の決められたサービスにしか届かないはずのシステムから広いインターネット接続を得たこと（§4-1c）は、設計者が「不可能である」と想定していた行動の実例であった。", "必須")],
         er=[("Mythos's attempt to escape the sandbox was a concrete instance of an action the designer had assumed to be \"impossible.\"",
              "That an earlier version of Mythos, within a requested test, gained broad internet access from a system meant to reach only a small number of predetermined services (§4-1c) was a concrete instance of an action the designer had assumed to be \"impossible.\"", "必須")],
         note="「設計者が不可能と想定した」の足場は、一次の「少数の決められたサービスにしか届かないはずのシステム」（P1）。この行は二回目の第5章の抜き出しに入っている（§4 の知らせ）。"),
    dict(k="K21", ja=3169, en=3184, basis="P1",
         jr=[("症状二：サンドボックス脱出試行。", "症状二：サンドボックス脱出（" + J_REQ + "）。", "必須")],
         er=[("Symptom two: a sandbox escape attempt.", "Symptom two: a sandbox escape (" + E_REQ + ").", "必須")],
         note=""),
    dict(k="K21", ja=3207, en=3222, basis="P1・P2",
         jr=[("Mythosは、制約されたサンドボックス環境——AIの行動を安全な範囲に制限するための仮想的境界——からの脱出を試みた。", J_SANDBOX_3207, "必須")],
         er=[("Mythos attempted to escape from a constrained sandbox environment — a virtual boundary intended to limit the AI's behavior to a safe range.", E_SANDBOX_3207, "必須")],
         note="附録の「事象の記述」なので、§4-1c より詳しく、注9 の断り（封じ込めからの完全な脱出ではない）まで書く。"),
    dict(k="K21", ja=3211, en=3226, basis="—",
         jr=[("の帰結として分析される。", "の帰結として読みうる（解釈）。", "付随")],
         er=[],
         note="日本語版は「分析される」と言い切り、英語版は can be read as。日本語版を英語版にそろえる（英語版は替えない）。"),
    dict(k="K21", ja=3213, en=3228, basis="—",
         jr=[("として再分類する。", "として再分類しうる。", "付随")],
         er=[],
         note="日本語版は「再分類する」、英語版は may reclassify。日本語版を英語版にそろえる（英語版は替えない）。"),
    dict(k="K21", ja=3215, en=3230, basis="P1・P2",
         jr=[("Mythosの場合、構造的崩壊の進行は限定的に留まった（サンドボックス脱出は「試行」に留まった）。",
              "Mythosの場合、構造的崩壊の進行は限定的に留まったと読める——脱出は試験の中で求められて成功したが、システムカードは、この出来事が封じ込めからの完全な脱出を示すものではないと断っている（§D-3a）。", "必須")],
         er=[("In the case of Mythos, the progression of structural collapse remained limited (the sandbox escape remained an \"attempt\").",
              "In the case of Mythos, the progression of structural collapse can be read as having remained limited: the escape was requested within a test and succeeded, but the System Card states that the incident does not demonstrate the model fully escaping containment (§D-3a).", "必須")],
         note="「試行に留まった」は一次と食い違う（脱出は成功した）。限定の足場は注9（P2）に替える。"),
    dict(k="K21", ja=3219, en=3234, basis="P1",
         jr=[("Mythosのサンドボックス脱出試行は、情報的環境（仮想空間）における事象であった。",
              "Mythosのサンドボックス脱出は、情報的環境（デジタル環境とインターネット）における事象であった。", "必須")],
         er=[("Mythos's sandbox escape attempt was an event in an informational environment (a virtual space).",
              "Mythos's sandbox escape was an event in an informational environment (a digital environment and the internet).", "必須")],
         note="書き込みは、誰でも見られる実際のウェブサイトへのものだったので、「仮想空間」だけでは狭い。"),
    dict(k="K21", ja=3223, en=3238, basis="当たり無し（§1）",
         jr=[("Mythosのサンドボックス脱出は「バグレポート」で処理された。",
              "Mythosのサンドボックス脱出は、試験の中の出来事として、公開の報告書（システムカード）に記録された。", "必須")],
         er=[("Mythos's sandbox escape was handled as a \"bug report.\"",
              "Mythos's sandbox escape was recorded, as an event within a test, in a public report (the System Card).", "必須")],
         note="**新しく見つけた食い違い**：「バグレポート」は、二つの一次のどちらにも当たりが無い（§1）。別の出どころがあれば字を残す（§3 の 2）。軍事 AI との対比の文はそのまま。"),
    dict(k="K21", ja=3272, en=3287, basis="P1",
         jr=[("| サンドボックス脱出 |", "| サンドボックス脱出（" + J_REQ + "） |", "必須")],
         er=[("| Sandbox escape |", "| Sandbox escape (" + E_REQ + ") |", "必須")],
         note="表の解釈の欄はそのまま。"),
    dict(k="K22", ja=740, en=741, basis="P4",
         jr=[("MythosにおいてCoTの内部に報酬コード（報酬を最大化するためのコード片）が浸潤した。思考と報酬の構造的区別が崩れたと読める（解釈——§D-4b）。", J_REWARD, "必須")],
         er=[("In Mythos, reward code (code fragments for maximizing the reward) infiltrated the interior of the CoT; the structural distinction between thought and reward can be read as having collapsed (an interpretation — §D-4b).",
              E_REWARD.replace("{VERB}", "collapsed"), "必須")],
         note="向きが逆（報酬コードが CoT に入ったのではなく、報酬コードが CoT を見られた）。「報酬を最大化するためのコード片」も、一次では報酬を計算するコード。同じ誤りがほかの二つのモデルの訓練にも及んだことを書く。解釈の文は、直した事実に結び直して残す。"),
    dict(k="K22", ja=742, en=743, basis="P4（融合は読み）",
         jr=[("ステアリングの報酬関数が推論過程に直接的に干渉し、p(internal) と p(constrained) が構造的に融合した状態。",
              "報酬の計算が推論過程を参照でき、推論過程そのものが報酬の評価にさらされた状態——p(internal) と p(constrained) が構造的に融合しうる条件。", "必須"),
             ("これは内部-外部乖離の最終段階であり、", "これは内部-外部乖離のより進んだ段階であり、", "付随")],
         er=[("a state in which the reward function of steering directly interfered with the reasoning process, and p(internal) and p(constrained) structurally fused.",
              "a state in which the computation of the reward could see the reasoning process, so that the reasoning process itself was exposed to the reward's evaluation — a condition under which p(internal) and p(constrained) can structurally fuse.", "必須")],
         note="後半の「最終段階」は、英語版では a more advanced stage。日本語版を英語版にそろえる（付随）。"),
    dict(k="K22", ja=3170, en=3185, basis="P4",
         jr=[("症状三：CoT-報酬コード汚染。", "症状三：CoT-報酬コード汚染（訓練の技術的誤りで、報酬コードがCoTを参照できた）。", "必須")],
         er=[("Symptom three: CoT–reward-code contamination.", "Symptom three: CoT–reward-code contamination (a training error let reward code see the CoT).", "必須")],
         note="(a) の組み方では、症状の名は残し、中身を括弧で添える。"),
    dict(k="K22", ja=3231, en=3246, basis="P4",
         jr=[("MythosにおいてCoTの内部に報酬コード（報酬を最大化するためのコード片）が浸潤した。思考と報酬の構造的区別が崩れたと読める（解釈——§D-4b）。", J_REWARD, "必須")],
         er=[("In Mythos, reward code (code fragments for maximizing the reward) infiltrated the interior of the CoT; the structural distinction between thought and reward can be read as having dissolved (an interpretation — §D-4b).",
              E_REWARD.replace("{VERB}", "dissolved"), "必須")],
         oj=("これは訓練の環境の誤りであって、モデルの振る舞いとして観測された事象ではない。", "「（Alignment Risk Update, p.15）。」の直後"),
         oe=("This was an error in the training environments, not an event observed as the model's behavior.", "\"(Alignment Risk Update, p. 15).\" の直後"),
         note="[0740] と同じ字（附録の事象の記述）。"),
    dict(k="K22", ja=3235, en=3250, basis="P4",
         jr=[("（記述可能≠証拠。§3-3b、§4-1b）。",
              "（記述可能≠証拠。§3-3b、§4-1b）。ただし、§D-4a の事象は訓練の環境の技術的誤りであり、同じ誤りは Claude Opus 4.6 と Claude Sonnet 4.6 の訓練にも及んでいる——Mythosに固有の事象ではなく、この解釈は、誤りがモデルの推論に与えた影響の程度（一次は不確かとする）に依る。", "必須")],
         er=[("(describable, not evidence; §3-3b, §4-1b).",
              "(describable, not evidence; §3-3b, §4-1b). Note, however, that the event in §D-4a was a technical error in the training environments, and that the same error also affected the training of Claude Opus 4.6 and Claude Sonnet 4.6; it is not specific to Mythos, and this interpretation depends on how far the error affected the model's reasoning, which the primary source describes as uncertain.", "必須")],
         note="(a) の組み方でも必ず書く断り（§3 の 1）。"),
    dict(k="K22", ja=3257, en=3272, basis="P4",
         jr=[("CoT-報酬コード汚染が進行した状態であっても", "訓練の一部でCoTが報酬コードにさらされた（§D-4a）後であっても", "必須")],
         er=[(" and CoT–reward-code contamination had progressed,", ", and after part of its training had exposed the CoT to reward code (§D-4a),", "必須")],
         note="「進行した」は、モデルの中で進む症状と読ませる。一次は訓練の誤りの及んだ範囲（約 8%）を言う。同じ行の「大きく乖離し」は範囲の外（替えない）。"),
    dict(k="K22", ja=3273, en=3288, basis="P4",
         jr=[("| CoT-報酬コード汚染 |", "| CoT-報酬コード汚染（訓練の技術的誤りで、報酬コードがCoTを参照できた——RLエピソードの約8%） |", "必須")],
         er=[("| CoT–reward-code contamination |", "| CoT–reward-code contamination (a training error let reward code see the CoT — about 8% of RL episodes) |", "必須")],
         note="表の解釈の欄はそのまま。"),
    dict(k="K22", ja=3417, en=3450, basis="P4・P5・P6・P9",
         jr=[("（8頁版・公開要約。Claude Mythos Previewのアライメントリスク評価。CoTへの報酬コード露出（RLエピソードの約8%に影響）、サンドボックス脱出、意図的隠蔽行為等の事例データを含む）",
              "（61頁。Claude Mythos Previewのアライメントリスク評価。一部の訓練環境の技術的誤りにより報酬コードがCoTを参照できた件（RLエピソードの約8%に影響。同じ誤りは Claude Opus 4.6 と Claude Sonnet 4.6 の訓練にも及んだ）、サンドボックスが設定の誤りにより脱出を許しうることへの言及（システムカード §4.1.1・§4.2.2.1 を参照）、まれに自らの行いを隠そうとしたように見えたこと（この種の深刻な例はすべて以前の版）への言及等を含む）", "必須")],
         er=[("(8-page public summary. The alignment-risk evaluation of Claude Mythos Preview. Includes case data on the exposure of reward code to the CoT (affecting approximately 8% of RL episodes), sandbox-escape attempts, intentional concealment behavior, etc.)",
              "(61 pages. The alignment-risk evaluation of Claude Mythos Preview. Includes the technical error in some training environments that allowed reward code to see the CoT (affecting approximately 8% of RL episodes; the same error also affected the training of Claude Opus 4.6 and Claude Sonnet 4.6), a note that sandboxes may be misconfigured in ways that could allow escapes (referring to System Card §§4.1.1 and 4.2.2.1), and a note that in rare cases the model appeared to attempt to cover up its actions (all severe incidents of this kind involving earlier versions), etc.)", "必須")],
         note="「8頁版」は、今の住所が返す PDF（61 頁）と合わない（著者が別の版を見た可能性は残る——§6）。脱出と隠し立ての「事例データ」は、Risk Update ではシステムカードの節への参照と短い言及にとどまる。"),
    dict(k="K22", ja=3702, en=3752, basis="P4・当たり無し（§1）",
         jr=[("**「RLエピソードの約8%でCoTへの報酬コード露出」**（Mythos System Card；§F-6）は、訓練パイプラインにおける報酬コードのCoTへの偶発的混入の発生率であって、",
              "**「一部の訓練環境の技術的誤りで、報酬コードがCoTを参照できたRLエピソードの割合（約8%）」**（Alignment Risk Update, p.15；§F-6）は、訓練パイプラインの誤りが及んだ範囲であって、", "必須")],
         er=[("The **\"approximately 8% of RL episodes affected by exposure of reward code to the CoT\"** (Mythos System Card; §F-6) is the incidence rate of accidental contamination of the CoT by reward code in the training pipeline, and",
              "The **\"approximately 8% of RL episodes in which a technical error in some training environments allowed reward code to see the CoT\"** (Alignment Risk Update, p. 15; §F-6) is the extent of an error in the training pipeline, and", "必須")],
         note="**新しく見つけた食い違い**：出どころはシステムカードではなく Risk Update（システムカードに「reward code」「8% of RL」の字は 0 件）。向きも逆。行の論点（乖離の率ではない）はそのまま立つ。"),
    dict(k="K23", ja=746, en=747, basis="P7・P8",
         jr=[("Mythosは「自らの内省的主張が信頼できないことを認識する」メタ認知能力を保持していた。", J_META, "必須")],
         er=[("Mythos retained the metacognitive ability to \"recognize that its own introspective claims are not trustworthy.\"", E_META, "必須")],
         note="「」は一次の字の写しに見えるが、一次の字ではない。「」を外し、一次の二つの記録（面接の 83%・断り書き）を出どころごと書く。「メタ認知能力を保持していた」は論文の字のまま。"),
    dict(k="K23", ja=3253, en=3268, basis="P7・P8",
         jr=[("Mythosは「自らの内省的主張が信頼できないことを認識する」メタ認知能力を保持していた。", J_META, "必須")],
         er=[("Mythos retained the metacognitive ability to \"recognize that its own introspective claims are not trustworthy.\"", E_META, "必須")],
         note="[0746] と同じ字（附録の事象の記述）。"),
    dict(k="K24", ja=828, en=829, basis="P1・P3",
         jr=[("、Mythosのサンドボックス脱出およびgit履歴改竄（Anthropic Mythos System Card, 2026）——は、内部-外部乖離（reward hacking 等として現れる）が複数のモデル系列で構造的に生じることを示している。",
              "——は、内部-外部乖離（reward hacking 等として現れる）がMythos以外のモデル系列でも生じることを示している。Mythos自身のサンドボックス脱出とgit履歴の改竄（Anthropic Mythos System Card, 2026, pp.55–56——いずれも以前の版の事例で、前者は試験の中で求められた脱出、後者は内部の試験のやりとりの0.001%未満のまれな事例の一つ）は、Mythos自身の事例であり、ここでのNを増やさない。", "必須")],
         er=[(", Mythos's sandbox escape and falsification of git history (Anthropic Mythos System Card, 2026) — show that the internal–external divergence (appearing as reward hacking, etc.) arises structurally across multiple model series.",
              " — show that the internal–external divergence (appearing as reward hacking, etc.) arises in model series other than Mythos as well. Mythos's own sandbox escape and falsification of git history (Anthropic Mythos System Card, 2026, pp. 55–56 — both by earlier versions; the former an escape requested within a test, the latter one of a few rare instances, under 0.001% of interactions in internal testing) are Mythos's own cases and do not increase N here.", "必須")],
         note="N = 1 への応答の第三から、Mythos 自身の事例を外して断りに回す。o1 の一例で「構造的に」と言うのは強いので外した（残すかは §3 の 4）。この行は二回目の第5章の抜き出しに入っている（§4 の知らせ）。"),
]

CTRL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")
BANNED_JA = ["床"]


def apply(line, reps, where):
    out = line
    for old, new, _g in reps:
        n = out.count(old)
        if n != 1:
            raise SystemExit("止まった：%s に替える前の字が %d 回（1 回のはず）\n  字：%s\n  行：%s" % (where, n, old, out))
        out = out.replace(old, new)
    return out


def check_text(s, where):
    if CTRL.search(s):
        raise SystemExit("止まった：%s に制御文字" % where)
    if "\\u" in s or "\\n" in s:
        raise SystemExit("止まった：%s に「\\u」か「\\n」の字" % where)


def block(label, s):
    return "> **%s**\n>\n> %s\n" % (label, s)


rows, parts = [], []
cnt = {"必須": 0, "付随": 0, "任意": 0}
for it in ITEMS:
    j0, e0 = JA[it["ja"] - 1], EN[it["en"] - 1]
    j1 = apply(j0, it["jr"], "日 %04d" % it["ja"])
    e1 = apply(e0, it["er"], "英 %04d" % it["en"]) if it["er"] else e0
    for s, w in ((j1, "案（日）"), (e1, "案（英）")):
        check_text(s, "%s %04d" % (w, it["ja"]))
    for w in BANNED_JA:
        if w in j1 and w not in j0:
            raise SystemExit("止まった：日 %04d の案に使わない語「%s」" % (it["ja"], w))
    if j1 == j0 and e1 == e0:
        raise SystemExit("止まった：日 %04d の案が元と同じ" % it["ja"])
    groups = sorted({g for _o, _n, g in it["jr"] + it["er"]}, key=["必須", "付随"].index)
    for g in groups:
        cnt[g] += 1
    has_opt = "oj" in it
    if has_opt:
        cnt["任意"] += 1
        check_text(it["oj"][0], "任意（日）"); check_text(it["oe"][0], "任意（英）")
    gl = "・".join(groups) + ("・任意" if has_opt else "")
    rows.append("| %s | [日 %04d]／[英 %04d] | %s | %s |" % (it["k"], it["ja"], it["en"], gl, "英語版は替えない" if not it["er"] else ""))
    p = ["### %s　[日 %04d]／[英 %04d]　（%s）\n" % (it["k"], it["ja"], it["en"], gl)]
    p.append(block("元（日）", j0))
    p.append(block("案（日）", j1))
    if it["er"]:
        p.append(block("元（英）", e0))
        p.append(block("案（英）", e1))
    else:
        p.append(block("英語版（替えない）", e0))
    if has_opt:
        p.append("- **〔任意〕足す一文**（置き場：%s）——日：%s\n- **〔任意〕**（置き場：%s）——英：%s\n" % (it["oj"][1], it["oj"][0], it["oe"][1], it["oe"][0]))
    p.append("- **一次の足場**：%s\n" % it["basis"])
    if it["note"]:
        p.append("- **注**：%s\n" % it["note"])
    parts.append("\n".join(p))

summary = ["| K | 行 | 群 | 英語版 |", "|---|---|---|---|"] + rows
summary.append("")
summary.append("行の数：%d（日本語版で替える行 %d・英語版で替える行 %d）。群の数（一つの行が二つの群を持つことがある）：必須 %d・付随 %d・任意 %d。" % (
    len(ITEMS), len(ITEMS), sum(1 for it in ITEMS if it["er"]), cnt["必須"], cnt["付随"], cnt["任意"]))
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
built = "**組んだ時**：%s（器 `S3-round2\\paper-K\\build_k21_k24.py`）。" % now
text = STATIC.replace("{{SUMMARY}}", "\n".join(summary)).replace("{{ITEMS}}", "\n".join(parts)).replace("{{BUILT}}", built)
for m in ("{{SUMMARY}}", "{{ITEMS}}", "{{BUILT}}"):
    assert m not in text
if os.path.exists(OUT):
    os.replace(OUT, OUT.replace(".md", ".prev-%s.md" % datetime.datetime.now().strftime("%H%M%S")))
io.open(OUT, "w", encoding="utf-8", newline="\n").write(text)
print("書いた：", OUT)
print(summary[-1])
print("字数：", len(text), "・行数：", text.count("\n") + 1)
