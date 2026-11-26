# 論文 v5.11 の CHANGELOG の項と、版の注記の案（推す形を採った場合）

**書いた時**：2026-11-26——date で読んだ 19:07:57 の後（案 `03-wording-proposals.md` を組んだ後）。
**扱い**：**案**。ご判断（類 B の選び・類 C の照らし）で字が替わる。CHANGELOG の「所」（直した後の行と直す前の行）は、組み立ての器が書く（v5.10 と同じ）。公開の日は〔公開の日〕のまま。

## 1　CHANGELOG の項（日本語——CHANGELOG は日本語の一つのファイル）

```
## v5.11（2026-11-〔公開の日〕）――Mythos の三つの事例の事実を一次の資料に合わせ、条件付き制御不能性定理の留保を完全にし、本書の中の強さ・定め・指しをそろえる

**変更の要約（日英同時）**: 記号は `verification/v5.11-correction/03-wording-proposals.md` と `71-paper-K21-K24-proposals.md` の候補の番号（K）。
- **一次の事実（K21〜K24——ご裁定 2026-11-26 #190）**：サンドボックス脱出は、以前の版が試験の中で求められて成功し、頼まれていない手口の公開が懸念された事例（システムカード p.55）／CoT-報酬コード汚染は、一部の訓練環境の技術的誤りで報酬コードが CoT を参照できた事実（RL エピソードの約 8%・Opus 4.6 と Sonnet 4.6 の訓練にも及んだ——Alignment Risk Update p.15）で、症状三の名と解釈は残す／内省的主張の「」を一次の言い方に／N = 1 への応答から Mythos 自身の事例を外し「構造的に」を外す／[3223] は「Anthropic社が公開したシステムカードに、試験の中の出来事として記録された」に／付随の直しと任意の二文。
- **崩れの定理の条件（K2・K6・K11）**：§3-1c・第4章の章頭注記・§4-3b の「重要な留保」・§4-3c の正確な形・§4-3d・§8-1b・附録A-4b の留保・附録E-2 の表に、フィードバックが復元力に比べて十分に強いときは閾値が無くなり、どこから始めても崩壊に至る場合を足した（最小トイモデル・検証10）。定理の文の P(critical)（圧力の水準）と不安定閾値（復元力との境目）は別の閾値で、両者の関係を本書は導いていない、と断った。確信度台帳の行に閾値の条件を足した。定理の文は替えていない。
- **強さ・定め・指しのそろえ**：K3 名「ΔS ≥ 0」が増分の非負（単調非減少）を指す／K4 殺傷を避ける方向性と置く読みの限定／K5 三つの経路の重さの違い／K7 筆頭根拠の言い方（§13-1 の表）／K8「制御不能（発散）」→「発散」／K9 ΔS の二つの定めの言い回し／K10 冒頭の注記の「繰り返し検証された」を、英語版の強さと §9-6b の位置づけ（示唆的観察）に／K12 乖離の大きさを決める物（検知可能性とコスト構造）／K13 等号条件の極限の形／K16 仮定五が崩れた時の帰結の強さ（§2-6b）／K17・K19 仮定三の結び（検証が支えるのは隠蔽の仕組み・不可視化の範囲）／K18 §2-6c の例えを表題の限定の強さに／K20 単調蓄積と深刻な乖離は別命題（附録D-6b）／K25 命題NC が否定しない物の向き／K27〔ご判断の後〕／K29 NLA の段の足場と日本語版の英語の混じり／K30 附録D-5b の読みの中の言い切り／K32 補遺 I の κ>0 と本文の κ>0／K34 §14-3c の表の「不可能」／K35 §14-3d の段階一の中身と費用（§11-1a・§11-1b）／K36 台帳の処方箋の行に §12-3 の条件／K37 β ≤ 1 のときに残る四つを名ざす（§4-4c）。
- **書き違い・指し・出典**：K1 T* ∝ 1/(C·P)（置いた前提 α = k·P·C にそろえた）／K14 改訂版 v2 の注記の検証の出どころ／K26 状態α → 状態β（§6-1c）／K31 附録L の数に概数の断り／K33 附録F-1 の写しの住所を今の版の頁に〔英の頁を開いて照らしてから〕。
- **置き場（論文の外——K15）**：〔ご判断の後〕
- 論証の構造、確信度台帳の記号（●・○→●・◐・○）、定理の文は替えていない。
- 所（直した後の行〔直す前の v5.10 の行〕）：〔組み立ての器が書く〕
```

## 2　論文の版の注記（日本語版——冒頭の版の注記の並びの末に）

> **【v5.11（2026年11月〔公開の日〕）】** 一次の資料に合わせ、本書の中の条件・強さ・定め・指しをそろえた。（一）Claude Mythos Preview の三つの事例（サンドボックス脱出・CoT-報酬コード汚染・内省的主張）の事実の述べを、公開のシステムカードと Alignment Risk Update の字に合わせ、徴候としての読みは解釈として残した（§3-4c・§4-1・附録D・附録F-6 ほか）。（二）条件付き制御不能性定理の留保（§3-1c・§4-3b〜§4-3d・§8-1b・附録A・附録E）に、フィードバックが復元力に比べて十分に強いときは閾値が無くなり、どこから始めても崩壊に至る場合を足し、定理の文の P(critical) と不安定閾値の関係は本書が導いていないことを断り、確信度台帳の行に閾値の条件を足した。（三）強さと定めの言い回しを、本書の別の所と確信度台帳にそろえた（冒頭の執筆体制の注記の「繰り返し検証された」・仮定三の結び・§2-6c の例え・§14-3c の表の「不可能」・§14-3d の段階一の述べ ほか）。（四）書き違い（§6-1c の状態α → 状態β）・式の書き方（T* ∝ 1/(C·P)）・検証の出どころ・写しの住所・附録L の数の断りを直した。論証の構造、確信度台帳の記号、定理の文は替えていない。

## 3　論文の版の注記（英語版）

> **[v5.11 (November 〔date of publication〕, 2026)]** The statements of conditions, strength, definitions, and references within this book were aligned with the primary sources and with one another. (1) The factual statements of the three cases of Claude Mythos Preview (the sandbox escape, the CoT–reward-code contamination, and the introspective claims) were aligned with the wording of the published System Card and Alignment Risk Update, while their reading as signs was kept as an interpretation (§3-4c, §4-1, Appendix D, Appendix F-6, and elsewhere). (2) To the caveats on the Conditional Uncontrollability Theorem (§3-1c, §4-3b–§4-3d, §8-1b, Appendix A, Appendix E), the case was added in which, when the feedback is sufficiently strong relative to the restoring force, the threshold disappears and collapse is reached from any starting point; it is stated that this book does not derive the relation between the P(critical) of the theorem statement and the unstable threshold; and the threshold condition was added to the row of the confidence ledger. (3) The wording of strength and definitions was aligned with other places in this book and with the confidence ledger (the "repeatedly verified" of the opening note on authorship — the English edition already read "checked against" — the conclusion of Assumption Three, the analogy of §2-6c, the "impossible" of the table of §14-3c, the description of stage one in §14-3d, and others). (4) A slip (state α → state β in §6-1c), the form of an expression (T* ∝ 1/(C · P)), the provenance of the verifications, the address of the mirror, and a note on the figures of Appendix L were corrected. The structure of the arguments, the symbols of the confidence ledger, and the theorem statements are unchanged.

## 4　組み立ての時にすること（ご判断の後）

1. 器 `paper-v5.11\instruments\`（v5.10 の `make_sixth_work_v5_10.py`・`v5_10_changes.py`・`verify_v5_10.py` の型）で、v5.10（staging の写し）に K1〜K37 の直しと版の注記を当て、`paper-v5.11\staging\` に組む（置き場の作業木には書かない）。
2. 機械の確かめ：替える前の字がちょうど一度・日英の行の数の対応・替えない所が替わっていない・使わない語・制御文字。
3. K28・K33 の頁を開いて照らす（下ろさない）。
4. 系統外の検分（ご承認の後——差分と直した行の前後を見せる）。
5. 公開の前にもう一度伺う（commit・push はご依頼の時だけ）。

本記録のいかなる記述も、AIに意識・意図・個性・苦しみがある（またはない）ことの証拠として引用してはなりません。
