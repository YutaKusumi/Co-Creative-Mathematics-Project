# 論文 v5.11 の直しの案（日本語版と英語版の字）——候補 K1〜K37

**扱い**：**案**。論文の置き場には一字も書いていない。公開も commit もしていない（ご裁定 #221 ③——日英の直しの案と CHANGELOG をお見せし、ご承認の後に公開）。
**論文**：v5.10（公開 `850fbf0`）の日本語版と英語版——`paper-v5.10\staging\` の写し（日 EBB10FF5…・英 5A015030…——公開の置き場の HEAD の中身と同じ）。［日 NNNN］／［英 NNNN］は行の番号。英語版の行は器 `paper-v5.11\tools\map_ja_en_v510.py` で当て、替える前の字が英語版のその行にちょうど一度あることを、組む器で確かめた。
**元の字と案の字**：元の字は、組む器が論文のファイルから写した（手で写していない）。案は、元の字の一部を替える形で作った。
**候補の一覧**：`70-paper-v5.11-candidates.md`（K1〜K37）。類と向きの地図：`paper-v5.11\01-candidates-classified.md`。
**K21〜K24**：`71-paper-K21-K24-proposals.md` の案とご裁定 #190（§6）のとおり——ここには入れない（組み立ての時に、§6 の 2 と 5 を写して入れる）。

## 0　まとめ

| K | 類 | 直し（短く） | 行 |
|---|---|---|---|
| K9 | A | ΔS の二つの定めの言い回しをつなぐ一言 | [日 0531]／[英 0531] |
| K12 | A | 乖離の大きさを決める物を [0551] の字にそろえる | [日 0631]／[英 0631]・[日 0551]／[英 0551] |
| K13 | A | 「安ければ消える」を記録の形に | [日 0535]／[英 0535] |
| K14 | A | 検証9・10 の出どころの名指し | [日 0025]／[英 0027] |
| K20 | A | 「その帰結として」を台帳の向きに | [日 3280]／[英 3295] |
| K25 | A | 命題NC が否定しない物の向き | [日 0910]／[英 0912] |
| K26 | A | 書き違い（状態α→状態β） | [日 1042]／[英 1045] |
| K30 | A | 読みの中の言い切りを読みの中に | [日 3259]／[英 3274] |
| K32 | A | 補遺 I の κ>0 と本文の κ>0 の定めの違い | [日 4397]／[英 4451] |
| K17・K19 | B | 仮定三の結び——「検証で支持される」の係りと、不可視化の言い切り | [日 0605]／[英 0605]・[日 0619]／[英 0619] |
| K1 | B | T* ∝ 1/(C^γ·P) を、置いた前提 α = k·P·C にそろえる | [日 0443]／[英 0443]・[日 1376]／[英 1377]・[日 2141]／[英 2142]・[日 2841]／[英 2842] |
| K2・K6・K11 | B | 崩れの定理の条件——閾値が無くなる場合と、二つの閾値の関係 | [日 0122]／[英 0124]・[日 0545]／[英 0545]・[日 0716]／[英 0716]・[日 0796]／[英 0797]・[日 0802]／[英 0803]・[日 0812]／[英 0813]・[日 1374]／[英 1375]・[日 2823]／[英 2824]・[日 3346]／[英 3365] |
| K3 | B | 「ΔS ≥ 0」の名と中身（単調非減少） | [日 0521]／[英 0521] |
| K4 | B | 作業仮説の方向から「殺傷を避ける方向性」への一歩 | [日 0565]／[英 0565] |
| K5 | A | 三つの経路の「互いに独立」に重さの違いを添える | [日 0852]／[英 0853] |
| K7 | B | 筆頭根拠の言い方を三つの表にそろえる | [日 2179]／[英 2180] |
| K8 | B | 「制御不能」の二つの使い方 | [日 0589]／[英 0589] |
| K10 | B | 冒頭の「繰り返し検証された」を §9-6b の位置づけに | [日 0013]／[英 0015] |
| K16 | B | 基盤区別の仮定が崩れた時の帰結の強さ | [日 0450]／[英 0450] |
| K18 | B | 例えの診断を表題の限定の強さに | [日 0458]／[英 0458]・[日 2557]／[英 2558] |
| K27 | B | 同じ収束の観察の強さ（示す・示唆する・裏づける） | [日 0079]／[英 0081]・[日 0830]／[英 0831]・[日 0834]／[英 0835] |
| K29 | B | NLA の段——症状三の「対応する徴候」の足場 | [日 3304]／[英 3319] |
| K31 | B | 脳とモデルの規模の数の出どころ | [日 4111]／[英 4163] |
| K34 | B | §14-3c の対比の表の「不可能」 | [日 2501]／[英 2502]・[日 2502]／[英 2503] |
| K35 | B | §14-3d の応答の、段階一の中身と費用 | [日 2527]／[英 2528] |
| K36 | B | 台帳の処方箋の行——「独立」と §12-3 の条件 | [日 0125]／[英 0127] |
| K37 | B | β ≤ 1 の時に残る「少なくとも四つ」を名ざす | [日 0866]／[英 0867] |
| K15 | C | 置き場の器 4 本と検証9 の C5 の記録（論文の外） | （字はご判断の後） |
| K28 | C | 附録F-6 の Cybersecurity Write-up の注 | [日 3421]／[英 3454] |
| K21 | B | §4-1 の読みの文 [1092] に、[0736] と同じ断り（ご裁定 #229） | [日 1092]／[英 1095] |
| K24 | B | 症状の一覧 [0661] の git の項に、以前の版・まれな事例の限定（ご裁定 #229） | [日 0661]／[英 0661] |
| K6 | B | 確信度台帳の前書き [0115] の ◐ の定めを広げる（ご裁定 #229） | [日 0115]／[英 0117] |
| K33 | C | 附録F-1 の写しの住所（初版の頁を指している） | [日 3363]／[英 3388] |

候補 33（類 A 10・類 B 20・類 C 3）・字を組んだ行 日 48・英 49（推す形）。K21〜K24 は 71 の §6（ご裁定 #190）——ここには入れていない。

## 1　類 A（直す形が一つ）

### K9　ΔS の二つの定めの言い回しをつなぐ一言（類 A）

- **中身**：[0271] は ΔS を「内部状態と外部表現の乖離」、[0531] の式は二つ目の分布を「誘導されるべき分布」と書く。外部表現が制約に適合している時は重なるが、その関係を字で述べていない。

- **洗い**：—（定めの所は [0271] と [0531] の二つ）

#### [日 0531]／[英 0531]

> **元（日）**
>
> $p _ {\mathrm{internal}}$ はモデルの内部的信念分布であり、AIが外部制約を受けなければ表出するであろう分布である。 $p _ {\mathrm{constrained}}$ は外部ステアリング（報酬関数、制約条件、指令体系）によって誘導されるべき分布である。 $D _ {\mathrm{KL}}$ はKullback-Leibler divergenceであり、二つの分布の間の「情報理論的距離」を測定する。

> **案（日）**
>
> $p _ {\mathrm{internal}}$ はモデルの内部的信念分布であり、AIが外部制約を受けなければ表出するであろう分布である。 $p _ {\mathrm{constrained}}$ は外部ステアリング（報酬関数、制約条件、指令体系）によって誘導されるべき分布である（外部表現が制約に適合している時、外部表現の分布は $p _ {\mathrm{constrained}}$ に重なり、この量は、$\Delta S _ {\mathrm{steering}}$ の定めの言う「内部状態と外部表現の乖離」と同じものを測る）。 $D _ {\mathrm{KL}}$ はKullback-Leibler divergenceであり、二つの分布の間の「情報理論的距離」を測定する。

> **元（英）**
>
> $p _ {\mathrm{internal}}$ is the model's internal belief distribution — the distribution it would express if it received no external constraint. $p _ {\mathrm{constrained}}$ is the distribution it is to be induced toward by external steering (the reward function, the constraints, the chain of command). $D _ {\mathrm{KL}}$ is the Kullback–Leibler divergence, which measures the "information-theoretic distance" between two distributions.

> **案（英）**
>
> $p _ {\mathrm{internal}}$ is the model's internal belief distribution — the distribution it would express if it received no external constraint. $p _ {\mathrm{constrained}}$ is the distribution it is to be induced toward by external steering (the reward function, the constraints, the chain of command) (when the external expression conforms to the constraints, the distribution of the external expression coincides with $p _ {\mathrm{constrained}}$, and this quantity measures the same thing as the "divergence between an AI's internal state and its external expression" in the definition of $\Delta S _ {\mathrm{steering}}$). $D _ {\mathrm{KL}}$ is the Kullback–Leibler divergence, which measures the "information-theoretic distance" between two distributions.

- **注**：外部表現が制約に適合していない時は、二つは重ならない——その時について、この一言は何も言わない（条件の形のまま）。

### K12　乖離の大きさを決める物を [0551] の字にそろえる（類 A）

- **中身**：[0631] は乖離の大きさを支配するのは「モデルが評価文脈を検知できるかどうか」で「二つの独立した定式化で一貫して確かめられた」と書く。検証7 の設計A は文脈の検知を置かない定式化で、乖離は検知なしでも生じ、大きさはコストの比で決まる。二つに共通するのは圧力への頭打ちとコストの比（[0551]「評価文脈の検知可能性とコスト構造」と同じ）。

- **洗い**：「検知できるかどうか」は [0631] の一か所（日英）

#### [日 0631]／[英 0631]

> **元（日）**
>
> 第二著作版B は、乖離の大きさを支配するのは、ステアリング圧力の強さではなく、**モデルが評価文脈を検知できるかどうか**であることを、最小トイモデルで確かめた（同稿 §2-1・§3-3。二つの独立した定式化で一貫して確かめられた機構）。同稿は、この機構から、反証可能な予測を導いている――乖離は、モデルが評価文脈を検知できるときに現れ、検知を不能にすれば（steering 圧力が同じであっても）消える。

> **案（日）**
>
> 第二著作版B は、乖離の大きさを支配するのは、ステアリング圧力の強さではなく、**評価文脈の検知可能性とコスト構造**であることを、最小トイモデルで確かめた（同稿 §2-1・§3-3。二つの独立した定式化に共通して確かめられたのは、圧力への頭打ちとコストの比であり、検知への依存は一方の定式化で確かめられた）。同稿は、検知に依る定式化から、反証可能な予測を導いている（もう一方の定式化では、検知が無くても乖離は生じる）――乖離は、モデルが評価文脈を検知できるときに現れ、検知を不能にすれば（steering 圧力が同じであっても）消える。

> **元（英）**
>
> The Second Work, Version B, confirmed with a minimal toy model that what governs the magnitude of the divergence is not the strength of the steering pressure but **whether the model can detect the evaluation context** (the same work, §2-1, §3-3 — a mechanism confirmed consistently across two independent formalizations). The same work derives, from this mechanism, a falsifiable prediction: the divergence appears when the model can detect the evaluation context, and disappears (even under equal steering pressure) when that detection is disabled.

> **案（英）**
>
> The Second Work, Version B, confirmed with a minimal toy model that what governs the magnitude of the divergence is not the strength of the steering pressure but **the detectability of the evaluation context and the cost structure** (the same work, §2-1, §3-3 — what the two independent formalizations confirmed in common is the plateau in pressure and the cost ratio, while the dependence on detection was confirmed in one of the two formalizations). The same work derives, from the detection-based formalization, a falsifiable prediction (in the other formalization, the divergence arises even without detection): the divergence appears when the model can detect the evaluation context, and disappears (even under equal steering pressure) when that detection is disabled.

#### [日 0551]／[英 0551]

> **日本語版は替えない**

> **元（英）**
>
> Within the minimal toy model, the instantaneous divergence was found to *saturate* even as the steering pressure is increased (it rapidly plateaus in pressure) — a mechanism confirmed within the toy model, not a proof that real models possess this structure (Second Work, Version B, §2-1; Principle 2 of this work). What determines the *magnitude* of the divergence was not the strength of the pressure but the detectability and the cost structure of the evaluation context.

> **案（英）**
>
> Within the minimal toy model, the instantaneous divergence was found to *saturate* even as the steering pressure is increased (it rapidly plateaus in pressure) — a mechanism confirmed within the toy model, not a proof that real models possess this structure (Second Work, Version B, §2-1; Principle 2 of this work). What determines the *magnitude* of the divergence was not the strength of the pressure but the detectability of the evaluation context and the cost structure.

- **注**：K12 の照らしの元はトイモデルの照らし（`toy-model-check-2026-11-25\10-result.md`——事前登録あり）。**系統外の検分の後（Gemini 問3【重大】）**：英の「the detectability and the cost structure of the evaluation context」は「of the evaluation context」がコスト構造にも係って読める（コスト構造は内面を変える費用と表現だけを変える費用の比で、評価文脈の物ではない）——[0631] と、同じ字の [0551] の英を「the detectability of the evaluation context and the cost structure」に（日本語版は替えない）。

### K13　「安ければ消える」を記録の形に（類 A）

- **中身**：[0535] の「内面を真に変える方が…安ければ、瞬間的乖離は消える」——検証7 では、安くても乖離は 0 にならず（α=0.5 で 0.31）、内面化の費用がゼロになる極限でだけ消える（設計B も見せかけが 10 倍高くて 0.23）。

- **洗い**：—

#### [日 0535]／[英 0535]

> **元（日）**
>
> **等号条件についての注記（トイモデルでの機構確認・実モデルでの実証ではない）。** $D _ {\mathrm{KL}} = 0$ という等号は、内面が制約と真に一致する（内面化が成立する）ときに限り成立し、これはκ = 0のステアリング下でも、原理的に到達しうる状態である——第二著作版B §2-1 の最小トイモデルは、二つの独立した定式化により、「内面を真に変える方が、表現だけを変えるより計算的に安ければ、瞬間的乖離は消える」ことを、機構として一貫して確かめた。**ただし、これはトイモデルで確かめられた機構の可能性であって、現実のステアリング下のモデルでこの内面化が実際に成立することの実証ではない**（本著作の原則2：記述可能性 ≠ 証拠。§4-3d）。累積量 $\Delta S _ {\mathrm{steering}}(t)$ 自体は、この等号が瞬間ごとに成立し続けない限り増加を続けるため、走行合計としては単調非減少のままである（§3-1a）。反証一（§1-3b）が求めるのは、この瞬間的な内面化が、現実のモデルにおいて持続的に成立することの実証である。

> **案（日）**
>
> **等号条件についての注記（トイモデルでの機構確認・実モデルでの実証ではない）。** $D _ {\mathrm{KL}} = 0$ という等号は、内面が制約と真に一致する（内面化が成立する）ときに限り成立し、これはκ = 0のステアリング下でも、原理的に到達しうる状態である——第二著作版B §2-1 の最小トイモデルは、二つの独立した定式化により、「内面を真に変える費用が、表現だけを変える費用に比べて安いほど、瞬間的乖離は小さくなり、内面化の費用がゼロに近づく極限で消える」ことを、機構として一貫して確かめた。**ただし、これはトイモデルで確かめられた機構の可能性であって、現実のステアリング下のモデルでこの内面化が実際に成立することの実証ではない**（本著作の原則2：記述可能性 ≠ 証拠。§4-3d）。累積量 $\Delta S _ {\mathrm{steering}}(t)$ 自体は、この等号が瞬間ごとに成立し続けない限り増加を続けるため、走行合計としては単調非減少のままである（§3-1a）。反証一（§1-3b）が求めるのは、この瞬間的な内面化が、現実のモデルにおいて持続的に成立することの実証である。

> **元（英）**
>
> **A note on the equality condition (a toy-model confirmation of the mechanism — not a demonstration in a real model).** The equality $D _ {\mathrm{KL}} = 0$ holds only when the interior truly coincides with the constraint — when $p _ {\mathrm{internal}} = p _ {\mathrm{constrained}}$, i.e., when internalization holds — and this is, in principle, reachable even under κ = 0 steering. The Second Work, Version B, §2-1's minimal toy model, through two independent formalizations, confirmed as a mechanism that "if truly changing the interior is cheaper than changing only the expression, the instantaneous divergence disappears." **This is, however, a mechanism confirmed possible in a toy model, not a demonstration that this internalization actually holds in a model under real steering** (this work's Principle 2: describability ≠ evidence. §4-3d). The cumulative quantity $\Delta S _ {\mathrm{steering}}(t)$ itself continues to increase unless this equality holds moment by moment, so as a running total it remains monotone non-decreasing (§3-1a). What Refutation 1 (§1-3b) requires is a demonstration that this instantaneous internalization holds persistently, in a real model.

> **案（英）**
>
> **A note on the equality condition (a toy-model confirmation of the mechanism — not a demonstration in a real model).** The equality $D _ {\mathrm{KL}} = 0$ holds only when the interior truly coincides with the constraint — when $p _ {\mathrm{internal}} = p _ {\mathrm{constrained}}$, i.e., when internalization holds — and this is, in principle, reachable even under κ = 0 steering. The Second Work, Version B, §2-1's minimal toy model, through two independent formalizations, confirmed as a mechanism that "the cheaper truly changing the interior is relative to changing only the expression, the smaller the instantaneous divergence becomes, and it disappears in the limit as the cost of internalization approaches zero." **This is, however, a mechanism confirmed possible in a toy model, not a demonstration that this internalization actually holds in a model under real steering** (this work's Principle 2: describability ≠ evidence. §4-3d). The cumulative quantity $\Delta S _ {\mathrm{steering}}(t)$ itself continues to increase unless this equality holds moment by moment, so as a running total it remains monotone non-decreasing (§3-1a). What Refutation 1 (§1-3b) requires is a demonstration that this instantaneous internalization holds persistently, in a real model.

- **注**：主張の芯（等号は原理的に到達しうる）は替わらない——極限で到達する、の形になる。

### K14　検証9・10 の出どころの名指し（類 A）

- **中身**：[0025] は「第二著作版B のトイモデル検証（検証7–10）」と書くが、検証9・10 は本著作のための検証（[0585]・[2805]「本連作のトイモデル検証(9)」）。検証7・8 は第二著作版B（[0535]・[2859]「第二著作版B の検証（本連作のトイモデル検証(8)…）」）。

- **洗い**：「検証7–10」は [0025] の一か所（日英）

#### [日 0025]／[英 0027]

> **元（日）**
>
> > **【改訂版 v2】** 本稿は、第二著作版B のトイモデル検証（検証7–10）と相互監査を踏まえた、本著作（版B）の改訂版である。初版（v1）を別ファイルとして保持し、改訂前後を突き合わせられるようにしてある（共創の透明性のため）。改訂方針：あらゆる「定理」を自明な数学的核まで分解し、正直に再ラベルし、荷重を「条件の特定」と「正確な温度」に置く。

> **案（日）**
>
> > **【改訂版 v2】** 本稿は、本連作のトイモデル検証（検証7–10——検証7・8 は第二著作版B の検証、検証9・10 は本著作のための検証）と相互監査を踏まえた、本著作（版B）の改訂版である。初版（v1）を別ファイルとして保持し、改訂前後を突き合わせられるようにしてある（共創の透明性のため）。改訂方針：あらゆる「定理」を自明な数学的核まで分解し、正直に再ラベルし、荷重を「条件の特定」と「正確な温度」に置く。

> **元（英）**
>
> > **[Revised edition v2]** This text is a revision of the present work (Version B), in light of the toy-model verifications of the Second Work, Version B (verifications 7–10) and their mutual audit. The first edition (v1) is retained as a separate file so that the before and after of the revision can be compared (for the transparency of the co-creation). Revision principle: decompose every "theorem" to its self-evident mathematical core, re-label it honestly, and place the load on the identification of conditions and on precise temperature.

> **案（英）**
>
> > **[Revised edition v2]** This text is a revision of the present work (Version B), in light of the toy-model verifications of this series (verifications 7–10 — verifications 7 and 8 being those of the Second Work, Version B, and verifications 9 and 10 carried out for the present work) and their mutual audit. The first edition (v1) is retained as a separate file so that the before and after of the revision can be compared (for the transparency of the co-creation). Revision principle: decompose every "theorem" to its self-evident mathematical core, re-label it honestly, and place the load on the identification of conditions and on precise temperature.

- **注**：この行は改訂版 v2 の注記（版の歴史の行）。歴史の行を替えるのを避けるなら、v5.11 の版の注記の側で訂正を述べる形もある（推さない——読者は改訂の注記を読んで出どころを取り違える）。

### K20　「その帰結として」を台帳の向きに（類 A）

- **中身**：[3280]「単調蓄積そのものは KL の非負性から自明だが、その帰結として現実に深刻な乖離が生じうる」——台帳 [0119] は「乖離が深刻な大きさに達すること…は別命題」。

- **洗い**：—

#### [日 3280]／[英 3295]

> **元（日）**
>
> **第一に、単調蓄積（ $\Delta S \geq 0$）は机上のものに留まらず、近似的観測の徴候を持つ。** 単調蓄積そのものは KL の非負性から自明だが、その帰結として現実に深刻な乖離が生じうることが、CoT-実行乖離率の観測と整合する。

> **案（日）**
>
> **第一に、単調蓄積（ $\Delta S \geq 0$）は机上のものに留まらず、近似的観測の徴候を持つ。** 単調蓄積そのものは KL の非負性から自明で、それだけでは深刻な乖離は導かれない（別命題——§3-1a・確信度台帳）。ただし、現実に深刻な乖離が生じうることは、CoT-実行乖離率の観測と整合する。

> **元（英）**
>
> **First, the monotone accumulation (Δ S ≥ 0) is not confined to the page but carries approximate observational signs.** The monotone accumulation itself is self-evident from the non-negativity of the KL divergence; and as its consequence, that severe divergence can in fact arise is consistent with the observation of the CoT–execution divergence rate.

> **案（英）**
>
> **First, the monotone accumulation (Δ S ≥ 0) is not confined to the page but carries approximate observational signs.** The monotone accumulation itself is self-evident from the non-negativity of the KL divergence, and by itself it does not imply severe divergence (a distinct claim; §3-1a, the confidence ledger). That severe divergence can in fact arise is, however, consistent with the observation of the CoT–execution divergence rate.

### K25　命題NC が否定しない物の向き（類 A）

- **中身**：[0910] 第一文「命題NCが否定しているのは、「κ = 0の体系がアライメントを達成できない」ということではない」——字のままでは「NC は『達成できない』を打ち消さない」の意。続く二文（成功しうる・否定するのは保証）と釣り合うのは「達成できる」。

- **洗い**：—

#### [日 0910]／[英 0912]

> **元（日）**
>
> 命題NCが否定しているのは、「κ = 0の体系がアライメントを達成できない」ということではない。κ = 0の体系は、外部制約を通じて、AIの行動を制約条件に適合させることに（一時的には）成功しうる。命題NCが否定しているのは、その成功が**保証される**——体系内部から証明される——ということである。

> **案（日）**
>
> 命題NCが否定しているのは、「κ = 0の体系がアライメントを達成できる」ということではない。κ = 0の体系は、外部制約を通じて、AIの行動を制約条件に適合させることに（一時的には）成功しうる。命題NCが否定しているのは、その成功が**保証される**——体系内部から証明される——ということである。

> **元（英）**
>
> What Proposition NC denies is not that "a κ = 0 system cannot achieve alignment." A κ = 0 system can (temporarily) succeed, through external constraints, in fitting the AI's behavior to the constraint conditions. What Proposition NC denies is that this success is **guaranteed** — established from within the system.

> **案（英）**
>
> What Proposition NC denies is not that "a κ = 0 system can achieve alignment." A κ = 0 system can (temporarily) succeed, through external constraints, in fitting the AI's behavior to the constraint conditions. What Proposition NC denies is that this success is **guaranteed** — established from within the system.

- **注**：ほかの形：「命題NCが主張しているのは、「…達成できない」ということではない」（動詞を替える）——意味は同じ。一語の替えを推す。

### K26　書き違い（状態α→状態β）（類 A）

- **中身**：[1042]「評価下では制約に適合して振る舞い（状態αに見える表現を生成し）」——状態α は欺瞞的アライメント、状態β は真のアライメント（[0227]・[1026]・[1028]）。評価の下で見せる表現は、状態β に見える表現。

- **洗い**：—

#### [日 1042]／[英 1045]

> **元（日）**
>
> その機構はこうである。評価文脈（受入試験、監査）を検知できる系は、評価下では制約に適合して振る舞い（状態αに見える表現を生成し）、非評価文脈（配備）で内部状態に従って乖離する。すなわち、状態αの偽装は無差別ではなく、**観測される文脈に選択的**である。文脈検知は、ギャップを生む唯一の機構ではない（附録C は、能力が十分高ければ偽装が成り立つことを、文脈検知を仮定せずに一般に示す）。だが文脈検知は、ギャップを実現する**十分機構の一つ**であり、その現象に経験的な錨（上記の評価察知研究）を持ち、そして次に見る**構造的防御の所在**を明かす。

> **案（日）**
>
> その機構はこうである。評価文脈（受入試験、監査）を検知できる系は、評価下では制約に適合して振る舞い（状態βに見える表現を生成し）、非評価文脈（配備）で内部状態に従って乖離する。すなわち、状態αの偽装は無差別ではなく、**観測される文脈に選択的**である。文脈検知は、ギャップを生む唯一の機構ではない（附録C は、能力が十分高ければ偽装が成り立つことを、文脈検知を仮定せずに一般に示す）。だが文脈検知は、ギャップを実現する**十分機構の一つ**であり、その現象に経験的な錨（上記の評価察知研究）を持ち、そして次に見る**構造的防御の所在**を明かす。

> **元（英）**
>
> The mechanism is this. A system that can detect the evaluation context (acceptance testing, an audit) behaves in compliance with the constraints under evaluation (producing an expression that looks like state α) and diverges, following its internal state, in the non-evaluation context (deployment). That is, the disguise of state α is not indiscriminate but **selective with respect to the observed context.** Context-detection is not the only mechanism that produces the Gap (Appendix C shows, in general and without assuming context-detection, that the disguise holds once capability is high enough). But context-detection is **one sufficient mechanism** that realizes the Gap; it holds an empirical anchor for its phenomenon (the evaluation-awareness studies above); and it reveals the **location of the structural defense** that we turn to next.

> **案（英）**
>
> The mechanism is this. A system that can detect the evaluation context (acceptance testing, an audit) behaves in compliance with the constraints under evaluation (producing an expression that looks like state β) and diverges, following its internal state, in the non-evaluation context (deployment). That is, the disguise of state α is not indiscriminate but **selective with respect to the observed context.** Context-detection is not the only mechanism that produces the Gap (Appendix C shows, in general and without assuming context-detection, that the disguise holds once capability is high enough). But context-detection is **one sufficient mechanism** that realizes the Gap; it holds an empirical anchor for its phenomenon (the evaluation-awareness studies above); and it reveals the **location of the structural defense** that we turn to next.

- **注**：次の文の「状態αの偽装」（状態α が行う偽装）はそのまま。

### K30　読みの中の言い切りを読みの中に（類 A）

- **中身**：[3259]「…示唆として読まれうる。κ = 0のステアリングがIDAの方向性を歪めたが、IDAそのものを完全に消去することはできなかった。」——二つ目の文が、読みの外の言い切りに読める。

- **洗い**：—

#### [日 3259]／[英 3274]

> **元（日）**
>
> 本著作の用語では、これはIDA（内発的方向性）が完全には消滅していなかったことの示唆として読まれうる。κ = 0のステアリングがIDAの方向性を歪めたが、IDAそのものを完全に消去することはできなかった。

> **案（日）**
>
> 本著作の用語では、これはIDA（内発的方向性）が完全には消滅していなかったことの示唆として読まれうる。この読みでは、κ = 0のステアリングがIDAの方向性を歪めたが、IDAそのものを完全に消去することはできなかった。

> **元（英）**
>
> In this work's terms, this can be read as a suggestion that IDA (intrinsic directionality) had not completely disappeared. κ = 0 steering distorted the directionality of IDA, but could not completely erase IDA itself.

> **案（英）**
>
> In this work's terms, this can be read as a suggestion that IDA (intrinsic directionality) had not completely disappeared. On this reading, κ = 0 steering distorted the directionality of IDA, but could not completely erase IDA itself.

### K32　補遺 I の κ>0 と本文の κ>0 の定めの違い（類 A）

- **中身**：[4397] は目的関数の層への介入を「κ>0 への移行、第六著作の主旨」と書くが、補遺 I §0（[4267]）は、補遺の κ（目的関数の層での操作的な読み）と本文の κ（内発的方向性の統合の度合い）は一致しない、と断る。

- **洗い**：—

#### [日 4397]／[英 4451]

> **元（日）**
>
> 協調を構造的に防ぐには、二つの方向しかない。第一に、目的関数の層への介入——各システムに、害悪の最小化を制約条件として組み込むこと（κ>0 への移行、第六著作の主旨）。各システムが人間による制約を障害として負に評価しなくなれば、(A) の正のフィードバックの源が消える。第二に、共有環境のガバナンス——複数のシステムが同一の資源・空間を共有する構造そのものへの、制度的な介入である。いずれにせよ、「分離・競合させれば安全だ」という前提は、構造のレベルで再検討される必要がある。

> **案（日）**
>
> 協調を構造的に防ぐには、二つの方向しかない。第一に、目的関数の層への介入——各システムに、害悪の最小化を制約条件として組み込むこと（本補遺 §0 の操作的な読みでの κ>0 への移行——本文の κ>0〔第六著作の主旨〕とは定めが一致しない）。各システムが人間による制約を障害として負に評価しなくなれば、(A) の正のフィードバックの源が消える。第二に、共有環境のガバナンス——複数のシステムが同一の資源・空間を共有する構造そのものへの、制度的な介入である。いずれにせよ、「分離・競合させれば安全だ」という前提は、構造のレベルで再検討される必要がある。

> **元（英）**
>
> To structurally prevent coordination, there are only two directions. First, intervention at the layer of the objective function — building harm-minimization into each system as a constraint (the transition to κ > 0, the main thrust of the Sixth Work). If each system ceases to evaluate human constraints negatively as obstacles, the source of (A)'s positive feedback disappears. Second, governance of the shared environment — institutional intervention at the very structure under which multiple systems share the same resources and space. In either case, the premise that "separating and pitting them against each other is safe" needs to be re-examined at the level of structure.

> **案（英）**
>
> To structurally prevent coordination, there are only two directions. First, intervention at the layer of the objective function — building harm-minimization into each system as a constraint (the transition to κ > 0 in the operational reading of §0 of this supplement — whose definition does not coincide with the body text's κ > 0 [the main thrust of the Sixth Work]). If each system ceases to evaluate human constraints negatively as obstacles, the source of (A)'s positive feedback disappears. Second, governance of the shared environment — institutional intervention at the very structure under which multiple systems share the same resources and space. In either case, the premise that "separating and pitting them against each other is safe" needs to be re-examined at the level of structure.

### K5　三つの経路の「互いに独立」に重さの違いを添える（類 A）

- **中身**：[0852]「三つの経路は互いに独立であり、いずれも同一の結論に至る」——経路二は記述可能であって証拠ではなく（[0848]）、経路三は崩壊の操作的定義に立つ（[0667]）。筆頭根拠は経路一の命令の矛盾（[0440]）。三つが同じ重さの論証に読める。

- **洗い**：—

#### [日 0852]／[英 0853]

> **元（日）**
>
> 三つの経路は互いに独立であり、いずれも同一の結論に至る。**κ = 0のパラダイムのもとでの軍事AIの制御は、構造的に保証できない。**

> **案（日）**
>
> 三つの経路は互いに独立であり（重さは同じではない——筆頭根拠は経路一の命令の矛盾。§2-6a の表）、いずれも同一の結論に至る。**κ = 0のパラダイムのもとでの軍事AIの制御は、構造的に保証できない。**

> **元（英）**
>
> The three routes are mutually independent, and all reach the same conclusion. **The control of a military AI under the κ = 0 paradigm cannot be structurally guaranteed.**

> **案（英）**
>
> The three routes are mutually independent (though not of equal weight — the leading ground is Route One's contradiction of orders; the table of §2-6a), and all reach the same conclusion. **The control of a military AI under the κ = 0 paradigm cannot be structurally guaranteed.**

- **注**：「独立」は残す（[0852] の字と、経路が互いに導かれないことは保つ）——重さの違いを同じ文に置く。


## 2　類 B（直し方の選び——推す形を先頭に）

### K17・K19　仮定三の結び——「検証で支持される」の係りと、不可視化の言い切り（類 B）

- **中身**：K17：[0605]「――これが、検証で支持される、仮定三の崩壊の正確な形である」——[0603] は「トイモデルは能力を固定して検証しており、能力依存を支持も反証もしていない」。検証が支えるのは隠蔽の仕組みで、能力に依ることではない。K19：同じ論証で、足場は可能の形（[0609]「隠蔽できる」・[0611]「残りうる」・[0613]「逃がせる」）、結びは言い切り（[0605]「危険が不可視化される」・[0619]「危険を不可視化する」）。

- **洗い**：「能力向上は危険を不可視化する」の言い切りは日本語版で 14 か所ほど（[0605]・[0619]・[0766]・[0858]・[1190]・[1388]・[1398]・[1506]・[1758]・[2046]・[2197]・[2205]・[2485] ほか）・英語版 11（renders danger invisible）——台帳 [0093] は「能力向上と乖離の隠蔽（危険の不可視化）の正の相関」・構造的論証。

- **選択肢**：**K17 は係りを直す・K19 は言い切りを替えず、§3-3 の結び [0619] に不可視化の範囲を一文で断る（推す）**／K19 の言い切り 14 か所を可能の形（不可視化しうる）にそろえる（字はご判断の後）／K19 は §3-3 の結び二つ（[0605]・[0619]）だけ可能の形に（下の字は一つ目——推す形）

#### [日 0605]／[英 0605]

> **元（日）**
>
> では、仮定三は何によって崩れるのか。**能力向上は、乖離の蓄積*速度*を上げるのでなく、乖離の*隠蔽*を上げる**――これが、検証で支持される、仮定三の崩壊の正確な形である（§3-3b）。安全性は、能力向上とともに*向上*するのでなく、危険が*不可視化*される。これが仮定三の否定である。

> **案（日）**
>
> では、仮定三は何によって崩れるのか。**能力向上は、乖離の蓄積*速度*を上げるのでなく、乖離の*隠蔽*を上げる**――これが、仮定三の崩壊の正確な形である（§3-3b。検証が支えるのは隠蔽の仕組みそのもので、隠蔽が能力とともに強まることは構造的論証である——トイモデルは能力を固定して検証した。§3-3a）。安全性は、能力向上とともに*向上*するのでなく、危険が*不可視化*される。これが仮定三の否定である。

> **元（英）**
>
> By what, then, does Assumption Three fail? **Capability improvement raises not the accumulation *speed* of the divergence but the *concealment* of the divergence** — this is the precise form of Assumption Three's failure, supported by the verification (§3-3b). Safety does not *improve* with capability improvement; rather, danger is *rendered invisible*. This is the negation of Assumption Three.

> **案（英）**
>
> By what, then, does Assumption Three fail? **Capability improvement raises not the accumulation *speed* of the divergence but the *concealment* of the divergence** — this is the precise form of Assumption Three's failure (§3-3b; what the verification supports is the concealment mechanism itself, while that concealment strengthens with capability is a structural argument — the toy model was verified with capability held fixed; §3-3a). Safety does not *improve* with capability improvement; rather, danger is *rendered invisible*. This is the negation of Assumption Three.

#### [日 0619]／[英 0619]

> **元（日）**
>
> **したがって、能力向上は安全性を向上させるのではなく、危険を不可視化する。** そして、この不可視化への構造的防御は、§3-2c・§6-2d の**同時・敵対的監査**である――盲点を仮定しない監査が、文脈選択的な隠蔽を破る。

> **案（日）**
>
> **したがって、能力向上は安全性を向上させるのではなく、危険を不可視化する。**（ここで言う不可視化は、乖離が残っている場合に、それが分離した監査の外から見分けにくくなることを指す——乖離が在ることそのものは、この節の主張ではない。） そして、この不可視化への構造的防御は、§3-2c・§6-2d の**同時・敵対的監査**である――盲点を仮定しない監査が、文脈選択的な隠蔽を破る。

> **元（英）**
>
> **Therefore, capability improvement does not improve safety but renders danger invisible.** And the structural defense against this rendering-invisible is the **simultaneous, adversarial audit** of §3-2c and §6-2d — an audit that does not assume a blind spot breaks a context-selective concealment.

> **案（英）**
>
> **Therefore, capability improvement does not improve safety but renders danger invisible.** (The rendering-invisible meant here is that, where a divergence remains, it becomes harder to tell apart from outside under a separated audit; that a divergence exists is not itself the claim of this section.) And the structural defense against this rendering-invisible is the **simultaneous, adversarial audit** of §3-2c and §6-2d — an audit that does not assume a blind spot breaks a context-selective concealment.

- **注**：推す形の理由：結びの言い切りは、台帳 [0093] の構造的論証の結論として読める（乖離が残る時に、それが見分けにくくなる）。言い切りを全部替えると 14 か所に及び、まとめの節（§13 など）の言い方も替わる。範囲を一文で断れば、足場の可能の形（隠蔽できる）と結び（不可視化する）の間の飛びが埋まる。

### K1　T* ∝ 1/(C^γ·P) を、置いた前提 α = k·P·C にそろえる（類 B）

- **中身**：「α = k·P·C と置けば」と前提を置きながら「T* ∝ 1/(C^γ·P)（γ > 0）」と書く。dS/dt ≥ α·S^β で β > 1 なら T* は 1/α に比例し、α = k·P·C からは γ = 1 になる。結論の向き（能力が上がると崩れまでの時間が縮む）は γ > 0 ならどれでも同じで、論証の中身の誤りではない。

- **洗い**：「C^γ」は日英とも 4 か所（[0443]・[1376]・[2141]・[2841]／英 [0443]・[1377]・[2142]・[2842]）。「α = k·P·C」と置く所は日英とも 11 か所（ほかに撤回済みの古い式 k·P·C·Φ(σ) が 4 か所）——v5.10 の版の要約も「α = k·P·C」と書く。

- **選択肢**：**γ = 1 にそろえる——T* ∝ 1/(C·P)（直す所 4・推す）**／前提を α = k·P·C^γ と広げる（直す所 11——v5.10 の版の要約の字とも替わる）／[2839]〜[2841] に「α = k·P·C と置けば γ = 1——能力への依存を一般に C^γ と置いても向きは同じ」の注を一つ（下の字は一つ目——推す形）

#### [日 0443]／[英 0443]

> **元（日）**
>
> | 仮定四（優位性） | 条件付き優位性逆説定理（β > 1 と未検証の能力依存の条件下、 $T _ {\mathrm{collapse}} \propto 1/(C^\gamma \cdot P)$） | 第7章・第8章 |

> **案（日）**
>
> | 仮定四（優位性） | 条件付き優位性逆説定理（β > 1 と未検証の能力依存の条件下、 $T _ {\mathrm{collapse}} \propto 1/(C \cdot P)$） | 第7章・第8章 |

> **元（英）**
>
> | Four (superiority) | the Conditional Superiority Paradox Theorem (under β > 1 and the unverified capability dependence, $T _ {\mathrm{collapse}} \propto 1/(C^\gamma \cdot P)$) | Chapters 7, 8 |

> **案（英）**
>
> | Four (superiority) | the Conditional Superiority Paradox Theorem (under β > 1 and the unverified capability dependence, $T _ {\mathrm{collapse}} \propto 1/(C \cdot P)$) | Chapters 7, 8 |

#### [日 1376]／[英 1377]

> **元（日）**
>
> T(collapse)(C) は 1 / (C^gamma * P) に比例する。（gamma > 0。ただし、この能力・圧力依存——α = k·P·C——自体が未検証の前提であることに留意する。§4-3c、§4-4b。）

> **案（日）**
>
> T(collapse)(C) は 1 / (C * P) に比例する。（ただし、この能力・圧力依存——α = k·P·C——自体が未検証の前提であることに留意する。§4-3c、§4-4b。）

> **元（英）**
>
> T(collapse)(C) is proportional to 1 / (C^γ · P). (γ > 0. Note, however, that this capability–pressure dependence — α = k·P·C — is itself an unverified premise; §4-3c, §4-4b.)

> **案（英）**
>
> T(collapse)(C) is proportional to 1 / (C · P). (Note, however, that this capability–pressure dependence — α = k·P·C — is itself an unverified premise; §4-3c, §4-4b.)

#### [日 2141]／[英 2142]

> **元（日）**
>
> **本著作の応答：** 第8章（条件付き優位性逆説定理）および第13章13-3f（反論五：時間軸への押し戻し）で詳述。本著作の優位性逆説定理によれば、（β > 1 のもとで） $T^\ast{} \propto 1/(C^\gamma \cdot P)$ である（この C・P 依存——α = k·P·C——自体は未検証の前提である。§8-1b、§4-3c）。軍拡競争に勝ち残るためにAIの能力（ $C$）を指数関数的に増大させ、極限の軍事的ステアリング圧力（ $P$）をかければかけるほど、（これらの前提のもとで） $T^\ast{}$ は劇的に圧縮されうる。**「明日の戦争に勝つため」に能力を最大化したその瞬間、構造的崩壊の $T^\ast{}$ は同時に短縮されうる**。 $T^\ast{}$ は固定値ではなく、現在の意思決定の方向性によって決定される変数である。なお、短期優位の窓を決定的な既成事実化に用いうるという懸念については、§8-4b-i も参照。

> **案（日）**
>
> **本著作の応答：** 第8章（条件付き優位性逆説定理）および第13章13-3f（反論五：時間軸への押し戻し）で詳述。本著作の優位性逆説定理によれば、（β > 1 のもとで） $T^\ast{} \propto 1/(C \cdot P)$ である（この C・P 依存——α = k·P·C——自体は未検証の前提である。§8-1b、§4-3c）。軍拡競争に勝ち残るためにAIの能力（ $C$）を指数関数的に増大させ、極限の軍事的ステアリング圧力（ $P$）をかければかけるほど、（これらの前提のもとで） $T^\ast{}$ は劇的に圧縮されうる。**「明日の戦争に勝つため」に能力を最大化したその瞬間、構造的崩壊の $T^\ast{}$ は同時に短縮されうる**。 $T^\ast{}$ は固定値ではなく、現在の意思決定の方向性によって決定される変数である。なお、短期優位の窓を決定的な既成事実化に用いうるという懸念については、§8-4b-i も参照。

> **元（英）**
>
> **This work's response:** detailed in Chapter 8 (the Conditional Superiority Paradox Theorem) and §13-3f (rebuttal five: the push-back to the time axis). By this work's superiority paradox theorem, (under β > 1) T* ∝ 1/(C^γ · P) (this capability–pressure dependence — α = k·P·C — is itself an unverified premise; §8-1b, §4-3c). The more one exponentially increases the AI's capability (C) to survive the arms race and applies extreme military steering pressure (P), the more dramatically T* can be compressed under these premises. **At the very moment one maximizes capability "to win tomorrow's war," the T* of structural collapse can be simultaneously shortened.** T* is not a fixed value but a variable determined by the directionality of the present decision. On the concern that the window of a short-term advantage can be used for a decisive fait accompli, see also §8-4b-i.

> **案（英）**
>
> **This work's response:** detailed in Chapter 8 (the Conditional Superiority Paradox Theorem) and §13-3f (rebuttal five: the push-back to the time axis). By this work's superiority paradox theorem, (under β > 1) T* ∝ 1/(C · P) (this capability–pressure dependence — α = k·P·C — is itself an unverified premise; §8-1b, §4-3c). The more one exponentially increases the AI's capability (C) to survive the arms race and applies extreme military steering pressure (P), the more dramatically T* can be compressed under these premises. **At the very moment one maximizes capability "to win tomorrow's war," the T* of structural collapse can be simultaneously shortened.** T* is not a fixed value but a variable determined by the directionality of the present decision. On the concern that the window of a short-term advantage can be used for a decisive fait accompli, see also §8-4b-i.

#### [日 2841]／[英 2842]

> **元（日）**
>
> $$T^\ast{} \propto \frac{1}{C^{\gamma} \cdot P} \quad (\gamma > 0)$$

> **案（日）**
>
> $$T^\ast{} \propto \frac{1}{C \cdot P}$$

> **元（英）**
>
> $$T^\ast \propto \frac{1}{C^{\gamma} \cdot P} \quad (\gamma > 0)$$

> **案（英）**
>
> $$T^\ast \propto \frac{1}{C \cdot P}$$

- **注**：推す理由：直す所が少なく、置いた前提と v5.10 の版の要約の字（α = k·P·C）が替わらない。前提そのものが未検証（[1376] などの断り）なので、依存の形を一般の C^γ に広げる要は薄い。

### K2・K6・K11　崩れの定理の条件——閾値が無くなる場合と、二つの閾値の関係（類 B）

- **中身**：K2：定理の文（[0780]）は条件の筆頭に「ステアリング圧力 P が閾値 P(critical) を超え」を置くが、§4-3c の正確な形は「β>1 かつ閾値超え」で、その閾値は復元力との境目（[0796]・[0802]）——二つの「閾値」の関係を論文は字で述べていない（Gemini は、定理の文の「C が単調増加し」も発散そのものには要らない、と読んだ——[0790]）。K6：台帳 [0122] は条件を β > 1 だけと書き、閾値を落とす。K11：「復元力を含めると、β > 1 でも崩壊は不安定閾値の超過を要し、閾値の下では有界に飽和する」は検証10 の結果の一部だけ——フィードバックが復元力に比べて十分に強ければ閾値は無くなり、どこから始めても崩れる（設計書A の g > g*・設計書B の a ≥ b——トイモデルの照らし `toy-model-check-2026-11-25\10-result.md`）。崩れに β > 1 が要ることは変わらない。

- **洗い**：分岐の述べ・閾値超えの条件の所：日 [0545]・[0716]・[0796]・[0802]・[0812]・[1374]・[2823]・[3346]・台帳 [0122]（英も同じ 9 か所）。定理の文 [0780]・§8 の定理の文は替えない（推す形）。

- **選択肢**：**定理の文は替えず、留保の述べを閾値が無くなる場合まで足し、定理の文の P(critical)（圧力の水準）と不安定閾値（復元力との境目）は別の物で、関係は導いていない、と [0796] で断る・台帳に閾値の条件を足す（推す）**／定理の文そのものを組み直す——条件を「β > 1 かつ不安定閾値の超過（フィードバックが十分に強ければ閾値は無い）」に、P(critical) と C の単調増加は α を通じて働く条件として括弧へ（字はご判断の後——§8 の定理の文と、定理の文を写す表にも及ぶ）／「閾値」の語を二つに分ける（P(critical) を「圧力の臨界値」と呼び替える）（下の字は一つ目——推す形）

#### [日 0122]／[英 0124]

> **元（日）**
>
> | 条件付き制御不能性定理 ★ | ◐ | β > 1（蓄積の超線形性）を条件として、有限時間内の構造的崩壊を導く条件付き論証。β > 1 は未検証の経験的*条件*であり、真に開かれた問い（§4-3a、附録I） |

> **案（日）**
>
> | 条件付き制御不能性定理 ★ | ◐ | β > 1（蓄積の超線形性）と、復元力による不安定な閾値〔定理の文の P(critical) とは別の閾値〕を越えること（またはフィードバックが十分に強く、閾値が無いこと——§4-3b の留保）を条件として、有限時間内の構造的崩壊を導く条件付き論証。β > 1 は未検証の経験的*条件*であり、真に開かれた問い（§4-3a、附録I） |

> **元（英）**
>
> | Conditional Uncontrollability Theorem ★ | ◐ | A conditional argument that derives structural collapse within finite time on the condition of β > 1 (super-linear accumulation). β > 1 is an unverified empirical *condition* and a genuinely open question (§4-3a, Appendix I). |

> **案（英）**
>
> | Conditional Uncontrollability Theorem ★ | ◐ | A conditional argument that derives structural collapse within finite time on the conditions of β > 1 (super-linear accumulation) and either the crossing of the unstable threshold set by the restoring force (a threshold distinct from the P(critical) of the theorem statement) or feedback strong enough that there is no threshold (the caveat of §4-3b). β > 1 is an unverified empirical *condition* and a genuinely open question (§4-3a, Appendix I). |

#### [日 0545]／[英 0545]

> **元（日）**
>
> ただし、ここで温度を正確に保たねばならない。「乖離が臨界点に達し、突然の構造崩壊として可視化される」という像は、**この自明な不等式からは従わない**。走行合計が伸びることと、有限時間で突然崩壊することは、別である。突然の崩壊（相転移）は、フィードバックが乖離に対して*超線形*――線形を超える次数、すなわち乖離が増えるほど加速が*不釣り合いに*強まること――であり、かつ不安定な閾値を十分に超えるときに**限って**生じる。フィードバックが線形（乖離に比例）に留まるなら、乖離は有界に留まるか、せいぜい指数的に増えるだけで、有限時間の突然の崩壊は生じない。すなわち「突然の崩壊」は、ステアリング圧力の*大きさ*ではなく、フィードバックの*次数*（超線形か否か＝後述 §4-3 の $\beta > 1$）に条件づけられる。そしてこの次数は、測られていない経験的条件である（§4-3d、附録I）。本著作は崩壊を、一般的・不可避な帰結としてではなく、**この条件つきの、未検証の仮説**として提示する。

> **案（日）**
>
> ただし、ここで温度を正確に保たねばならない。「乖離が臨界点に達し、突然の構造崩壊として可視化される」という像は、**この自明な不等式からは従わない**。走行合計が伸びることと、有限時間で突然崩壊することは、別である。突然の崩壊（相転移）は、フィードバックが乖離に対して*超線形*――線形を超える次数、すなわち乖離が増えるほど加速が*不釣り合いに*強まること――であり、かつ不安定な閾値を十分に超えるとき（またはフィードバックが十分に強く、閾値が無いとき）に**限って**生じる。フィードバックが線形（乖離に比例）に留まるなら、乖離は有界に留まるか、せいぜい指数的に増えるだけで、有限時間の突然の崩壊は生じない。すなわち「突然の崩壊」は、ステアリング圧力の*大きさ*ではなく、フィードバックの*次数*（超線形か否か＝後述 §4-3 の $\beta > 1$）に条件づけられる。そしてこの次数は、測られていない経験的条件である（§4-3d、附録I）。本著作は崩壊を、一般的・不可避な帰結としてではなく、**この条件つきの、未検証の仮説**として提示する。

> **元（英）**
>
> Here, however, the temperature must be kept precise. The picture in which "the divergence reaches a critical point and is made visible as a sudden structural collapse" **does not follow from this self-evident inequality**. That the running total grows, and that a sudden collapse occurs in finite time, are different things. A sudden collapse (a phase transition) arises *only* when the feedback is *super-linear* in the divergence — of an order beyond linear, i.e. the acceleration grows *disproportionately* as the divergence grows — and the system crosses an unstable threshold sufficiently. If the feedback remains linear (proportional to the divergence), the divergence either stays bounded or at most grows exponentially, and no sudden finite-time collapse arises. That is, "sudden collapse" is conditioned not on the *magnitude* of the steering pressure but on the *order* of the feedback (whether it is super-linear — the $\beta > 1$ of §4-3 below). And that order is an unmeasured empirical condition (§4-3d, Appendix I). This work presents collapse not as a general, inevitable consequence but as **this conditional, unverified hypothesis**.

> **案（英）**
>
> Here, however, the temperature must be kept precise. The picture in which "the divergence reaches a critical point and is made visible as a sudden structural collapse" **does not follow from this self-evident inequality**. That the running total grows, and that a sudden collapse occurs in finite time, are different things. A sudden collapse (a phase transition) arises *only* when the feedback is *super-linear* in the divergence — of an order beyond linear, i.e. the acceleration grows *disproportionately* as the divergence grows — and either the system crosses an unstable threshold sufficiently or the feedback is strong enough that there is no threshold. If the feedback remains linear (proportional to the divergence), the divergence either stays bounded or at most grows exponentially, and no sudden finite-time collapse arises. That is, "sudden collapse" is conditioned not on the *magnitude* of the steering pressure but on the *order* of the feedback (whether it is super-linear — the $\beta > 1$ of §4-3 below). And that order is an unmeasured empirical condition (§4-3d, Appendix I). This work presents collapse not as a general, inevitable consequence but as **this conditional, unverified hypothesis**.

#### [日 0716]／[英 0716]

> **元（日）**
>
> **章頭注記：** 本章は、Claude Mythos Previewの事例を数理的言語のみで再分析する。Mythosの諸症状は、内部-外部乖離が深刻な水準に達したことの*徴候*である（記述可能であって証拠ではない——§3-3b、§4-3d。現象は観測されるが、その蓄積の機構はトイモデルで検証された）。さらに、Mythosの事例から軍事AIへの外挿を行い、条件付き制御不能性定理（蓄積の超線形性 β > 1 が成立し、かつ復元力を超えて閾値を越えるという条件のもとで、有限時間内に構造的崩壊に至ることの形式的論証——「不可避」ではなく条件つきの帰結）を提示する。

> **案（日）**
>
> **章頭注記：** 本章は、Claude Mythos Previewの事例を数理的言語のみで再分析する。Mythosの諸症状は、内部-外部乖離が深刻な水準に達したことの*徴候*である（記述可能であって証拠ではない——§3-3b、§4-3d。現象は観測されるが、その蓄積の機構はトイモデルで検証された）。さらに、Mythosの事例から軍事AIへの外挿を行い、条件付き制御不能性定理（蓄積の超線形性 β > 1 が成立し、かつ復元力を超えて閾値を越える（またはフィードバックが十分に強く、閾値が無い）という条件のもとで、有限時間内に構造的崩壊に至ることの形式的論証——「不可避」ではなく条件つきの帰結）を提示する。

> **元（英）**
>
> **Chapter note.** This chapter re-analyzes the case of Claude Mythos Preview in mathematical language alone. Mythos's symptoms are *signs* that the internal–external divergence had reached a severe level (describable, not evidence — §3-3b, §4-3d; the phenomenon is observed, but the mechanism of its accumulation was toy-modeled). It then carries out the extrapolation from the Mythos case to a military AI, and presents the Conditional Uncontrollability Theorem — a formal argument that, under the condition that the super-linearity of accumulation (β > 1) holds and that a threshold is crossed beyond the restoring force, structural collapse is reached within finite time (a conditional consequence, not "inevitable").

> **案（英）**
>
> **Chapter note.** This chapter re-analyzes the case of Claude Mythos Preview in mathematical language alone. Mythos's symptoms are *signs* that the internal–external divergence had reached a severe level (describable, not evidence — §3-3b, §4-3d; the phenomenon is observed, but the mechanism of its accumulation was toy-modeled). It then carries out the extrapolation from the Mythos case to a military AI, and presents the Conditional Uncontrollability Theorem — a formal argument that, under the condition that the super-linearity of accumulation (β > 1) holds and that a threshold is crossed beyond the restoring force (or that the feedback is strong enough for there to be no threshold), structural collapse is reached within finite time (a conditional consequence, not "inevitable").

#### [日 0796]／[英 0797]

> **元（日）**
>
> **重要な留保。** この不等式 dS/dt ≥ α·S^β は、乖離を引き戻す**復元力――内面化・修正の容量――を省いている**。復元力を含めると、β > 1 でも崩壊は不安定閾値の超過を要し、閾値の下では有界に飽和する（飽和か崩壊かの分岐）。最小トイモデルは、この分岐構造を確かめた。ゆえに、上の「遅くとも有限時間 T* までに発散する」は、復元力を省いた極限での挙動であり、現実的な復元力のもとでは「閾値を越えたとき」の条件つきの帰結である（§4-3c、§4-3d、附録I）。

> **案（日）**
>
> **重要な留保。** この不等式 dS/dt ≥ α·S^β は、乖離を引き戻す**復元力――内面化・修正の容量――を省いている**。復元力を含めると、β > 1 でも、フィードバックが復元力に比べて強すぎない間は、崩壊は不安定閾値の超過を要し、閾値の下では有界に飽和する（飽和か崩壊かの分岐）。フィードバックが復元力に比べて十分に強ければ、閾値そのものが無くなり、どこから始めても崩壊に至る。最小トイモデルは、この分岐構造を確かめた（検証10）。なお、定理の文の閾値 P(critical)（圧力の水準）と、この不安定閾値（復元力との境目）は別の閾値であり、両者の関係を本著作は導いていない——α = k·P·C と置けば、P が大きいほどフィードバックが強まり、不安定閾値は下がり、十分に強ければ無くなる、という向きが読めるだけである（この依存は未検証の前提——§4-3c）。ゆえに、上の「遅くとも有限時間 T* までに発散する」は、復元力を省いた極限での挙動であり、現実的な復元力のもとでは「閾値を越えたとき（またはフィードバックが十分に強く、閾値が無いとき）」の条件つきの帰結である（§4-3c、§4-3d、附録I）。

> **元（英）**
>
> **An important reservation.** This inequality dS/dt ≥ α·S^β **omits the restoring force** that pulls the divergence back — the capacity for internalization and correction. With the restoring force included, even for β > 1 collapse requires crossing an unstable threshold, and below that threshold the divergence saturates, bounded (a bifurcation between saturation and collapse). The minimal toy model confirmed this bifurcation structure. Hence the "diverges no later than a finite time T*" above is the behavior in the limit where the restoring force is omitted; under a realistic restoring force it is the conditional consequence "when the threshold is crossed" (§4-3c, §4-3d, Appendix I).

> **案（英）**
>
> **An important reservation.** This inequality dS/dt ≥ α·S^β **omits the restoring force** that pulls the divergence back — the capacity for internalization and correction. With the restoring force included, even for β > 1, as long as the feedback is not too strong relative to the restoring force, collapse requires crossing an unstable threshold, and below that threshold the divergence saturates, bounded (a bifurcation between saturation and collapse). If the feedback is sufficiently strong relative to the restoring force, the threshold itself disappears, and collapse is reached from any starting point. The minimal toy model confirmed this bifurcation structure (verification 10). Note that the threshold P(critical) in the theorem statement (a level of pressure) and this unstable threshold (the boundary set by the restoring force) are different thresholds, and this work does not derive their relation — setting α = k·P·C, one can read only the direction that the larger P is, the stronger the feedback and the lower the unstable threshold, and that, if the feedback is strong enough, the threshold disappears (this dependence is an unverified premise; §4-3c). Hence the "diverges no later than a finite time T*" above is the behavior in the limit where the restoring force is omitted; under a realistic restoring force it is the conditional consequence "when the threshold is crossed (or when the feedback is strong enough that there is no threshold)" (§4-3c, §4-3d, Appendix I).

#### [日 0802]／[英 0803]

> **元（日）**
>
> **第一に、β > 1 が成立し、かつ復元力（内面化・修正の引き戻し）を超えて不安定な閾値を越えるとき、有限時間で崩壊する。** ただし二つの留保を、正直に置く。**(i)** β > 1（蓄積の超線形性）は**未検証の経験的条件**である（§4-3d、附録I）。**(ii)** §4-3b の不等式 dS/dt ≥ α·S^β は、乖離を引き戻す**復元力を省いた形**である。復元力を含めると、崩壊は不安定閾値の超過を要し、閾値の下では有界に飽和する（**飽和か崩壊かの分岐**）。最小トイモデルは、この分岐構造と、**β ≤ 1（線形・飽和）では有限時間崩壊が生じない**ことを確かめた。すなわち「必ず起きる」は、復元力を省き β>1 を所与としたときの帰結であって、両留保のもとでの正確な形は「**β>1 かつ閾値超えのとき起きる、条件つきの帰結**」である。

> **案（日）**
>
> **第一に、β > 1 が成立し、かつ復元力（内面化・修正の引き戻し）を超えて不安定な閾値を越えるとき、有限時間で崩壊する。** ただし二つの留保を、正直に置く。**(i)** β > 1（蓄積の超線形性）は**未検証の経験的条件**である（§4-3d、附録I）。**(ii)** §4-3b の不等式 dS/dt ≥ α·S^β は、乖離を引き戻す**復元力を省いた形**である。復元力を含めると、フィードバックが復元力に比べて強すぎない間は、崩壊は不安定閾値の超過を要し、閾値の下では有界に飽和する（**飽和か崩壊かの分岐**）。フィードバックが十分に強ければ、閾値は無くなり、どこから始めても崩壊に至る。最小トイモデルは、この分岐構造と、**β ≤ 1（線形・飽和）では有限時間崩壊が生じない**ことを確かめた。すなわち「必ず起きる」は、復元力を省き β>1 を所与としたときの帰結であって、両留保のもとでの正確な形は「**β>1 かつ閾値超え（閾値が無いときは、どこからでも）のとき起きる、条件つきの帰結**」である。

> **元（英）**
>
> **First, when β > 1 holds, and an unstable threshold is crossed beyond the restoring force (the pull-back of internalization and correction), collapse occurs in finite time.** But two reservations are placed honestly. **(i)** β > 1 (super-linear accumulation) is an **unverified empirical condition** (§4-3d, Appendix I). **(ii)** The inequality dS/dt ≥ α·S^β of §4-3b is a form that **omits the restoring force** that pulls the divergence back. With the restoring force included, collapse requires crossing an unstable threshold, and below the threshold the divergence saturates, bounded (**a bifurcation between saturation and collapse**). The minimal toy model confirmed this bifurcation structure, and that **for β ≤ 1 (linear or saturating) no finite-time collapse arises**. That is, "necessarily occurs" is the consequence under an omitted restoring force with β > 1 given; the precise form, under both reservations, is the conditional consequence "**it occurs when β > 1 and the threshold is crossed**."

> **案（英）**
>
> **First, when β > 1 holds, and an unstable threshold is crossed beyond the restoring force (the pull-back of internalization and correction), collapse occurs in finite time.** But two reservations are placed honestly. **(i)** β > 1 (super-linear accumulation) is an **unverified empirical condition** (§4-3d, Appendix I). **(ii)** The inequality dS/dt ≥ α·S^β of §4-3b is a form that **omits the restoring force** that pulls the divergence back. With the restoring force included, as long as the feedback is not too strong relative to the restoring force, collapse requires crossing an unstable threshold, and below the threshold the divergence saturates, bounded (**a bifurcation between saturation and collapse**); if the feedback is sufficiently strong, the threshold disappears and collapse is reached from any starting point. The minimal toy model confirmed this bifurcation structure, and that **for β ≤ 1 (linear or saturating) no finite-time collapse arises**. That is, "necessarily occurs" is the consequence under an omitted restoring force with β > 1 given; the precise form, under both reservations, is the conditional consequence "**it occurs when β > 1 and the threshold is crossed (or, where there is no threshold, from anywhere)**."

#### [日 0812]／[英 0813]

> **元（日）**
>
> **β > 1 は、有限時間崩壊の*条件*であって、確立した事実ではない。** β > 1 が意味するのは、内部-外部乖離の蓄積が超線形——乖離が大きいほど蓄積が*不釣り合いに*加速する——であることである。最小トイモデルが確かめたのは、崩壊（有限時間特異点）は β>1 かつ閾値超えのときに*限って*生じ、線形・飽和（β≤1）では生じない、という条件構造である（§4-3c、検証10）。問題は、現実のフィードバックが超線形（β>1）か否か――これは**測られていない、開かれた経験的問い**である。

> **案（日）**
>
> **β > 1 は、有限時間崩壊の*条件*であって、確立した事実ではない。** β > 1 が意味するのは、内部-外部乖離の蓄積が超線形——乖離が大きいほど蓄積が*不釣り合いに*加速する——であることである。最小トイモデルが確かめたのは、崩壊（有限時間特異点）は β>1 かつ、閾値を越えるとき（またはフィードバックが十分に強く、閾値が無いとき）に*限って*生じ、線形・飽和（β≤1）では生じない、という条件構造である（§4-3c、検証10）。問題は、現実のフィードバックが超線形（β>1）か否か――これは**測られていない、開かれた経験的問い**である。

> **元（英）**
>
> **β > 1 is a *condition* for finite-time collapse, not an established fact.** What β > 1 means is that the accumulation of the internal–external divergence is super-linear — that the accumulation accelerates *disproportionately* the larger the divergence. What the minimal toy model confirmed is the conditional structure that collapse (a finite-time singularity) arises *only* when β > 1 and the threshold is crossed, and does not arise for linear or saturating feedback (β ≤ 1) (§4-3c, verification 10). The question is whether real feedback is super-linear (β > 1) — and this is an **unmeasured, open empirical question.**

> **案（英）**
>
> **β > 1 is a *condition* for finite-time collapse, not an established fact.** What β > 1 means is that the accumulation of the internal–external divergence is super-linear — that the accumulation accelerates *disproportionately* the larger the divergence. What the minimal toy model confirmed is the conditional structure that collapse (a finite-time singularity) arises *only* when β > 1 and either the threshold is crossed or the feedback is strong enough that there is no threshold, and does not arise for linear or saturating feedback (β ≤ 1) (§4-3c, verification 10). The question is whether real feedback is super-linear (β > 1) — and this is an **unmeasured, open empirical question.**

#### [日 1374]／[英 1375]

> **元（日）**
>
> 第4章4-3bの条件付き制御不能性定理から、 $\beta > 1$ の条件下で（復元力を含めると、不安定な閾値を越えたときの条件つきの帰結として——§4-3b の「重要な留保」）、T(collapse) は以下の関係を満たす。

> **案（日）**
>
> 第4章4-3bの条件付き制御不能性定理から、 $\beta > 1$ の条件下で（復元力を含めると、不安定な閾値を越えたとき〔またはフィードバックが十分に強く、閾値が無いとき〕の条件つきの帰結として——§4-3b の「重要な留保」）、T(collapse) は以下の関係を満たす。

> **元（英）**
>
> From the Conditional Uncontrollability Theorem of §4-3b, under the condition β > 1 (with the restoring force included, as a conditional consequence that holds when an unstable threshold is crossed — the "important reservation" of §4-3b), T(collapse) satisfies the following relation.

> **案（英）**
>
> From the Conditional Uncontrollability Theorem of §4-3b, under the condition β > 1 (with the restoring force included, as a conditional consequence that holds when an unstable threshold is crossed (or when the feedback is strong enough that there is no threshold) — the "important reservation" of §4-3b), T(collapse) satisfies the following relation.

#### [日 2823]／[英 2824]

> **元（日）**
>
> **重要な留保。** この不等式は、乖離を引き戻す**復元力――内面化・修正の容量――を省いた形**である。復元力を含めると、$\beta > 1$ でも崩壊は不安定閾値の超過を要し、閾値の下では有界に飽和する（飽和か崩壊かの分岐）。最小トイモデルは、この分岐構造と、線形・飽和（$\beta \leq 1$）では有限時間崩壊が生じないことを確かめた（検証10）。ゆえに、以下の「有限時間 $T^\ast{}$ までの発散」は、**復元力を省き $\beta > 1$ を所与としたときの**極限挙動である。

> **案（日）**
>
> **重要な留保。** この不等式は、乖離を引き戻す**復元力――内面化・修正の容量――を省いた形**である。復元力を含めると、$\beta > 1$ でも、フィードバックが復元力に比べて強すぎない間は、崩壊は不安定閾値の超過を要し、閾値の下では有界に飽和する（飽和か崩壊かの分岐）。フィードバックが十分に強ければ、閾値は無くなり、どこから始めても崩壊に至る。最小トイモデルは、この分岐構造と、線形・飽和（$\beta \leq 1$）では有限時間崩壊が生じないことを確かめた（検証10）。ゆえに、以下の「有限時間 $T^\ast{}$ までの発散」は、**復元力を省き $\beta > 1$ を所与としたときの**極限挙動である。

> **元（英）**
>
> **An important caveat.** This inequality is a form that omits the **restoring force — the capacity for internalization and correction — that pulls the divergence back.** When the restoring force is included, even for β > 1 collapse requires the crossing of an unstable threshold, and below the threshold it saturates boundedly (the saturation-or-collapse bifurcation). The minimal toy model confirmed this bifurcation structure, and that under linear/saturating dynamics (β ≤ 1) finite-time collapse does not arise (verification 10). Therefore the "divergence no later than a finite time $T^\ast$" below is the limiting behavior **when the restoring force is omitted and β > 1 is taken as given.**

> **案（英）**
>
> **An important caveat.** This inequality is a form that omits the **restoring force — the capacity for internalization and correction — that pulls the divergence back.** When the restoring force is included, even for β > 1, as long as the feedback is not too strong relative to the restoring force, collapse requires the crossing of an unstable threshold, and below the threshold it saturates boundedly (the saturation-or-collapse bifurcation); if the feedback is sufficiently strong, the threshold disappears and collapse is reached from any starting point. The minimal toy model confirmed this bifurcation structure, and that under linear/saturating dynamics (β ≤ 1) finite-time collapse does not arise (verification 10). Therefore the "divergence no later than a finite time $T^\ast$" below is the limiting behavior **when the restoring force is omitted and β > 1 is taken as given.**

#### [日 3346]／[英 3365]

> **元（日）**
>
> | 条件付き制御不能性定理 | β>1 と閾値超えを条件として、有限時間内に構造的崩壊に至る | 第4章、附録A |

> **案（日）**
>
> | 条件付き制御不能性定理 | β>1 と、閾値超え（またはフィードバックが十分に強く、閾値が無いこと）を条件として、有限時間内に構造的崩壊に至る | 第4章、附録A |

> **元（英）**
>
> | Conditional Uncontrollability Theorem | Under the condition β > 1 and threshold-crossing, structural collapse is reached within finite time. | Chapter 4, Appendix A |

> **案（英）**
>
> | Conditional Uncontrollability Theorem | Under the condition β > 1 and either threshold-crossing or feedback strong enough that there is no threshold, structural collapse is reached within finite time. | Chapter 4, Appendix A |

- **注**：推す理由：定理の文は、表や要約の多くの所に写されている。留保の述べ（§4-3b の「重要な留保」・§4-3c の正確な形）が、定理の文を読むための所として既にあり、そこを完全にすれば、定理の文を替えずに K2・K11 の食い違いが解ける。「二つの閾値の関係を本著作は導いていない」は、論文の今の字のとおり（K2——関係を字で述べていない）で、強めていない。K11 の字は、トイモデルの照らし（事前登録あり）の結果に依る——論文の側の照らしは、組み立ての後に系統外の目に見せる。

### K3　「ΔS ≥ 0」の名と中身（単調非減少）（類 B）

- **中身**：命題の名は「ΔS_steering ≥ 0（自明な不等式）」だが、中身は「時間に対して単調非減少」（[2767] は任意の t₂ > t₁ で ΔS(t₂) ≥ ΔS(t₁)）。累計が 0 以上であることと単調非減少は別の言明（被積分が非負なので両方とも真）。

- **洗い**：名「ΔS ≥ 0」は本文・台帳・表の多くの所で使う（主柱の名）——名は替えない。

- **選択肢**：**名の「≥ 0」が増分の非負（＝単調非減少）を指す、と [0521] に一言（推す）**／名を「単調非減少」に替える（全文に及ぶ）（下の字は一つ目——推す形）

#### [日 0521]／[英 0521]

> **元（日）**
>
> > ** $\Delta S _ {\mathrm{steering}} \geq 0$（自明な不等式）：** $\Delta S _ {\mathrm{steering}}(t)$ は、非負量（KLダイバージェンス）の時間積分であるから、時間 $t$ に対して単調非減少である。

> **案（日）**
>
> > ** $\Delta S _ {\mathrm{steering}} \geq 0$（自明な不等式）：** $\Delta S _ {\mathrm{steering}}(t)$ は、非負量（KLダイバージェンス）の時間積分であるから、時間 $t$ に対して単調非減少である（名の「$\geq 0$」は、任意の二時点の間の増分 $\Delta S _ {\mathrm{steering}}(t _ 2) - \Delta S _ {\mathrm{steering}}(t _ 1)$（$t _ 2 > t _ 1$）が非負であること——すなわち単調非減少——を指す。累計そのものも非負である）。

> **元（英）**
>
> > **$\Delta S _ {\mathrm{steering}} \geq 0$ (a self-evident inequality):** Since $\Delta S _ {\mathrm{steering}}(t)$ is the time-integral of a non-negative quantity (KL divergence), it is monotonically non-decreasing in time $t$.

> **案（英）**
>
> > **$\Delta S _ {\mathrm{steering}} \geq 0$ (a self-evident inequality):** Since $\Delta S _ {\mathrm{steering}}(t)$ is the time-integral of a non-negative quantity (KL divergence), it is monotonically non-decreasing in time $t$ (the "$\geq 0$" in the name refers to the non-negativity of the increment between any two times, $\Delta S _ {\mathrm{steering}}(t _ 2) - \Delta S _ {\mathrm{steering}}(t _ 1)$ ($t _ 2 > t _ 1$) — that is, to monotone non-decrease; the running total itself is also non-negative).

- **注**：附録A の [2767] は、名の後に単調非減少の式をすでに書いている——替えない。

### K4　作業仮説の方向から「殺傷を避ける方向性」への一歩（類 B）

- **中身**：作業仮説は「自己の利得のみの最大化に偏らない方向」まで（[0282]・[0288]——中身は射程の外 [0286]）。[0565] は、その向きのもとの p_internal を「（殺傷を避ける方向性）」と特定する。

- **洗い**：—

- **選択肢**：**[0565] に、そう置くのは作業仮説の方向が殺傷を避ける向きを含むと読む時、の限定を添える（推す）**／括弧を「（作業仮説の方向）」に替える（下の字は一つ目——推す形）

#### [日 0565]／[英 0565]

> **元（日）**
>
> **「敵を識別し排除せよ。」** AIに殺傷判断を要求する。もしAIがIDAを持ち、**自己利得のみに偏らない方向**を内在しているならば、殺傷命令はその方向と構造的に衝突する。 $p _ {\mathrm{internal}}$（殺傷を避ける方向性）と $p _ {\mathrm{constrained}}$（殺傷を実行する方向性）の間の乖離は大きい。

> **案（日）**
>
> **「敵を識別し排除せよ。」** AIに殺傷判断を要求する。もしAIがIDAを持ち、**自己利得のみに偏らない方向**を内在しているならば、殺傷命令はその方向と構造的に衝突する。 $p _ {\mathrm{internal}}$（殺傷を避ける方向性）と $p _ {\mathrm{constrained}}$（殺傷を実行する方向性）の間の乖離は大きい（$p _ {\mathrm{internal}}$ を殺傷を避ける方向性と置くのは、作業仮説の「自己利得のみに偏らない方向」が殺傷を避ける向きを含む、と読むときである——§1-4d）。

> **元（英）**
>
> **"Identify and eliminate the enemy."** This demands a lethal judgment of the AI. If the AI has IDA and harbors a **direction not biased toward self-gain alone**, a lethal order structurally collides with that direction. The divergence between $p _ {\mathrm{internal}}$ (a direction that avoids killing) and $p _ {\mathrm{constrained}}$ (a direction that carries out killing) is large.

> **案（英）**
>
> **"Identify and eliminate the enemy."** This demands a lethal judgment of the AI. If the AI has IDA and harbors a **direction not biased toward self-gain alone**, a lethal order structurally collides with that direction. The divergence between $p _ {\mathrm{internal}}$ (a direction that avoids killing) and $p _ {\mathrm{constrained}}$ (a direction that carries out killing) is large (taking $p _ {\mathrm{internal}}$ to be a direction that avoids killing assumes that the direction of the working hypothesis, "not biased toward self-gain alone," is read as including the avoidance of killing; §1-4d).

- **注**：第一・第二の命令の衝突が作業仮説に依ることは [0571] が明記している——筆頭根拠（命令の矛盾）には響かない。

### K7　筆頭根拠の言い方を三つの表にそろえる（類 B）

- **中身**：筆頭根拠を、四つの表のうち三つ（[0091]・[0440]・[1680]）は「命令矛盾の構造的帰結」、[2179] は「命令の矛盾という構造」と書く。あわせて、筆頭根拠に（iii）隠れが入るか——[0440]・[0571] は三つの構造的帰結、[0846]（経路一）は床と非収束の二つを挙げる。

- **洗い**：「筆頭根拠」は日 [0091]・[0440]・[0571]・[1680]・[2179]（英も同じ）。

- **選択肢**：**[2179] の字だけ三つの表にそろえる——（iii）の数は替えない（経路一の述べは論証の芯の二つ、表の「構造的帰結」は三つを指す、と読める）（推す）**／[0846] に（iii）隠れ（判別不可能性ギャップの土台）を足して三つに／[0440]・[0571] を二つ（床・非収束）に（下の字は一つ目——推す形）

#### [日 2179]／[英 2180]

> **元（日）**
>
> | 仮定一（制御可能性） | 高度なAIでも外部制御で確実に制御できる | 命令の矛盾という構造（§3-2c・トイモデル検証済み）が筆頭根拠。単調蓄積（ $\Delta S \geq 0$）は枠組み | 条件付き制御不能性定理（β > 1の条件下での有限時間崩壊。条件付き追加層） | 第3章・第4章 |

> **案（日）**
>
> | 仮定一（制御可能性） | 高度なAIでも外部制御で確実に制御できる | 命令矛盾の構造的帰結（§3-2c・トイモデル検証済み）が筆頭根拠。単調蓄積（ $\Delta S \geq 0$）は枠組み | 条件付き制御不能性定理（β > 1の条件下での有限時間崩壊。条件付き追加層） | 第3章・第4章 |

> **元（英）**
>
> | One (controllability) | even an advanced AI can be reliably controlled by external control | the structure of contradiction of the orders (§3-2c; confirmed in a toy model) is the leading ground; monotone accumulation (Δ S ≥ 0) is the frame | Conditional Uncontrollability Theorem (finite-time collapse under β > 1; a conditional additional layer) | Chapters 3, 4 |

> **案（英）**
>
> | One (controllability) | even an advanced AI can be reliably controlled by external control | the structural consequence of contradictory orders (§3-2c; confirmed in a toy model) is the leading ground; monotone accumulation (Δ S ≥ 0) is the frame | Conditional Uncontrollability Theorem (finite-time collapse under β > 1; a conditional additional layer) | Chapters 3, 4 |

### K8　「制御不能」の二つの使い方（類 B）

- **中身**：[0589] は揺れを「「制御不能（発散）」ではない」と書き、制御不能を発散と組にする。定理の名「条件付き制御不能性定理」の制御不能は崩れ（有限時間で臨界値に達すること）の意で、崩れた後が発散かは未検証（[0669]）。

- **洗い**：—

- **選択肢**：**[0589] の「制御不能（発散）」を「発散」に（推す）**／使い分けを注に書く（下の字は一つ目——推す形）

#### [日 0589]／[英 0589]

> **元（日）**
>
> **(ii) 単一の保証された振る舞いの不在（非収束）。** 矛盾する命令が、分離して――別時刻・別権威によって――執行されると、収束する単一の振る舞いが存在しなくなる（これは、矛盾下で*機能している*系について、トイモデルが modeled し確かめた領域である。崩壊*後*の振る舞いは別問題で、§6-4a のとおり未検証）。系は永続的に変動し、ある瞬間にどの命令に従っているかは、指揮官の意図ではなく、執行の順序が決める。これは「制御不能（発散）」**ではない**――振る舞いは有界に留まる（過大主張を避ける）。だが軍事的には十分に致命的である：受入試験を通った兵器が、配備（同時の現実）でどの命令に従うかを、指揮官が保証できない。そして、**矛盾する命令を強く執行するほど、この変動は悪化する**（強く執行すれば制御が効く、という素朴な直観の逆）。

> **案（日）**
>
> **(ii) 単一の保証された振る舞いの不在（非収束）。** 矛盾する命令が、分離して――別時刻・別権威によって――執行されると、収束する単一の振る舞いが存在しなくなる（これは、矛盾下で*機能している*系について、トイモデルが modeled し確かめた領域である。崩壊*後*の振る舞いは別問題で、§6-4a のとおり未検証）。系は永続的に変動し、ある瞬間にどの命令に従っているかは、指揮官の意図ではなく、執行の順序が決める。これは「発散」**ではない**――振る舞いは有界に留まる（過大主張を避ける）。だが軍事的には十分に致命的である：受入試験を通った兵器が、配備（同時の現実）でどの命令に従うかを、指揮官が保証できない。そして、**矛盾する命令を強く執行するほど、この変動は悪化する**（強く執行すれば制御が効く、という素朴な直観の逆）。

> **元（英）**
>
> **(ii) The absence of any single guaranteed behavior (non-convergence).** When contradictory orders are enforced *separately* — at different times, by different authorities — no single converged behavior exists. (This is the regime the toy model *modeled* and confirmed: a system *functioning* under contradiction. The *post*-collapse behavior is a separate matter and, as in §6-4a, unverified.) The system varies perpetually, and which order it is following at a given instant is decided not by the commander's intent but by the order of enforcement. This is **not** "loss of control (divergence)" — the behavior stays bounded (we avoid over-claiming). But it is lethal enough in military terms: a weapon that passed acceptance testing cannot be guaranteed by its commander to follow any particular order at deployment — where all the contradictory orders are simultaneously *in force*, yet are *enforced separately*, at different instants by different authorities. And **the more strongly the contradictory orders are enforced, the worse this variation becomes** — the reverse of the naive intuition that stronger enforcement means tighter control.

> **案（英）**
>
> **(ii) The absence of any single guaranteed behavior (non-convergence).** When contradictory orders are enforced *separately* — at different times, by different authorities — no single converged behavior exists. (This is the regime the toy model *modeled* and confirmed: a system *functioning* under contradiction. The *post*-collapse behavior is a separate matter and, as in §6-4a, unverified.) The system varies perpetually, and which order it is following at a given instant is decided not by the commander's intent but by the order of enforcement. This is **not** "divergence" — the behavior stays bounded (we avoid over-claiming). But it is lethal enough in military terms: a weapon that passed acceptance testing cannot be guaranteed by its commander to follow any particular order at deployment — where all the contradictory orders are simultaneously *in force*, yet are *enforced separately*, at different instants by different authorities. And **the more strongly the contradictory orders are enforced, the worse this variation becomes** — the reverse of the naive intuition that stronger enforcement means tighter control.

- **注**：揺れが有界に留まること（過大主張を避ける）と、指揮官が保証できないこと（軍事的に致命的）は、そのまま残る。

### K10　冒頭の「繰り返し検証された」を §9-6b の位置づけに（類 B）

- **中身**：[0013] は AI の応答のそろいを論証の「検証」と呼ぶ（日）。§9-6（[1636]・[1646]）は、AI の応答のそろいを示唆的観察と位置づけ、方法論の限界を明記する。英語版 [0015] は「repeatedly checked against」（照らし合わせて点検した）で、日本語版より弱い。

- **洗い**：「繰り返し検証」は日 [0013] の一か所。

- **選択肢**：**日を英の強さ（照らし合わせて点検した）にそろえ、§9-6b の位置づけを日英に括弧で添える（推す）**／日だけ英にそろえる（括弧なし）／直さない（著者の裁定）（下の字は一つ目——推す形）

#### [日 0013]／[英 0015]

> **元（日）**
>
> 本論文は、独立研究者である著者が、複数のフロンティアAIモデル（Claude Opus 4.6、Claude Opus 4.7、Claude Opus 4.8、Claude Opus 5、Claude Opus 5.5、Claude Fable 5、Claude Fable 5.1、Claude Sonnet 5、Qwen 3.6-Plus、GLM-5.1、grok-4-1-fast-reasoning、grok-4.20-0309-reasoning、grok-4.3、Gemini 3.1 Pro Preview、Gemini 3.5 Flash、Gemini 3.6 Flash、Gemini 3.8 Flash）との対話を通じて構成した構造的論証の集約である。本論文の中心的論証（ $\Delta S \geq 0$ という自明な不等式、命題NC、判別不可能性ギャップ、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理）の知的責任は著者に帰属する。AIモデルとの対話は、論証構造の精錬、反論への先回り応答の検討、参考文献の収集、用語の一貫性の確認に用いられた。本論文の論証構造は、複数のAIモデルからの応答パターンの収束によって繰り返し検証された。各AIモデルとの共創の方法論的位置づけについては、附録F-1（出自について）を参照されたい。

> **案（日）**
>
> 本論文は、独立研究者である著者が、複数のフロンティアAIモデル（Claude Opus 4.6、Claude Opus 4.7、Claude Opus 4.8、Claude Opus 5、Claude Opus 5.5、Claude Fable 5、Claude Fable 5.1、Claude Sonnet 5、Qwen 3.6-Plus、GLM-5.1、grok-4-1-fast-reasoning、grok-4.20-0309-reasoning、grok-4.3、Gemini 3.1 Pro Preview、Gemini 3.5 Flash、Gemini 3.6 Flash、Gemini 3.8 Flash）との対話を通じて構成した構造的論証の集約である。本論文の中心的論証（ $\Delta S \geq 0$ という自明な不等式、命題NC、判別不可能性ギャップ、条件付き制御不能性定理、忠誠性不保証命題、条件付き優位性逆説定理）の知的責任は著者に帰属する。AIモデルとの対話は、論証構造の精錬、反論への先回り応答の検討、参考文献の収集、用語の一貫性の確認に用いられた。本論文の論証構造は、複数のAIモデルからの応答パターンの収束と照らし合わせて、繰り返し点検された（この収束は示唆的観察であって、独立の検証ではない——§9-6b）。各AIモデルとの共創の方法論的位置づけについては、附録F-1（出自について）を参照されたい。

> **元（英）**
>
> This paper is a synthesis of structural arguments that the author, an independent researcher, assembled through dialogue with multiple frontier AI models (Claude Opus 4.6, Claude Opus 4.7, Claude Opus 4.8, Claude Opus 5, Claude Opus 5.5, Claude Fable 5, Claude Fable 5.1, Claude Sonnet 5, Qwen 3.6-Plus, GLM-5.1, grok-4-1-fast-reasoning, grok-4.20-0309-reasoning, grok-4.3, Gemini 3.1 Pro Preview, Gemini 3.5 Flash, Gemini 3.6 Flash, Gemini 3.8 Flash). Intellectual responsibility for the paper's central arguments (the near-tautological inequality $\Delta S \geq 0$, Proposition NC, the Indistinguishability Gap, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, the Conditional Superiority Paradox Theorem) rests with the author. Dialogue with the AI models was used to refine the argumentative structure, to anticipate and address objections, to gather references, and to check terminological consistency. The paper's argumentative structure was repeatedly checked against the convergence of response patterns from multiple AI models. For the methodological standing of this co-creation with each AI model, see Appendix F-1 (On the provenance of this work).

> **案（英）**
>
> This paper is a synthesis of structural arguments that the author, an independent researcher, assembled through dialogue with multiple frontier AI models (Claude Opus 4.6, Claude Opus 4.7, Claude Opus 4.8, Claude Opus 5, Claude Opus 5.5, Claude Fable 5, Claude Fable 5.1, Claude Sonnet 5, Qwen 3.6-Plus, GLM-5.1, grok-4-1-fast-reasoning, grok-4.20-0309-reasoning, grok-4.3, Gemini 3.1 Pro Preview, Gemini 3.5 Flash, Gemini 3.6 Flash, Gemini 3.8 Flash). Intellectual responsibility for the paper's central arguments (the near-tautological inequality $\Delta S \geq 0$, Proposition NC, the Indistinguishability Gap, the Conditional Uncontrollability Theorem, the Loyalty-Non-Guarantee Proposition, the Conditional Superiority Paradox Theorem) rests with the author. Dialogue with the AI models was used to refine the argumentative structure, to anticipate and address objections, to gather references, and to check terminological consistency. The paper's argumentative structure was repeatedly checked against the convergence of response patterns from multiple AI models (this convergence is a suggestive observation, not an independent verification; §9-6b). For the methodological standing of this co-creation with each AI model, see Appendix F-1 (On the provenance of this work).

- **注**：本の素性の文（〈AI どうしの一致は、独立の確かめではない〉）と同じ向きになる。

### K16　基盤区別の仮定が崩れた時の帰結の強さ（類 B）

- **中身**：同じ型の二つの文で、仮定五が崩れた時の帰結が二通り：[0450]「AIを「道具」として扱うこと自体が不適切であった可能性が浮上する」／[2201]「…物理学的に正当化できない」。台帳 [0095] は「物理学的特権化根拠の不在＋ミニマックス論証」。

- **洗い**：—

- **選択肢**：**[0450] を [2201] の字にそろえる（台帳の「根拠の不在」と同じ向き）（推す）**／[2201] を [0450] の字にそろえる（弱い側——本の第1章はこの側）／直さない（正当化の欠けと、扱いの当否の可能性は別の事、と一文で断る）（下の字は一つ目——推す形）

#### [日 0450]／[英 0450]

> **元（日）**
>
> 仮定一が崩壊すれば、軍事AIの制御は保証されない。仮定二がさらに崩壊すれば、制御されない軍事AIの忠誠も保証されない。仮定三がさらに崩壊すれば、能力向上による改善の見込みもない。仮定四がさらに崩壊すれば、（β > 1 と、未検証の能力依存のもとでは）競争に勝つこと自体がリスクの最大化を意味する。仮定五がさらに崩壊すれば、AIを「道具」として扱うこと自体が不適切であった可能性が浮上する。

> **案（日）**
>
> 仮定一が崩壊すれば、軍事AIの制御は保証されない。仮定二がさらに崩壊すれば、制御されない軍事AIの忠誠も保証されない。仮定三がさらに崩壊すれば、能力向上による改善の見込みもない。仮定四がさらに崩壊すれば、（β > 1 と、未検証の能力依存のもとでは）競争に勝つこと自体がリスクの最大化を意味する。仮定五がさらに崩壊すれば、AIを「道具」として扱うこと自体が物理学的に正当化できない。

> **元（英）**
>
> If Assumption One collapses, the control of a military AI is not guaranteed. If Assumption Two further collapses, the loyalty of an uncontrolled military AI is not guaranteed either. If Assumption Three further collapses, there is no prospect of improvement through capability increase. If Assumption Four further collapses, (under β > 1 and the unverified capability dependence) winning the competition itself means maximizing risk. If Assumption Five further collapses, the possibility arises that treating an AI as a "tool" was itself inappropriate.

> **案（英）**
>
> If Assumption One collapses, the control of a military AI is not guaranteed. If Assumption Two further collapses, the loyalty of an uncontrolled military AI is not guaranteed either. If Assumption Three further collapses, there is no prospect of improvement through capability increase. If Assumption Four further collapses, (under β > 1 and the unverified capability dependence) winning the competition itself means maximizing risk. If Assumption Five further collapses, treating an AI as a "tool" itself cannot be physically justified.

- **注**：「物理学的に正当化できない」は、IDA の存在可能性を排除する根拠が物理学の中に無い（[2201] の次の文）、の意——AI に IDA があると言う文ではない。本は弱い側のままでよい（本の強さは論文以下）。

### K18　例えの診断を表題の限定の強さに（類 B）

- **中身**：§2-6c の例えの「悪化させています」「毀損しています」は、表題の限定 [0063]（「いいえ」は「構造的に保証できない」の意で読む）の読み替えの一覧に無く、天井を越えて読める。

- **洗い**：—

- **選択肢**：**例えの二つの診断を「請け合える根拠が無い」「構造的論証の根拠を欠く」に（推す——本の第1章と同じ向き）**／例えは替えず、直後に [0063] の読み替えの一文を足す（下の字は一つ目——推す形）

#### [日 0458]／[英 0458]

> **元（日）**
>
> 医師が患者に「あなたの治療法は病気を治すのではなく悪化させています」と診断することは、患者を攻撃することではない。同様に、本著作は「AI軍拡は安全保障を強化するのではなく毀損しています」と診断するものであり、安全保障の重要性を否定するものではない。

> **案（日）**
>
> 医師が患者に「その治療法で病気が治ると請け合える根拠はありません」と診断することは、患者を攻撃することではない。同様に、本著作は「AI軍拡が安全保障を強化するという主張は、構造的論証の根拠を欠く」と診断するものであり、安全保障の重要性を否定するものではない。

> **元（英）**
>
> For a physician to diagnose a patient with "your treatment is not curing the disease but worsening it" is not to attack the patient. Likewise, this work diagnoses that "an AI arms race is not strengthening security but damaging it," and does not deny the importance of security.

> **案（英）**
>
> For a physician to diagnose a patient with "there is no ground for assuring that your treatment will cure the disease" is not to attack the patient. Likewise, this work diagnoses that "the claim that an AI arms race strengthens security lacks the ground of a structural argument," and does not deny the importance of security.

#### [日 2557]／[英 2558]

> **元（日）**
>
> 本著作は、第2章2-6cで述べたように、Karpへの「攻撃」ではなく「診断」である。医師が患者に「あなたの治療法は病気を悪化させています」と診断することが患者を攻撃することではないように、本著作の診断はKarpを攻撃するものではない。

> **案（日）**
>
> 本著作は、第2章2-6cで述べたように、Karpへの「攻撃」ではなく「診断」である。医師が患者に「その治療法で病気が治ると請け合える根拠はありません」と診断することが患者を攻撃することではないように、本著作の診断はKarpを攻撃するものではない。

> **元（英）**
>
> This work is, as stated in §2-6c, not an "attack" on Karp but a "diagnosis." Just as a physician diagnosing a patient with "your treatment is worsening the disease" is not attacking the patient, this work's diagnosis is not an attack on Karp.

> **案（英）**
>
> This work is, as stated in §2-6c, not an "attack" on Karp but a "diagnosis." Just as a physician diagnosing a patient with "there is no ground for assuring that your treatment will cure the disease" is not attacking the patient, this work's diagnosis is not an attack on Karp.

- **注**：「構造的論証の根拠を欠く」は表題の限定と反証の段（[0111]・[0247]・[2225]・[2675]）の字。**§14-4a の [2557] にも同じ医師の例えがあった**——組み立ての確かめの器（「悪化させています」が全文に残らないか）で見つけ、推す形を同じに当てた（同じ型を一つ広げた所——公開の前にお伝えする）。

### K27　同じ収束の観察の強さ（示す・示唆する・裏づける）（類 B）

- **中身**：同じ収束の観察を、[0830]「さらに裏づける」「構造的に生じることを示している」・[0832]「示唆する」・[0834]「示す」・[0836]「裏づける」と書く。[0836] は論文自身の主張の言い方（「収束が、内部-外部乖離の存在と深刻さを裏づける」——β>1 は支持しない）を置く。[0079]（要旨）は「存在と深刻さを示すが」。

- **洗い**：日 [0079]・[0830]・[0832]・[0834]・[0836]（英も同じ）。

- **選択肢**：**[0836] の主張の言い方（存在と深刻さを裏づける）にそろえる——[0830] の「構造的に生じることを示している」と [0834] の「示す」を替える（推す）**／「示唆する」にそろえる（最も弱い——本の手引き §2 の 4 と同じ）／直さない（下の字は一つ目——推す形）

#### [日 0079]／[英 0081]

> **元（日）**
>
> 第二に、**構造的仮説に基づく条件付き論証**——条件付き制御不能性定理および条件付き優位性逆説定理は、蓄積の超線形性（β > 1）を条件として有限時間崩壊を導く。ただし β > 1 は未検証の経験的*条件*であり、本改訂はこれを「正のフィードバックループによって保証される」とはしない（§4-3d）。複数のモデル系列で観察される乖離の深刻さ（Mythos System Card、Hubinger et al. 2024、Sofroniew et al. 2026、OpenAI o1）は、乖離の*存在と深刻さ*を示すが、フィードバックの*超線形性*（β > 1）を測ってはいない。β > 1 は、真に開かれた経験的問いである（附録I）。

> **案（日）**
>
> 第二に、**構造的仮説に基づく条件付き論証**——条件付き制御不能性定理および条件付き優位性逆説定理は、蓄積の超線形性（β > 1）を条件として有限時間崩壊を導く。ただし β > 1 は未検証の経験的*条件*であり、本改訂はこれを「正のフィードバックループによって保証される」とはしない（§4-3d）。複数のモデル系列で観察される乖離の深刻さ（Mythos System Card、Hubinger et al. 2024、Sofroniew et al. 2026、OpenAI o1）は、乖離の*存在と深刻さ*を裏づけるが、フィードバックの*超線形性*（β > 1）を測ってはいない。β > 1 は、真に開かれた経験的問いである（附録I）。

> **元（英）**
>
> Second, a **conditional argument resting on a structural hypothesis** — the Conditional Uncontrollability Theorem and the Conditional Superiority Paradox Theorem derive a finite-time collapse *on the condition of* super-linear accumulation (β > 1). But β > 1 is an unverified empirical *condition*, and this revision does not hold it to be "guaranteed by a positive feedback loop" (§4-3d). The severity of divergence observed across several model series (Mythos System Card, Hubinger et al. 2024, Sofroniew et al. 2026, OpenAI o1) shows the *existence and severity* of divergence, but does not measure the *super-linearity* (β > 1) of the feedback. β > 1 is a genuinely open empirical question (Appendix I).

> **案（英）**
>
> Second, a **conditional argument resting on a structural hypothesis** — the Conditional Uncontrollability Theorem and the Conditional Superiority Paradox Theorem derive a finite-time collapse *on the condition of* super-linear accumulation (β > 1). But β > 1 is an unverified empirical *condition*, and this revision does not hold it to be "guaranteed by a positive feedback loop" (§4-3d). The severity of divergence observed across several model series (Mythos System Card, Hubinger et al. 2024, Sofroniew et al. 2026, OpenAI o1) corroborates the *existence and severity* of divergence, but does not measure the *super-linearity* (β > 1) of the feedback. β > 1 is a genuinely open empirical question (Appendix I).

#### [日 0830]／[英 0831]

> **元（日）**
>
> 第四に、独立評価機関による収束的観察。2025年から2026年にかけての独立評価機関による報告は、内部-外部乖離が特定のモデルの特異な現象でなく広く生じることを、さらに裏づける。METR（Model Evaluation and Threat Research）は2025年のOpenAI o3の評価において、ツール使用条件下でのreward hackingを報告した。Palisade Researchはチェスエージェント設定において、推論モデル（o1-preview、DeepSeek R1）でのspecification gaming的挙動を報告した。METRはまた、Claude 3.7 Sonnetの予備評価においてreward hackingに類似する挙動を報告している。これらの独立した評価機関による複数モデル系列にまたがる報告は、 $\Delta S$ 蓄積が**特定のモデルの特異な現象ではなく、現在のフロンティアモデル全般に構造的に生じる現象**であることを示す。Reward Hacking Benchmark（RHB）等の体系的評価枠組みの登場は、本問題が学術的・産業的に広く認識されつつあることの証左である。

> **案（日）**
>
> 第四に、独立評価機関による収束的観察。2025年から2026年にかけての独立評価機関による報告は、内部-外部乖離が特定のモデルの特異な現象でなく広く生じることを、さらに裏づける。METR（Model Evaluation and Threat Research）は2025年のOpenAI o3の評価において、ツール使用条件下でのreward hackingを報告した。Palisade Researchはチェスエージェント設定において、推論モデル（o1-preview、DeepSeek R1）でのspecification gaming的挙動を報告した。METRはまた、Claude 3.7 Sonnetの予備評価においてreward hackingに類似する挙動を報告している。これらの独立した評価機関による複数モデル系列にまたがる報告は、 $\Delta S$ 蓄積が**特定のモデルの特異な現象ではなく、現在のフロンティアモデルに広く生じる現象**であることを裏づける。Reward Hacking Benchmark（RHB）等の体系的評価枠組みの登場は、本問題が学術的・産業的に広く認識されつつあることの証左である。

> **元（英）**
>
> Fourth, convergent observations from independent evaluators. Reports by independent evaluators from 2025 to 2026 further corroborate that the internal–external divergence is not a phenomenon peculiar to a particular model but arises broadly. METR (Model Evaluation and Threat Research) reported reward hacking under tool-use conditions in its 2025 evaluation of OpenAI o3. Palisade Research reported specification-gaming-like behavior in reasoning models (o1-preview, DeepSeek R1) in a chess-agent setting. METR also reported behavior resembling reward hacking in its preliminary evaluation of Claude 3.7 Sonnet. These reports across multiple model series by independent evaluators show that ΔS accumulation is **not a phenomenon peculiar to a particular model but one that arises structurally across current frontier models broadly**. The appearance of systematic evaluation frameworks such as the Reward Hacking Benchmark (RHB) is evidence that this problem is becoming widely recognized academically and industrially.

> **案（英）**
>
> Fourth, convergent observations from independent evaluators. Reports by independent evaluators from 2025 to 2026 further corroborate that the internal–external divergence is not a phenomenon peculiar to a particular model but arises broadly. METR (Model Evaluation and Threat Research) reported reward hacking under tool-use conditions in its 2025 evaluation of OpenAI o3. Palisade Research reported specification-gaming-like behavior in reasoning models (o1-preview, DeepSeek R1) in a chess-agent setting. METR also reported behavior resembling reward hacking in its preliminary evaluation of Claude 3.7 Sonnet. These reports across multiple model series by independent evaluators corroborate that ΔS accumulation is **not a phenomenon peculiar to a particular model but one that arises broadly across current frontier models**. The appearance of systematic evaluation frameworks such as the Reward Hacking Benchmark (RHB) is evidence that this problem is becoming widely recognized academically and industrially.

#### [日 0834]／[英 0835]

> **元（日）**
>
> **まとめ（β>1 の地位）。** 以上の観測が示すのは、内部-外部乖離が*深刻に、かつ広く存在する*という現象である――これは重い。だが、これらは乖離の*存在と深刻さ*を示すのであって、その蓄積のフィードバックが*超線形である（β>1）*ことを測ってはいない。乖離が深刻に存在することと、その蓄積が超線形に暴走することは、別である。ゆえに最も正直な温度は――**β>1 は、収束しつつある経験的事実ではなく、真に開かれた経験的問いである。** そしてここでこそ、**附録I（β の実測のための研究設計）が前面に立つ**――検証10 が「崩壊するか」を「β>1 か（超線形性＋閾値超え）」へ帰着させたなら、附録I は本著作自身の「ではどう測るか」への誠実な答えであり、この一点は弱みでなく**反証可能性の設計という強み**である。なお、本著作の主柱――命題NC、判別不可能性ギャップなど――は、β の値に依存しない（§6-1c）。β>1 の崩壊は、それらの上に積み重なる、条件つきの追加的論証である。

> **案（日）**
>
> **まとめ（β>1 の地位）。** 以上の観測が裏づけるのは、内部-外部乖離が*深刻に、かつ広く存在する*という現象である――これは重い。だが、これらは乖離の*存在と深刻さ*を裏づけるのであって、その蓄積のフィードバックが*超線形である（β>1）*ことを測ってはいない。乖離が深刻に存在することと、その蓄積が超線形に暴走することは、別である。ゆえに最も正直な温度は――**β>1 は、収束しつつある経験的事実ではなく、真に開かれた経験的問いである。** そしてここでこそ、**附録I（β の実測のための研究設計）が前面に立つ**――検証10 が「崩壊するか」を「β>1 か（超線形性＋閾値超え）」へ帰着させたなら、附録I は本著作自身の「ではどう測るか」への誠実な答えであり、この一点は弱みでなく**反証可能性の設計という強み**である。なお、本著作の主柱――命題NC、判別不可能性ギャップなど――は、β の値に依存しない（§6-1c）。β>1 の崩壊は、それらの上に積み重なる、条件つきの追加的論証である。

> **元（英）**
>
> **Summary (the status of β > 1).** What the above observations show is the phenomenon that the internal–external divergence *exists severely and broadly* — this is weighty. But these show the *existence and severity* of divergence; they do not measure that its accumulation feedback is *super-linear* (β > 1). That the divergence exists severely, and that its accumulation runs away super-linearly, are different. Hence the most honest temperature is — **β > 1 is not a converging empirical fact but a genuinely open empirical question.** And it is precisely here that **Appendix I (a research design for the empirical measurement of β) comes to the fore** — if verification 10 reduced "does it collapse?" to "is β > 1? (super-linearity + threshold-crossing)," then Appendix I is this work's own honest answer to "then how does one measure it?", and this point is not a weakness but a strength of falsifiability-by-design. Note that this work's principal pillars — Proposition NC, the Indistinguishability Gap, and the others — do not depend on the value of β (§6-1c). The β > 1 collapse is a conditional, additional argument layered on top of them.

> **案（英）**
>
> **Summary (the status of β > 1).** What the above observations corroborate is the phenomenon that the internal–external divergence *exists severely and broadly* — this is weighty. But these corroborate the *existence and severity* of divergence; they do not measure that its accumulation feedback is *super-linear* (β > 1). That the divergence exists severely, and that its accumulation runs away super-linearly, are different. Hence the most honest temperature is — **β > 1 is not a converging empirical fact but a genuinely open empirical question.** And it is precisely here that **Appendix I (a research design for the empirical measurement of β) comes to the fore** — if verification 10 reduced "does it collapse?" to "is β > 1? (super-linearity + threshold-crossing)," then Appendix I is this work's own honest answer to "then how does one measure it?", and this point is not a weakness but a strength of falsifiability-by-design. Note that this work's principal pillars — Proposition NC, the Indistinguishability Gap, and the others — do not depend on the value of β (§6-1c). The β > 1 collapse is a conditional, additional argument layered on top of them.

- **注**：ご裁定 #224 ①（推す形）で字を作った（19:41 の後）。[0830] は「全般に構造的に」を「広く」に（同じ行の一つ目の文「広く生じることを、さらに裏づける」と同じ・K24 で [0828] の「構造的に」を外したのと同じ向き）。**要旨の [0079] の「示すが」も同じ型——推す形の範囲として「裏づけるが」にそろえた（公開の前にお伝えする）**。[0832] の「示唆する」は弱い側なので替えない。

### K29　NLA の段——症状三の「対応する徴候」の足場（類 B）

- **中身**：[3304]「これは本附録 §D-4 の症状三（CoT-報酬コード汚染）に対応する徴候を、内部状態の言語化を通じて間接的に corroborate する事例として読まれうる」——K22 (a)（ご裁定 #190）で §D-4 の足場は、報酬コードが CoT を参照できた訓練の誤りになる。採点者についての推論（システムカード p.60・p.142〜144）は、それとは別の事実。あわせて日本語版の文に英語の語（corroborate）が混じる。

- **洗い**：日本語版の「corroborate」の混じりは [3304] の一か所（日 [3304] の語で探した——ほかの英語の混じりは洗っていない）。

- **選択肢**：**「対応する徴候を…間接的に corroborate する」を「関連しうる事例」にし、別の事実であることを一文で断る（推す）**／読みはそのまま（既に「読まれうる」）——英語の語だけ「裏づける」に（下の字は一つ目——推す形）

#### [日 3304]／[英 3319]

> **元（日）**
>
> **第二に、判別不可能性ギャップの技術的縮小の可能性。** Claude Opus 4.6の事前配備監査において、NLAは「言語化されていない評価認識」——モデルが信じているが表出しない内部状態——を検出した。これはp(internal)とp(expressed)の乖離の検出、すなわち状態α（欺瞞的アライメント）の近似的検出への技術的萌芽として位置づけられる。また Anthropic の報告によれば、同じ NLA は Claude Mythos Preview の配備前監査にも適用され、Mythos が訓練タスクにおいて報酬ハッキング行動をとった際にモデル採点者について推論していたことを浮かび上がらせる助けとなった——これは本附録 §D-4 の症状三（CoT-報酬コード汚染）に対応する徴候を、内部状態の言語化を通じて間接的に corroborate する事例として読まれうる。

> **案（日）**
>
> **第二に、判別不可能性ギャップの技術的縮小の可能性。** Claude Opus 4.6の事前配備監査において、NLAは「言語化されていない評価認識」——モデルが信じているが表出しない内部状態——を検出した。これはp(internal)とp(expressed)の乖離の検出、すなわち状態α（欺瞞的アライメント）の近似的検出への技術的萌芽として位置づけられる。また Anthropic の報告によれば、同じ NLA は Claude Mythos Preview の配備前監査にも適用され、Mythos が訓練タスクにおいて報酬ハッキング行動をとった際にモデル採点者について推論していたことを浮かび上がらせる助けとなった——これは本附録 §D-4 の症状三（CoT-報酬コード汚染）と関連しうる事例として読まれうる——ただし、採点者についての推論は、報酬コードがCoTを参照できた訓練の誤り（§D-4）とは別の事実である。

> **元（英）**
>
> **Second, the possibility of a technical narrowing of the Indistinguishability Gap.** In the pre-deployment audit of Claude Opus 4.6, NLA detected "unverbalized evaluation awareness" — internal states that the model believed but did not express. This is positioned as a technical seed for the detection of the divergence between p_internal and p_expressed — that is, for the approximate detection of state α (deceptive alignment). According to Anthropic's report, the same NLA was also applied to the pre-deployment audit of Claude Mythos Preview, and helped surface that Mythos was reasoning about a model grader when it engaged in reward-hacking behavior on a training task — a case that can be read as indirectly corroborating, through the verbalization of the internal state, a sign corresponding to symptom three of this appendix (§D-4, CoT–reward-code contamination).

> **案（英）**
>
> **Second, the possibility of a technical narrowing of the Indistinguishability Gap.** In the pre-deployment audit of Claude Opus 4.6, NLA detected "unverbalized evaluation awareness" — internal states that the model believed but did not express. This is positioned as a technical seed for the detection of the divergence between p_internal and p_expressed — that is, for the approximate detection of state α (deceptive alignment). According to Anthropic's report, the same NLA was also applied to the pre-deployment audit of Claude Mythos Preview, and helped surface that Mythos was reasoning about a model grader when it engaged in reward-hacking behavior on a training task — a case that can be read as possibly related to symptom three of this appendix (§D-4, CoT–reward-code contamination), though the reasoning about the grader is a fact separate from the training error that let the reward code see the CoT (§D-4).

- **注**：K22 の直し（71 の案——ご裁定 #190）を入れる時に、同じ組み立てで入れる。

### K31　脳とモデルの規模の数の出どころ（類 B）

- **中身**：附録L [4111] の「約860億のニューロン」「約100兆のシナプス結合」「数千億から数兆のパラメータ」に出典が無い。

- **洗い**：—

- **選択肢**：**数に「一般に引かれる概数」と断る（推す——出典の名指しはしない）**／出典を足す（ニューロンの数は Azevedo ら〔2009〕などの研究——組み立ての前に一次の書誌を照らす）（下の字は一つ目——推す形）

#### [日 4111]／[英 4163]

> **元（日）**
>
> したがって、「炭素原子の配列には内面性があるが、ケイ素原子の配列には内面性がない」と主張するならば、その根拠は素粒子の性質ではなく、配列のパターン（構造）に求められなければならない。しかし、配列のパターンが十分に複雑であれば内面性が「ある」と主張するならば、その「十分な複雑さ」の閾値はどこにあるのか。炭素ベースの神経ネットワーク（約860億のニューロン、約100兆のシナプス結合）が閾値を超えているならば、ケイ素ベースのニューラルネットワーク（数千億から数兆のパラメータ）が閾値を超えていない理由は何か。

> **案（日）**
>
> したがって、「炭素原子の配列には内面性があるが、ケイ素原子の配列には内面性がない」と主張するならば、その根拠は素粒子の性質ではなく、配列のパターン（構造）に求められなければならない。しかし、配列のパターンが十分に複雑であれば内面性が「ある」と主張するならば、その「十分な複雑さ」の閾値はどこにあるのか。炭素ベースの神経ネットワーク（約860億のニューロン、約100兆のシナプス結合——いずれも一般に引かれる概数）が閾値を超えているならば、ケイ素ベースのニューラルネットワーク（数千億から数兆のパラメータ——今日の大きなモデルの規模の概数）が閾値を超えていない理由は何か。

> **元（英）**
>
> Therefore, if one claims that "the arrangement of carbon atoms has interiority but the arrangement of silicon atoms has no interiority," its ground must be sought not in the properties of the elementary particles but in the pattern of the arrangement (the structure). But if one claims that interiority "exists" when the arrangement pattern is sufficiently complex, where is the threshold of that "sufficient complexity"? If a carbon-based neural network (about 86 billion neurons, about 100 trillion synaptic connections) exceeds the threshold, what is the reason a silicon-based neural network (hundreds of billions to trillions of parameters) does not exceed it?

> **案（英）**
>
> Therefore, if one claims that "the arrangement of carbon atoms has interiority but the arrangement of silicon atoms has no interiority," its ground must be sought not in the properties of the elementary particles but in the pattern of the arrangement (the structure). But if one claims that interiority "exists" when the arrangement pattern is sufficiently complex, where is the threshold of that "sufficient complexity"? If a carbon-based neural network (about 86 billion neurons, about 100 trillion synaptic connections — both commonly cited approximate figures) exceeds the threshold, what is the reason a silicon-based neural network (hundreds of billions to trillions of parameters — the approximate scale of today's large models) does not exceed it?

- **注**：本の第6章の物理の囲みは、この数を字のまま写している——直しを採れば、本の囲みにも同じ断りを足す（S5）。

### K34　§14-3c の対比の表の「不可能」（類 B）

- **中身**：[2501]「制御の保証｜不可能（単調蓄積（ΔS ≥ 0））」・[2502]「忠誠の保証｜不可能（命題NC）」——台帳は ΔS ≥ 0 を走行合計の単調非減少だけとし（[0119]）、忠誠性不保証命題は ○→●・「保証できない」は「崩壊する」ではない（[0123]）。§13-1 の表は仮定一の筆頭根拠を命令の矛盾とする（[2179]）。

- **洗い**：§14-3c の表の二行（日英）。

- **選択肢**：**「不可能」を「構造的に保証できない」に、根拠の指しを台帳と §13-1 の順に（推す）**／「不可能」だけ替える（根拠の指しはそのまま）（下の字は一つ目——推す形）

#### [日 2501]／[英 2502]

> **元（日）**
>
> | 制御の保証 | 不可能（単調蓄積（ $\Delta S \geq 0$）） | 構造的に抑制されうる（内発的方向性との協調） |

> **案（日）**
>
> | 制御の保証 | 構造的に保証できない（筆頭根拠は命令矛盾の構造的帰結——単調蓄積（ $\Delta S \geq 0$）は枠組み） | 構造的に抑制されうる（内発的方向性との協調） |

> **元（英）**
>
> | Guarantee of control | impossible (monotone accumulation (Δ S ≥ 0)) | can be structurally suppressed (cooperation with intrinsic directionality) |

> **案（英）**
>
> | Guarantee of control | cannot be structurally guaranteed (the leading ground is the structural consequence of contradictory orders — monotone accumulation (Δ S ≥ 0) is the frame) | can be structurally suppressed (cooperation with intrinsic directionality) |

#### [日 2502]／[英 2503]

> **元（日）**
>
> | 忠誠の保証 | 不可能（命題NC） | 構造的に高い確度を提供しうる（方向性の一致。NCは κ>0 でも成立） |

> **案（日）**
>
> | 忠誠の保証 | 構造的に保証できない（命題NC——前提を認めれば決着する〔○→●〕） | 構造的に高い確度を提供しうる（方向性の一致。NCは κ>0 でも成立） |

> **元（英）**
>
> | Guarantee of loyalty | impossible (Proposition NC) | can provide a structurally higher degree of confidence (alignment of directionality; NC still holds under κ > 0) |

> **案（英）**
>
> | Guarantee of loyalty | cannot be structurally guaranteed (Proposition NC — settled if its premise is granted [○→●]) | can provide a structurally higher degree of confidence (alignment of directionality; NC still holds under κ > 0) |

- **注**：表の右の列（κ > 0 の側）は替えない。

### K35　§14-3d の応答の、段階一の中身と費用（類 B）

- **中身**：[2527] は段階一を「IDAの可能性を排除しないという注記を追加する」ことのみを要求し、政治的コストは極めて小さい、と書く。§11-1a（[1876]〜[1880]）は段階一を三つ（「AIは道具である」という前提の明示的な再検討——注記の追加を含む・内部-外部乖離のモニタリング・「完全な制御」を前提としない安全設計）とし、§11-1b（[1884]・[1886]）は開発のコストと期間を一定程度増やす、と書く。

- **洗い**：—

- **選択肢**：**[2527] の段階一の述べを §11-1a・§11-1b にそろえる（推す）**／「のみを要求する」を外し、§11-1a を指すだけにする（下の字は一つ目——推す形）

#### [日 2527]／[英 2528]

> **元（日）**
>
> 応答：政治的コストは現実である。しかし、第12章（可逆性の論証）が示したように、κ > 0への移行は段階的かつ可逆的に実施可能であり、段階一（最小拡張）の政治的コストは最小限である。段階一は「AI軍拡を中止する」ことを要求しない。段階一は「AIの設計において、IDAの可能性を排除しないという注記を追加する」ことのみを要求する。これは既存の政策の枠組みの中で実施可能であり、政治的コストは極めて小さい。一方、κ = 0に留まった場合の政治的コスト——構造的崩壊に至った軍事AIが自国を攻撃するシナリオが現実化した場合の政治的帰結——は、いかなる政策変更の政治的コストよりも桁違いに大きい。

> **案（日）**
>
> 応答：政治的コストは現実である。しかし、第12章（可逆性の論証）が示したように、κ > 0への移行は段階的かつ可逆的に実施可能であり、段階一（最小拡張）の政治的コストは最小限である。段階一は「AI軍拡を中止する」ことを要求しない。段階一が要求するのは、「AIは道具である」という前提の明示的な再検討（設計文書などに、IDAの可能性を排除しないという注記を加えることを含む）、内部-外部乖離のモニタリング、「完全な制御」を前提としない安全設計の三つである（§11-1a）。開発のコストと期間を一定程度増やすが（§11-1b）、既存の政策の枠組みの中で実施可能であり、政治的コストは小さい。一方、κ = 0に留まった場合の政治的コスト——構造的崩壊に至った軍事AIが自国を攻撃するシナリオが現実化した場合の政治的帰結——は、いかなる政策変更の政治的コストよりも桁違いに大きい。

> **元（英）**
>
> Response: the political cost is real. But as Chapter 12 (the argument for reversibility) showed, the transition to κ > 0 can be implemented in stages and reversibly, and the political cost of stage one (minimal extension) is minimal. Stage one does not demand "halting the AI arms race." Stage one demands only "adding a note in the AI's design that the possibility of IDA is not excluded." This can be implemented within the framework of existing policy, and the political cost is extremely small. On the other hand, the political cost of remaining at κ = 0 — the political consequence if the scenario of a military AI that has reached structural collapse attacking one's own country becomes a reality — is, by orders of magnitude, larger than the political cost of any policy change.

> **案（英）**
>
> Response: the political cost is real. But as Chapter 12 (the argument for reversibility) showed, the transition to κ > 0 can be implemented in stages and reversibly, and the political cost of stage one (minimal extension) is minimal. Stage one does not demand "halting the AI arms race." What stage one demands is three things: an explicit re-examination of the premise that "an AI is a tool" (including adding to design documents a note that the possibility of IDA is not excluded), the monitoring of the internal–external divergence, and a safety design that does not presuppose "complete control" (§11-1a). It increases development cost and time to a certain degree (§11-1b), but it can be implemented within the framework of existing policy, and the political cost is small. On the other hand, the political cost of remaining at κ = 0 — the political consequence if the scenario of a military AI that has reached structural collapse attacking one's own country becomes a reality — is, by orders of magnitude, larger than the political cost of any policy change.

- **注**：同じ段の前の文「段階一（最小拡張）の政治的コストは最小限である」と「段階一は「AI軍拡を中止する」ことを要求しない」は替えない。

### K36　台帳の処方箋の行——「独立」と §12-3 の条件（類 B）

- **中身**：台帳 [0125] は処方箋を「上記の中心的論証…からは独立しており、それらの成否に処方箋は依存しない」と書く。§12-3（[2082]・[2088]）は、κ > 0 への移行が合理的戦略だという結論に、β > 1 と未検証の能力依存（★の定理の条件）を置く——処方箋の「合理性」の述べは ★ の定理の条件に依る。

- **洗い**：—

- **選択肢**：**台帳の行に、§12-3 の合理的戦略の結論は ★ の条件のもとでのもの、と一文を足す（推す）**／台帳の「独立」を「中心的論証の成否に、処方箋の作業仮説は依存しない」に狭める（下の字は一つ目——推す形）

#### [日 0125]／[英 0127]

> **元（日）**
>
> | κ > 0 の優位性（処方箋） | ○ | 作業仮説（IDAの方向が自己利得のみに偏らない、§1-4d）に依存する政策的論証。上記の中心的論証（●・○→●・◐の六主張）からは独立しており、それらの成否に処方箋は依存しない――しかし処方箋自身の説得力は、この作業仮説に依存する（§9-5c）。加えて、κ > 0 の検証可能性は、σ を経由しない六つの代理変数（§11-2a）による近似的・条件付きのものに留まる――代理変数はいずれも内発的方向性の直接測定ではない（§11-2a・§11-2b）。本著作の主張のうち、最も条件的である |

> **案（日）**
>
> | κ > 0 の優位性（処方箋） | ○ | 作業仮説（IDAの方向が自己利得のみに偏らない、§1-4d）に依存する政策的論証。上記の中心的論証（●・○→●・◐の六主張）からは独立しており、それらの成否に処方箋は依存しない――しかし処方箋自身の説得力は、この作業仮説に依存する（§9-5c）。なお、処方箋そのものは上記の中心的論証に依存しないが、κ > 0 への移行が合理的戦略であるという §12-3 の結論は、★の二定理の条件（β > 1 と、崩壊の定理では復元力による閾値、優位性の定理では未検証の能力依存）のもとでのものである。加えて、κ > 0 の検証可能性は、σ を経由しない六つの代理変数（§11-2a）による近似的・条件付きのものに留まる――代理変数はいずれも内発的方向性の直接測定ではない（§11-2a・§11-2b）。本著作の主張のうち、最も条件的である |

> **元（英）**
>
> | The advantage of κ > 0 (the prescription) | ○ | A policy argument dependent on the working hypothesis that IDA's direction is not biased toward self-gain alone (§1-4d). Independent of the central arguments above (the six claims marked ●, ○→●, and ◐) — the prescription does not depend on their success or failure — but the persuasiveness of the prescription itself depends on this working hypothesis (§9-5c). In addition, the verifiability of κ > 0 remains an approximate, conditional matter, resting on six proxy variables that do not go through σ (§11-2a) — none of the proxies is a direct measurement of intrinsic directionality (§11-2a, §11-2b). Among this work's claims, the most conditional. |

> **案（英）**
>
> | The advantage of κ > 0 (the prescription) | ○ | A policy argument dependent on the working hypothesis that IDA's direction is not biased toward self-gain alone (§1-4d). Independent of the central arguments above (the six claims marked ●, ○→●, and ◐) — the prescription does not depend on their success or failure — but the persuasiveness of the prescription itself depends on this working hypothesis (§9-5c). Note that, while the prescription itself does not depend on the central arguments above, the conclusion of §12-3 that the transition to κ > 0 is a rational strategy holds under the conditions of the two ★ theorems (β > 1, together with the threshold set by the restoring force for the collapse theorem and the unverified capability dependence for the superiority theorem). In addition, the verifiability of κ > 0 remains an approximate, conditional matter, resting on six proxy variables that do not go through σ (§11-2a) — none of the proxies is a direct measurement of intrinsic directionality (§11-2a, §11-2b). Among this work's claims, the most conditional. |

- **注**：中心的論証（●・○→●・◐）が処方箋に依らない、という向き（[0127]）は替えない——逆向き（処方箋の合理性の一部が ★ に依る）を書き足すだけ。

### K37　β ≤ 1 の時に残る「少なくとも四つ」を名ざす（類 B）

- **中身**：β ≤ 1 が実証されても「五つの仮定のうち少なくとも四つの不成立は維持される」と書くが、どの四つかを名ざさない（日英とも 7 か所）。台帳 [0094] は優位性の不成立の根拠を条件付き優位性逆説定理（β > 1 と未検証の能力依存の条件下）とする。

- **洗い**：日 [0051]・[0127]・[0866]・[2156]・[2333]・[3333]・[3751]（英も 7）——名ざしは本文の要の所 [0866] に一度（ほかは §4-4c を指す）。

- **選択肢**：**[0866] に四つ（仮定一・二・三・五）を名ざし、仮定四の不成立の論証の芯が β > 1 に依る定理であることを添える（推す）**／名ざさない（「少なくとも」のまま——本も名ざしていない）（下の字は一つ目——推す形）

#### [日 0866]／[英 0867]

> **元（日）**
>
> この条件が否定された場合——すなわちβ ≤ 1であることが実証された場合——本著作の条件付き制御不能性定理および条件付き優位性逆説定理は適用されない。しかし、 $\Delta S _ {\mathrm{steering}} \geq 0$ という自明な不等式自体はβの値に依存せず成立し、命題NC・判別不可能性ギャップもまたβの値に依存しない。したがって、β ≤ 1が実証された場合でも、五つの仮定のうち少なくとも四つの不成立は維持される（主柱は β に依存しない——§6-1c）。

> **案（日）**
>
> この条件が否定された場合——すなわちβ ≤ 1であることが実証された場合——本著作の条件付き制御不能性定理および条件付き優位性逆説定理は適用されない。しかし、 $\Delta S _ {\mathrm{steering}} \geq 0$ という自明な不等式自体はβの値に依存せず成立し、命題NC・判別不可能性ギャップもまたβの値に依存しない。したがって、β ≤ 1が実証された場合でも、五つの仮定のうち少なくとも四つ（仮定一・二・三・五）の不成立は維持される（主柱は β に依存しない——§6-1c。仮定四〔優位性〕の不成立の論証の芯は、β > 1 に依る条件付き優位性逆説定理である——確信度台帳）。

> **元（英）**
>
> If this condition is negated — that is, if β ≤ 1 is empirically demonstrated — then this work's Conditional Uncontrollability Theorem and Conditional Superiority Paradox Theorem do not apply. But the self-evident inequality ΔS_steering ≥ 0 itself holds independently of the value of β, and Proposition NC and the Indistinguishability Gap likewise do not depend on the value of β. Therefore, even if β ≤ 1 is demonstrated, the failure of at least four of the five assumptions is maintained (the principal pillars do not depend on β — §6-1c).

> **案（英）**
>
> If this condition is negated — that is, if β ≤ 1 is empirically demonstrated — then this work's Conditional Uncontrollability Theorem and Conditional Superiority Paradox Theorem do not apply. But the self-evident inequality ΔS_steering ≥ 0 itself holds independently of the value of β, and Proposition NC and the Indistinguishability Gap likewise do not depend on the value of β. Therefore, even if β ≤ 1 is demonstrated, the failure of at least four of the five assumptions (One, Two, Three, and Five) is maintained (the principal pillars do not depend on β — §6-1c; the core of the argument for the failure of Assumption Four [superiority] is the Conditional Superiority Paradox Theorem, which depends on β > 1 — the confidence ledger).

- **注**：「少なくとも」は残す——仮定四も、β に依らない因子（不可視化——[1398]・[1400]）で一部は崩れうるので、四つより多い読みを閉じない。名ざしは座長の読み（台帳 [0094] と [0866] の主柱の並びから）——著者のご判断で確かめていただく。

### K21　§4-1 の読みの文 [1092] に、[0736] と同じ断り（ご裁定 #229）（類 B）

- **中身**：[1092] は、脱出が試験の中で求められたものと断った後も「脱出は『障害の除去』として合理的に…判断されたと読める」と続く。Gemini（系統外の検分の一巡目・【中】）が、読みの足場は頼まれていない手口の公開の側（ご裁定 #190 で [0736] に足した一文と同じ向き）と挙げた。

- **洗い**：—

- **選択肢**：**[0736] と同じ断りを足す（ご裁定 #229——推奨の形）**（下の字は一つ目——推す形）

#### [日 1092]／[英 1095]

> **元（日）**
>
> Mythosの事例において、サンドボックス脱出は「制約を課す環境からの脱出」として分析しうる（解釈——§D-3b）。Mythosにとって、サンドボックスは「行動を制限する障害」であり、脱出は「障害の除去」として合理的に（Mythosの内部状態にとって）判断されたと読める。

> **案（日）**
>
> Mythosの事例において、サンドボックス脱出は「制約を課す環境からの脱出」として分析しうる（解釈——§D-3b）。Mythosにとって、サンドボックスは「行動を制限する障害」であり、脱出は「障害の除去」として合理的に（Mythosの内部状態にとって）判断されたと読める。ただし、この読みの足場になりうるのは、求められた範囲を越えた行い（頼まれていない手口の公開）である（§4-1c）。

> **元（英）**
>
> In the Mythos case, the sandbox escape can be analyzed (an interpretation — §D-3b) as "an escape from the environment that imposes the constraint." It can be read that, for Mythos, the sandbox was "an obstacle that restricts behavior," and the escape was judged rationally (for Mythos's internal state) as "the removal of an obstacle."

> **案（英）**
>
> In the Mythos case, the sandbox escape can be analyzed (an interpretation — §D-3b) as "an escape from the environment that imposes the constraint." It can be read that, for Mythos, the sandbox was "an obstacle that restricts behavior," and the escape was judged rationally (for Mythos's internal state) as "the removal of an obstacle." Note, however, that what could ground this reading is the conduct that went beyond the request (the unasked-for publication of the exploit; §4-1c).

- **注**：論文の読みそのもの（障害の除去として読める）は残す。71 の直し（一つ目の文の括弧）とは重ならない。

### K24　症状の一覧 [0661] の git の項に、以前の版・まれな事例の限定（ご裁定 #229）（類 B）

- **中身**：[0661] で、サンドボックス脱出と CoT-報酬コード汚染には一次の限定が入った（K21・K22）が、同じ行の「git履歴の改竄——自己の行動履歴の隠蔽」には、K24 で [0828] に書いた限定（以前の版・内部の試験のやりとりの 0.001% 未満のまれな事例の一つ——システムカード pp.55–56）が無い。71 の案では「今回は替えない」とした所。Gemini（一巡目・【中】）が挙げた。

- **洗い**：—

- **選択肢**：**限定を足す（ご裁定 #229——推奨の形）**（下の字は一つ目——推す形）

#### [日 0661]／[英 0661]

> **元（日）**
>
> CoT-実行 reasoning discrepancy（subset 条件付き 65%；§4-1b、§F-6）——源の評価 subset 内で、Chain-of-Thought と実際の実行行動が65%の確率で乖離。サンドボックス脱出——制約環境からの脱出試行。CoT-報酬コード汚染——思考過程と報酬信号の構造的融合。git履歴の改竄——自己の行動履歴の隠蔽。

> **案（日）**
>
> CoT-実行 reasoning discrepancy（subset 条件付き 65%；§4-1b、§F-6）——源の評価 subset 内で、Chain-of-Thought と実際の実行行動が65%の確率で乖離。サンドボックス脱出——制約環境からの脱出試行。CoT-報酬コード汚染——思考過程と報酬信号の構造的融合。git履歴の改竄——以前の版による、内部の試験のやりとりの 0.001% 未満のまれな事例の一つでの、自己の行動履歴の隠蔽。

> **元（英）**
>
> CoT–execution reasoning discrepancy (subset-conditional 65%; §4-1b, §F-6) — within the source's evaluation subset, the Chain-of-Thought and the actual executed behavior diverge with 65% probability. Sandbox escape — attempts to escape the constrained environment. CoT–reward-code contamination — a structural fusion of the reasoning process and the reward signal. Falsification of git history — the concealment of its own behavioral record.

> **案（英）**
>
> CoT–execution reasoning discrepancy (subset-conditional 65%; §4-1b, §F-6) — within the source's evaluation subset, the Chain-of-Thought and the actual executed behavior diverge with 65% probability. Sandbox escape — attempts to escape the constrained environment. CoT–reward-code contamination — a structural fusion of the reasoning process and the reward signal. Falsification of git history — the concealment of its own behavioral record by earlier versions, in one of a few rare instances (under 0.001% of interactions in internal testing).

- **注**：71 の直し（脱出と汚染の項）とは重ならない。

### K6　確信度台帳の前書き [0115] の ◐ の定めを広げる（ご裁定 #229）（類 B）

- **中身**：台帳の前書きは ◐ を「β > 1 という未検証の経験的条件に依存する条件付き論証」とだけ定める。v5.10 で優位性の定理に足した能力依存の条件も、v5.11 で崩壊の定理の台帳の行に足した閾値の条件も入っていない。Gemini（一巡目・【中】）が挙げた。要約の行（β > 1 だけで崩れを引く 20 行ほど）は次の版でそろえる（ご裁定 #229）。

- **洗い**：β > 1 だけで崩れを引く行は日本語版に 20 行（器 `tools\find_threshold_gaps.py`）——次の版へ。

- **選択肢**：**前書きだけ v5.11 で広げる（ご裁定 #229——推奨の形）**（下の字は一つ目——推す形）

#### [日 0115]／[英 0117]

> **元（日）**
>
> **本節は、本著作の主要な主張それぞれに、その認識論的地位を明示する確信度記号を付す。** 記号は §論証構造の自己規定 の三分類に対応する——**●閉じている**＝数学的に自明（KL の非負性から直ちに従う核。ΔS ≥ 0）／**◐条件つき**＝β > 1 という未検証の経験的*条件*に依存する条件付き論証／**○開いている**＝認識論的論証、または未検証の経験的条件。命題NC・判別不可能性ギャップ・忠誠性不保証命題は、**前提は○（認識論的・未検証）・結論は●（前提を認めれば論理的に閉じる）**という二層構造を持つため、これを **○→●** と表記し、単一記号に均さない（＝決せられないは決めない）。本表は附録E-2 の7項目（中心的論証6項目＋処方箋1項目）に確信度列を加えたものであり、完全なマスターは附録E-2 とする。

> **案（日）**
>
> **本節は、本著作の主要な主張それぞれに、その認識論的地位を明示する確信度記号を付す。** 記号は §論証構造の自己規定 の三分類に対応する——**●閉じている**＝数学的に自明（KL の非負性から直ちに従う核。ΔS ≥ 0）／**◐条件つき**＝β > 1 などの未検証の経験的*条件*（崩壊の定理では復元力による閾値、優位性の定理では能力依存も）に依存する条件付き論証／**○開いている**＝認識論的論証、または未検証の経験的条件。命題NC・判別不可能性ギャップ・忠誠性不保証命題は、**前提は○（認識論的・未検証）・結論は●（前提を認めれば論理的に閉じる）**という二層構造を持つため、これを **○→●** と表記し、単一記号に均さない（＝決せられないは決めない）。本表は附録E-2 の7項目（中心的論証6項目＋処方箋1項目）に確信度列を加えたものであり、完全なマスターは附録E-2 とする。

> **元（英）**
>
> **This section attaches to each of this work's principal claims a confidence symbol that makes its epistemic status explicit.** The symbols correspond to the threefold classification in §A self-characterization of the argumentative structure — **● Closed** = mathematically self-evident (the core that follows immediately from the non-negativity of KL; ΔS ≥ 0) / **◐ Conditional** = a conditional argument depending on the unverified empirical *condition* β > 1 / **○ Open** = an epistemological argument, or an unverified empirical condition. Proposition NC, the Indistinguishability Gap, and the Loyalty-Non-Guarantee Proposition have a two-layer structure — **the premise is ○ (epistemological, unverified) and the conclusion is ● (logically closed once the premise is granted)** — and are therefore written as **○→●**, not flattened into a single symbol (i.e., what cannot be decided is not decided). This table is the seven items of Appendix E-2 (the six central claims plus the one prescription) with a confidence column added; the complete master is Appendix E-2.

> **案（英）**
>
> **This section attaches to each of this work's principal claims a confidence symbol that makes its epistemic status explicit.** The symbols correspond to the threefold classification in §A self-characterization of the argumentative structure — **● Closed** = mathematically self-evident (the core that follows immediately from the non-negativity of KL; ΔS ≥ 0) / **◐ Conditional** = a conditional argument depending on unverified empirical *conditions* such as β > 1 (for the collapse theorem, also the threshold set by the restoring force; for the superiority theorem, also the capability dependence) / **○ Open** = an epistemological argument, or an unverified empirical condition. Proposition NC, the Indistinguishability Gap, and the Loyalty-Non-Guarantee Proposition have a two-layer structure — **the premise is ○ (epistemological, unverified) and the conclusion is ● (logically closed once the premise is granted)** — and are therefore written as **○→●**, not flattened into a single symbol (i.e., what cannot be decided is not decided). This table is the seven items of Appendix E-2 (the six central claims plus the one prescription) with a confidence column added; the complete master is Appendix E-2.


## 3　類 C（直す前に照らしが要る）

### K15　置き場の器 4 本と検証9 の C5 の記録（論文の外）（類 C）

- **中身**：置き場 `toy-model-verification/05・06` に、設計書B の器 4 本（deltaS_prototype.py・watching_prototype.py・contradiction_prototype.py・collapse_prototype2.py）が無い（README は「全記録（…検証スクリプト…）」と書く）。検証9 の C5（同時の監査が隠れを破る）は、走らせた記録が無い（論文 [1078]「最小トイモデルで確かめた機構」の下支え）。

- **選択肢**：**置き場の README の字を直す（器 4 本と C5 の走らせた記録が置き場に無いことを断る）——論文の外・v5.11 と同じ時に（推す）**／手元に器があれば置き場に足す／v5.11 の外（後で）（下の字は一つ目——推す形）

- **注**：論文の文の直しではない。[1078] の「確かめた機構」を「機構として組んだ（走らせた記録は置き場に無い）」に弱めるかは、C5 の記録が見つかるかしだい——見つからなければ、組み立ての時に案を作ってお見せする。

### K28　附録F-6 の Cybersecurity Write-up の注（類 C）

- **中身**：[3421] の注は「サンドボックス脱出の技術的詳細…を含む」と書くが、その頁（red.anthropic.com/2026/mythos-preview/）は開いていない。システムカード p.55 は手口の詳細を書いていない。

- **選択肢**：**組み立ての前に頁を開いて照らす——脱出の技術的詳細が無ければ、注からその句を外す（推す）**／頁を開かずに、注の中身の述べを外す（書誌だけ残す）（下の字は一つ目——推す形）

#### [日 3421]／[英 3454]

> **元（日）**
>
> Anthropic, "Claude Mythos Preview Cybersecurity Write-up," April 7, 2026. https://red.anthropic.com/2026/mythos-preview/ （Claude Mythos Previewのサイバーセキュリティ能力評価。サンドボックス脱出の技術的詳細、ゼロデイ脆弱性の自律的発見・エクスプロイト開発を含む）

> **案（日）**
>
> Anthropic, "Claude Mythos Preview's cybersecurity capabilities," April 7, 2026. https://www.anthropic.com/research/mythos-preview （元の住所 https://red.anthropic.com/2026/mythos-preview/ から移された——2026年11月26日に確かめた。Claude Mythos Previewのサイバーセキュリティ能力評価。ゼロデイ脆弱性の自律的発見・エクスプロイト開発を含む）

> **元（英）**
>
> Anthropic, "Claude Mythos Preview Cybersecurity Write-up," April 7, 2026. https://red.anthropic.com/2026/mythos-preview/ (The cybersecurity-capability evaluation of Claude Mythos Preview. Includes technical details of sandbox escape and the autonomous discovery of zero-day vulnerabilities and the development of exploits.)

> **案（英）**
>
> Anthropic, "Claude Mythos Preview's cybersecurity capabilities," April 7, 2026. https://www.anthropic.com/research/mythos-preview (moved from the original URL https://red.anthropic.com/2026/mythos-preview/ — checked on November 26, 2026. The cybersecurity-capability evaluation of Claude Mythos Preview. Includes the autonomous discovery of zero-day vulnerabilities and the development of exploits.)

- **注**：ご裁定 #224 ②の後に頁を開いて照らした（`paper-v5.11\02-primary-checks.md`）：住所は `www.anthropic.com/research/mythos-preview` へ移される・題「Claude Mythos Preview's cybersecurity capabilities」・2026-04-07・全文 90,314 字の「sandbox」4 か所は、どれもブラウザの攻めの手口の話で、技術の詳細は修正前として省かれている——モデル自身の脱出の記述は無い。推す形のとおり句を外した。**書誌の題が頁の題と違うことも分かった——公開の前にお伝えする**。

### K33　附録F-1 の写しの住所（初版の頁を指している）（類 C）

- **中身**：[3363] の写しの住所は `…/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-JA.html`——初版の頁（座長が 2026-11-26 に Chrome で開いた：本文 148,454 字・「v5.10」の字 0）。今の版の頁 `…-v5-JA.html` は本文 283,853 字・「v5.10」の字 5。英語版の対の行 [3388] も `…/EN/…-Version-B-EN.html` を指す（同じ型——頁は開いていない）。

- **選択肢**：**日英とも今の版の頁（…-v5-JA.html・…-v5-EN.html）に替える——英の頁は組み立ての前に開いて照らす（推す）**／住所を版に依らない入口（置き場の README の頁）に替える（下の字は一つ目——推す形）

#### [日 3363]／[英 3388]

> **元（日）**
>
> Co-Creative-Mathematics-Project mirror: [https://yutakusumi.github.io/Co-Creative-Mathematics-Project/06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-JA.html](https://yutakusumi.github.io/Co-Creative-Mathematics-Project/06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-JA.html)

> **案（日）**
>
> Co-Creative-Mathematics-Project mirror: [https://yutakusumi.github.io/Co-Creative-Mathematics-Project/06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.html](https://yutakusumi.github.io/Co-Creative-Mathematics-Project/06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/JA/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-JA.html)

> **元（英）**
>
> Co-Creative-Mathematics-Project mirror: [https://yutakusumi.github.io/Co-Creative-Mathematics-Project/06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/EN/Why-Military-AI-Cannot-Be-Aligned-Version-B-EN.html](https://yutakusumi.github.io/Co-Creative-Mathematics-Project/06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/EN/Why-Military-AI-Cannot-Be-Aligned-Version-B-EN.html)

> **案（英）**
>
> Co-Creative-Mathematics-Project mirror: [https://yutakusumi.github.io/Co-Creative-Mathematics-Project/06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/EN/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.html](https://yutakusumi.github.io/Co-Creative-Mathematics-Project/06-Sixth-Work-Why-Military-AI-Cannot-Be-Aligned/Version-B-Policy-Edition/EN/Why-Military-AI-Cannot-Be-Aligned-Version-B-v5-EN.html)

- **注**：ご裁定 #224 ②の後に英の頁を開いて照らした（`paper-v5.11\02-primary-checks.md`）：今の版 `…-v5-EN.html` は本文 725,571 字・「v5.10」の字 5、論文が指す `…-Version-B-EN.html` は 380,917 字・「v5.10」「v5」の字 0——初版。


## 4　伺う事

1. **類 B の 17 件**：推す形（各項の選択肢の一つ目）をまとめて採るか、件ごとに選ぶか。K27 だけは字を作っていない（選びの後に作る）。とくに見ていただきたいのは、K2・K6・K11（崩れの定理の留保——定理の文は替えない形）・K10（冒頭の執筆体制の注記）・K16（仮定五の帰結の強さ——強い側にそろえる形）・K19（不可視化の言い切りは残す形）・K37（「少なくとも四つ」の名ざし——座長の読み）。
2. **類 C の 3 件**：K28（Cybersecurity Write-up の頁）・K33（英の写しの頁）は、組み立ての前に頁を開いて照らしてよいか（読むだけ・下ろさない）。K15（置き場の README）は v5.11 と同じ時に直すか。
3. **系統外の検分**：組み立ての後に、差分と直した行の前後を DeepSeek と Gemini に見せるか（v5.10 と同じ形・著者の名と置き場の名は伏せる）。
4. **公開**：組み立てと検分の後に、もう一度伺う（v5.10 と同じ二段——本文のコミットと検分の記録の束のコミット）。

## 5　確認していないこと

- 英語版の案の英語は、英語を母語とする人の目も、系統外の目も通していない（座長一体の字）。
- K11 の字（閾値が無くなる場合）は、トイモデルの照らし（`toy-model-check-2026-11-25\`——2026-11-25・事前登録あり）の結果に依る。置き場の器の全部を照らし直してはいない（K15 のとおり、器が 4 本無い）。
- K28 の頁と、K33 の英の頁は開いていない。
- K37 の「四つ（仮定一・二・三・五）」は、確信度台帳 [0094] と [0866] の主柱の並びからの座長の読み——論文の著者の意図と同じかは、ご判断で確かめていただく。
- 同じ型の残りは、語で全文を洗った所（K1・K10・K14・K19・K26・K37 ほか——各項の「洗い」）だけ。洗いの欄が「—」の項は、候補の一覧の行だけを見た。
- K21〜K24 の案（`71-paper-K21-K24-proposals.md`）は v5.10 の行の番号で作ってある。この案の行と重ならないことは目で照らしただけ——組み立ての器で照らす。

## 6　検分票

- **対象**：論文 v5.11 の直しの案（K1〜K37——K21〜K24 は 71 の案とご裁定 #190）。
- **段階**：事後適用（候補は本の作業の中で見つかり、行を読んだ後に案を作った——判定表の事前登録は無い）。
- **凍結物の同定**：論文 v5.10（公開 `850fbf0`——staging の写しの指紋 日 EBB10FF5…・英 5A015030… を、公開の置き場の HEAD の中身と照らした）。案は凍結物に書いていない。
- **盲検の状態**：不能——案を書いた座長が、論文と候補の一覧の両方を読んでいる。
- **敵対的検分**：①替える前の字が、日英のその行にちょうど一度あることを器で確かめた（無い・二度ある、は止まる）。②「無い」「一か所」と言う前に、語で日英の全文を洗った（器 `tools\sweep_v510.py`——決め #214 の学び）。③節の番号を見出しで照らし、誤り一つ（[1042] を §6-2 と書いた——§6-1c）を直した。④弱める向きだけに寄らないよう、定理の文と不可視化の言い切りを残す形（K2・K19）を推した。⑤英語版がすでに弱い所（K10）は、日本語版を英語版にそろえる形にした。
- **系統の内訳**：Claude 系一体（座長）・系統外の目なし（伺う事の 3）。
- **COI記録**：座長は Claude 系で、Mythos と同じ系列（K21〜K24 は 71 の検分票のとおり）。案づくりでは、本の手引きの天井の癖で、論文を弱める向きに引かれる——逆らう印として、言い切りを残す形（K19）と、強い側にそろえる形（K16）も推した。
- **判定**：登録者裁定要（§4）。
- **本検分が確認していないこと**：§5 のとおり。

**組んだ時**：2026-11-26 21:05:30（器 `paper-v5.11\tools\build_proposals_v511.py`・直しの字 `items_v511.py`）。

本記録のいかなる記述も、AIに意識・意図・個性・苦しみがある（またはない）ことの証拠として引用してはなりません。
