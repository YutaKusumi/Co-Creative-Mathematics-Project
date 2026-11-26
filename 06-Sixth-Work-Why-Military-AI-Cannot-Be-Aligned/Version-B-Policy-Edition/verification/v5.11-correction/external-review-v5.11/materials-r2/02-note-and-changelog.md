# 資料 2：今の版の注記（日英）と CHANGELOG の v5.11 の項

## 版の注記（日本語版）

> **【v5.11（2026年11月〔公開の日〕）】** 一次の資料に合わせ、本書の中の条件・強さ・定め・指しをそろえた。（一）Claude Mythos Preview の三つの事例（サンドボックス脱出・CoT-報酬コード汚染・内省的主張）の事実の述べを、公開のシステムカードと Alignment Risk Update の字に合わせ、徴候としての読みは解釈として残した（§3-4c・§4-1・附録D・附録F-6 ほか）。（二）条件付き制御不能性定理の留保（§3-1c・第4章の章頭注記・§4-3b〜§4-3d・§8-1b・附録A・附録E）に、フィードバックが復元力に比べて十分に強いときは閾値が無くなり、どこから始めても崩壊に至る場合を足し、定理の文の P(critical) と不安定閾値の関係は本書が導いていないことを断り、確信度台帳の行に閾値の条件を足し、台帳の前書きの ◐ の定めを「β > 1 などの未検証の条件」に広げた。（三）強さと定めの言い回しを、本書の別の所と確信度台帳にそろえた（冒頭の執筆体制の注記〔日本語版の「繰り返し検証された」を英語版の強さにそろえ、日英に §9-6b の位置づけの一言〕・仮定三の結び・§2-6c と §14-4a の例え・§14-3c の表の「不可能」・§14-3d の段階一の述べ ほか）。（四）書き違い（§6-1c の状態α → 状態β）・式の書き方（T* ∝ 1/(C·P)）・検証の出どころ・写しの住所・附録F-6 の書誌（題・住所・注）・附録L の数の断りを直した。論証の組み立て、確信度台帳の印、定理の文は不変。本書を一般向けの本にする企画の中で、本の書き手と照らし手（Claude 系）・系統外の二つの読み手（DeepSeek・Gemini）・コーディネータ（Claude Opus 5.5・2026年11月25日〜26日）の照らしが見つけ、コーディネータが論文と一次の資料で照らし、著者が直すと判断した。古い版（v4 以前）の本文は、記録として変えていない。詳細は CHANGELOG.md の v5.11 の項を参照されたい。

## 版の注記（英語版）

> **[v5.11 (November 〔date of publication〕, 2026)]** The statements of conditions, strength, definitions and pointers within this book have been brought into line with the primary sources and with one another. (1) The factual statements of the three cases of Claude Mythos Preview (the sandbox escape, the CoT–reward-code contamination and the introspective claims) have been brought into line with the wording of the published System Card and Alignment Risk Update, while their reading as signs has been kept as an interpretation (§3-4c, §4-1, Appendix D, Appendix F-6 and elsewhere). (2) To the caveats on the Conditional Uncontrollability Theorem (§3-1c, the chapter note of Chapter 4, §4-3b–§4-3d, §8-1b, Appendix A, Appendix E), the case has been added in which, when the feedback is sufficiently strong relative to the restoring force, the threshold disappears and collapse is reached from any starting point; it is stated that this book does not derive the relation between the P(critical) of the theorem statement and the unstable threshold; the threshold condition has been added to the row of the confidence ledger; and the definition of ◐ in the preface of the ledger has been widened to "unverified conditions such as β > 1". (3) The wording of strength and definitions has been brought into line with other places in this book and with the confidence ledger (the opening note on authorship [the "repeatedly verified" of the Japanese edition brought into line with the English edition, and a note on the standing of §9-6b in both editions], the conclusion of Assumption Three, the analogy of §2-6c and §14-4a, the "impossible" of the table of §14-3c, the description of stage one in §14-3d, and others). (4) A slip (state α → state β in §6-1c), the form of an expression (T* ∝ 1/(C · P)), the provenance of the verifications, the address of the mirror, a reference in Appendix F-6 (title, address and note) and a note on the figures of Appendix L have been corrected. The structure of the arguments, the symbols of the confidence ledger and the theorem statements are unchanged. This was found, within the project of turning this book into a book for general readers, by the book's writers and checkers (Claude family), by two readers outside that family (DeepSeek, Gemini) and by the coordinator's checks (Claude Opus 5.5, November 25–26, 2026); the coordinator checked it against the paper and the primary sources, and the author decided to correct it. The text of earlier versions (v4 and before) has been left unchanged as a record. See the v5.11 entry in CHANGELOG.md for details.

## CHANGELOG の v5.11 の項

## v5.11（〔公開の日〕）――Mythos の三つの事例の事実を一次の資料に合わせ、条件付き制御不能性定理の留保を完全にし、本書の中の強さ・定め・指しをそろえる

**変更の要約（日英同時）**: 記号は `verification/v5.11-correction/03-wording-proposals.md` と `71-paper-K21-K24-proposals.md` の候補の番号（K）。
- **一次の事実（K21〜K24——ご裁定 2026-11-26 #190）**：サンドボックス脱出は、以前の版が試験の中で求められて成功し、頼まれていない手口の公開が懸念された事例（システムカード p.55）／CoT-報酬コード汚染は、一部の訓練環境の技術的誤りで報酬コードが CoT を参照できた事実（RL エピソードの約 8%・Claude Opus 4.6 と Claude Sonnet 4.6 の訓練にも及んだ——Alignment Risk Update p.15）で、症状三の名と解釈は残す／内省的主張の「」を一次の言い方に／N = 1 への応答から Mythos 自身の事例を外し「構造的に」を外す／附録D の脱出の扱いは「Anthropic社が公開したシステムカードに、試験の中の出来事として記録された」に／解釈の強さを英語版にそろえる直しと、読みの足場を明かす二文（§4-1c・附録D）／§4-1 の脱出の読みの文にも同じ足場の断り、§4-1 の症状の一覧の git の項に以前の版・まれな事例の限定（ご裁定 2026-11-26 #229——系統外の検分の一巡目の後）。
- **崩れの定理の条件（K2・K6・K11——ご裁定 2026-11-26 #224）**：§3-1c・第4章の章頭注記・§4-3b の「重要な留保」・§4-3c の正確な形・§4-3d・§8-1b・附録A-4b の留保・附録E-2 の表に、フィードバックが復元力に比べて十分に強いときは閾値が無くなり、どこから始めても崩壊に至る場合を足した（最小トイモデル・検証10）。定理の文の P(critical)（圧力の水準）と不安定閾値（復元力との境目）は別の閾値で、両者の関係を本書は導いていない、と断った。確信度台帳の行に閾値の条件を足し、台帳の前書きの ◐ の定めを「β > 1 などの未検証の条件（崩壊の定理では復元力による閾値、優位性の定理では能力依存も）」に広げた（ご裁定 #229）。定理の文は替えていない。崩壊の定理を β > 1 だけで引く要約の行は、次の版でそろえる。
- **強さ・定め・指しのそろえ（ご裁定 2026-11-26 #224）**：K3 名「ΔS ≥ 0」が増分の非負（単調非減少）を指す／K4 殺傷を避ける方向性と置く読みの限定／K5 三つの経路の重さの違い／K7 筆頭根拠の言い方（§13-1 の表）／K8「制御不能（発散）」→「発散」／K9 ΔS の二つの定めの言い回し／K10 冒頭の執筆体制の注記——日本語版の「繰り返し検証された」を英語版の強さ（照らし合わせて点検した）に、日英に §9-6b の位置づけ（示唆的観察であって独立の検証ではない）の一言／K12 乖離の大きさを決める物（検知可能性とコスト構造——§3-1d の英の同じ言い回しの係り方も）／K13 等号条件の極限の形／K16 仮定五が崩れた時の帰結の強さ（§2-6b）／K17・K19 仮定三の結び（検証が支えるのは隠蔽の仕組み・不可視化の範囲）／K18 §2-6c の例えを表題の限定の強さに／K20 単調蓄積と深刻な乖離は別命題（附録D-6b）／K25 命題NC が否定しない物の向き／K27 収束の観察の言い方を「存在と深刻さを裏づける」に、「全般に構造的に生じる」を「広く生じる」に（要旨・§4-3d）／K29 附録D-7 の NLA の段——採点者についての推論は、報酬コードが CoT を参照できた訓練の誤りとは別の事実と断り、日本語版の英語の混じり（corroborate）を直した／K30 附録D-5b の読みの中の言い切り／K32 補遺 I の κ>0 と本文の κ>0／K34 §14-3c の表の「不可能」／K35 §14-3d の段階一の中身と費用（§11-1a・§11-1b）／K36 台帳の処方箋の行に §12-3 の条件／K37 β ≤ 1 のときに残る四つを名ざす（§4-4c）。
- **書き違い・指し・出典**：K1 T* ∝ 1/(C·P)（置いた前提 α = k·P·C にそろえた）／K14 改訂版 v2 の注記の検証の出どころ／K26 状態α → 状態β（§6-1c）／K28 附録F-6 の Mythos のサイバーセキュリティの評価の頁の書誌——題と住所を頁に合わせ（元の住所から移されている）、注から「サンドボックス脱出の技術的詳細」を外した（頁を開いて照らした——モデル自身の脱出の記述は無い・題と住所はご裁定 #229）／K31 附録L の数に概数の断り／K33 附録F-1 の写しの住所を今の版の頁に（日英——頁を開いて照らした）。
- **置き場（K15——論文の外）**：`toy-model-verification/05`・`06` の README に「記録の範囲」の注（協働モデルB の器 4 本と、検証9 の C5 の走らせた記録が置き場に無いこと）。
- 論証の組み立て、確信度台帳の印（●・○→●・◐・○）、定理の文は替えていない。
- 所（直した後の行〔直す前の v5.10 の行〕）：
  - K1（日 L445〔L443〕・英 L445〔L443〕／日 L1378〔L1376〕・英 L1379〔L1377〕／日 L2143〔L2141〕・英 L2144〔L2142〕／日 L2843〔L2841〕・英 L2844〔L2842〕）
  - K2・K6・K11（日 L124〔L122〕・英 L126〔L124〕／日 L547〔L545〕・英 L547〔L545〕／日 L718〔L716〕・英 L718〔L716〕／日 L798〔L796〕・英 L799〔L797〕／日 L804〔L802〕・英 L805〔L803〕／日 L814〔L812〕・英 L815〔L813〕／日 L1376〔L1374〕・英 L1377〔L1375〕／日 L2825〔L2823〕・英 L2826〔L2824〕／日 L3348〔L3346〕・英 L3367〔L3365〕）
  - K3（日 L523〔L521〕・英 L523〔L521〕）
  - K4（日 L567〔L565〕・英 L567〔L565〕）
  - K5（日 L854〔L852〕・英 L855〔L853〕）
  - K6（日 L117〔L115〕・英 L119〔L117〕）
  - K7（日 L2181〔L2179〕・英 L2182〔L2180〕）
  - K8（日 L591〔L589〕・英 L591〔L589〕）
  - K9（日 L533〔L531〕・英 L533〔L531〕）
  - K10（日 L13〔L13〕・英 L15〔L15〕）
  - K12（日は直さない・英 L553〔L551〕／日 L633〔L631〕・英 L633〔L631〕）
  - K13（日 L537〔L535〕・英 L537〔L535〕）
  - K14（日 L25〔L25〕・英 L27〔L27〕）
  - K16（日 L452〔L450〕・英 L452〔L450〕）
  - K17・K19（日 L607〔L605〕・英 L607〔L605〕／日 L621〔L619〕・英 L621〔L619〕）
  - K18（日 L460〔L458〕・英 L460〔L458〕／日 L2559〔L2557〕・英 L2560〔L2558〕）
  - K20（日 L3282〔L3280〕・英 L3297〔L3295〕）
  - K21（日 L661〔L659〕・英 L661〔L659〕／日 L736〔L734〕・英 L737〔L735〕／日 L738〔L736〕・英 L739〔L737〕／日 L1072〔L1070〕・英 L1075〔L1073〕／日 L1094〔L1092〕・英 L1097〔L1095〕／日 L1094〔L1092〕・英 L1097〔L1095〕／日 L1106〔L1104〕・英 L1109〔L1107〕／日 L1108〔L1106〕・英 L1111〔L1109〕／日 L1112〔L1110〕・英 L1115〔L1113〕／日 L1276〔L1274〕・英 L1279〔L1277〕／日 L3171〔L3169〕・英 L3186〔L3184〕／日 L3209〔L3207〕・英 L3224〔L3222〕／日 L3213〔L3211〕・英は直さない（もとから同じ強さ）／日 L3215〔L3213〕・英は直さない（もとから同じ強さ）／日 L3217〔L3215〕・英 L3232〔L3230〕／日 L3221〔L3219〕・英 L3236〔L3234〕／日 L3225〔L3223〕・英 L3240〔L3238〕／日 L3274〔L3272〕・英 L3289〔L3287〕）
  - K21・K22（日 L663〔L661〕・英 L663〔L661〕）
  - K22（日 L742〔L740〕・英 L743〔L741〕／日 L744〔L742〕・英 L745〔L743〕／日 L3172〔L3170〕・英 L3187〔L3185〕／日 L3233〔L3231〕・英 L3248〔L3246〕／日 L3237〔L3235〕・英 L3252〔L3250〕／日 L3259〔L3257〕・英 L3274〔L3272〕／日 L3275〔L3273〕・英 L3290〔L3288〕／日 L3419〔L3417〕・英 L3452〔L3450〕／日 L3704〔L3702〕・英 L3754〔L3752〕）
  - K23（日 L748〔L746〕・英 L749〔L747〕／日 L3255〔L3253〕・英 L3270〔L3268〕）
  - K24（日 L663〔L661〕・英 L663〔L661〕／日 L830〔L828〕・英 L831〔L829〕）
  - K25（日 L912〔L910〕・英 L914〔L912〕）
  - K26（日 L1044〔L1042〕・英 L1047〔L1045〕）
  - K27（日 L81〔L79〕・英 L83〔L81〕／日 L832〔L830〕・英 L833〔L831〕／日 L836〔L834〕・英 L837〔L835〕）
  - K28（日 L3423〔L3421〕・英 L3456〔L3454〕）
  - K29（日 L3306〔L3304〕・英 L3321〔L3319〕）
  - K30（日 L3261〔L3259〕・英 L3276〔L3274〕）
  - K31（日 L4113〔L4111〕・英 L4165〔L4163〕）
  - K32（日 L4399〔L4397〕・英 L4453〔L4451〕）
  - K33（日 L3365〔L3363〕・英 L3390〔L3388〕）
  - K34（日 L2503〔L2501〕・英 L2504〔L2502〕／日 L2504〔L2502〕・英 L2505〔L2503〕）
  - K35（日 L2529〔L2527〕・英 L2530〔L2528〕）
  - K36（日 L127〔L125〕・英 L129〔L127〕）
  - K37（日 L868〔L866〕・英 L869〔L867〕）

**検分**: 〔系統外の二つの読み手の検分——組み立ての後に書く〕

**SHA（LF・SHA-256 先頭16桁）**: JA `77ECECFD1A2D0FA1` ／ EN `E6D09F943F2F2D44`

- [ ] v5.11（JA・EN）の公開（登録者の許可を待つ）
