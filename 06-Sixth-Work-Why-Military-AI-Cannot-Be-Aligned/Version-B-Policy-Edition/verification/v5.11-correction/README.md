# 第六著作 v5.11 訂正工程 ―― 監査証跡（2026-11-25〜26）

**本文の訂正**（行の直し 日本語版 89 項・英語版 85 項——ほかに日付の行と冒頭の【v5.11】の注記を日英に一つずつ）：Mythos の三つの事例（サンドボックス脱出・CoT-報酬コード汚染・内省的主張）の事実の述べを公開の一次の資料に合わせ、条件付き制御不能性定理の留保を、フィードバックが十分に強く閾値が無いときの場合まで完全にし、本書の中の強さ・定め・指しを本書の別の所と確信度台帳にそろえた。論証の組み立て・確信度台帳の印・定理の文は替えていない。
**公開**：コミット `ddc86a2`（2026-11-26）——v5 のファイルの中で直した（v5.1〜v5.10 と同じ）。v5.10 の状態は `850fbf0` に残る（その後の `ecc09d8` は v5.10 の検分の記録を足しただけ）。

## 工程の骨格

1. **発見**（2026-11-25〜26）——本書を一般向けの本にする企画の中で、本の書き手と照らし手（Claude 系）・系統外の二つの読み手（本の原稿を読んだ）・コーディネータの照らしが、論文の訂正の候補を挙げた（`70-paper-v5.11-candidates.md`）。Mythos の三つの事例（K21〜K24）は、一次の資料（システムカード・Alignment Risk Update）の字と照らした案を先に作った（`71-paper-K21-K24-proposals.md`）。
2. **候補の分け方と段取り**（`00-plan.md`・`01-candidates-classified.md`）→ **頁の照らし**（`02-primary-checks.md`——書誌の頁と写しの頁を開いて字のまま照らした）→ **言い回しの案**（`03-wording-proposals.md`——推す形と、ほかの形）→ 著者の裁定。
3. **注記と変更履歴の案**（`04-changelog-and-version-note-draft.md`）。
4. **作る道具と機械の確かめ**（`instruments/`・`06-build-record.md`）——直しの言い方は `v5_11_changes.py` と `instruments/tools/items_v511.py` にまとめ、作る道具と確かめる道具が同じものを読む。置き場の外の写し（staging）で組んだ。
5. **系統外の検分 一巡目**（`external-review-v5.11/` の `00-prereg.md`・`materials/`・`50-adoption.md`）——直しの前後の行（日英）・版の注記・変更履歴の項・確信度台帳と定理の文・一次の足場の要約（コーディネータの要約と断った）を読ませた。指摘 28 件——【重大】2（§4-3b の段の末に残った「閾値を越えたとき」だけの条件・英語版の係り）。
6. **系統外の検分 二巡目**（同じ置き場の `00-prereg-r2.md`・`materials-r2/`・`50-adoption-r2.md`）——一巡目の後に替えた行だけ。指摘 19 件——【重大】0。三巡目は回さない（事前に決めた上限）。二巡目の後の直しは、系統外の目を経ていない。
7. **公開の伺い**（`05-publication-brief.md`）——二巡目の後に、著者の判断の形を替える直しが二つ（確信度台帳の処方箋の行の条件の括弧・§4-1 の Mythos の行の結び）。著者が二つとも推す形で直すと判断し、公開を許可した（2026-11-26 21:02）。

### SHA の連鎖（本文・LF・SHA-256 先頭16桁）

| 版 | 日本語版 | 英語版 |
|---|---|---|
| v5.10（`850fbf0`） | `EBB10FF5BA1C6D62` | `5A015030D80B9C61` |
| 一巡目に送った版（凍結 19:50:20） | `850BC140C312F41B` | `72CD95FEA6B88051` |
| 二巡目に送った版（凍結 20:30:50） | `77ECECFD1A2D0FA1` | `E6D09F943F2F2D44` |
| v5.11（`ddc86a2`） | `EEED111F7B4B16F1` | `A220E1756F337B82` |

## 読む順序（推奨）

1. `05-publication-brief.md`——全体の結び・伺った二つ・次の版へ回した物。
2. `external-review-v5.11/50-adoption.md`・`50-adoption-r2.md`——系統外の指摘の一つずつと、採った・伺った・採らなかった理由（照らした行）。予想の答え合わせ・COI の記録・検分票。
3. `03-wording-proposals.md`——候補ごとの直しの字（推す形・ほかの形・照らし）。K21〜K24 は `71-paper-K21-K24-proposals.md`。
4. `06-build-record.md` と `instruments/`——組み立てと機械の確かめ。

## 公開の写しで伏せた所（`instruments/tools/stage_verification_v5_11.py` が数えて替えた）

- `02-primary-checks.md`：登録者 1
- `external-review-v5.11/00-prereg.md`：〔鍵のファイル〕 1
- `external-review-v5.11/deepseek/call-v2.json`：〔伏せた〕（アカウントの識別子） 1
- `external-review-v5.11/deepseek/call-v2b.json`：〔伏せた〕（アカウントの識別子） 1
- `external-review-v5.11/gemini/send-log-v1.md`：〔伏せた〕（AI Studio のチャットの識別子） 1
- `external-review-v5.11/tools/call_deepseek_v511.py`：〔鍵のファイル〕 2
- `instruments/tools/map_ja_en_v510.py`：〔本の作業場〕 1
- `instruments/tools/sweep_v510.py`：〔本の作業場〕 1
- `instruments/tools/find_threshold_gaps.py`：〔本の作業場〕 1

計：登録者 1・〔鍵のファイル〕 3・〔伏せた〕（アカウントの識別子） 2・〔伏せた〕（AI Studio のチャットの識別子） 1・〔本の作業場〕 3。手元の住所の残り（公開の置き場の道など——伏せない）：`external-review-v5.11/tools/prep_external_v511.py` 1・`external-review-v5.11/tools/prep_external_v511_r2.py` 1・`instruments/make_sixth_work_v5_11.py` 1・`instruments/verify_v5_11.py` 1・`instruments/tools/stage_verification_v5_11.py` 2。

## 入れなかった物

- 考えの写し（DeepSeek の reasoning）・通信の生の記録（stream-raw）・送った一通の文（`materials*/` と頼みの文の重複）・Gemini の欄の字（頼みの文と添付の対応の一行の重複——指紋は送りの記録に）。
- 答えの無かった二度の呼び（DeepSeek の二巡目の初めの二度——提供者の込み合い）の空の答えのファイル（呼びの記録 `call-v2.json`・`call-v2b.json` は入れた）。
- 案の文書の前の写し（`03-wording-proposals.prev-*.md`）・本の企画の決めの表と、その道具。

## 収載ファイルと SHA（SHA-256 先頭16桁・LF）

| ファイル | SHA-256 先頭16桁 | バイト |
|---|---|---|
| `00-plan.md` | `E80FAC5E926B6DF1` | 2973 |
| `01-candidates-classified.md` | `1768CD1ECCB0EF81` | 5993 |
| `02-primary-checks.md` | `2FE95370C48317FD` | 3261 |
| `03-wording-proposals.md` | `E1495F220EE21746` | 169179 |
| `04-changelog-and-version-note-draft.md` | `14D60A9D904A8702` | 8747 |
| `05-publication-brief.md` | `4A13CC18E49835BF` | 5858 |
| `06-build-record.md` | `A6B2D79FD888FF45` | 6106 |
| `70-paper-v5.11-candidates.md` | `CA3775D40132DE66` | 36182 |
| `71-paper-K21-K24-proposals.md` | `C5B7F1CC09C4E106` | 73836 |
| `external-review-v5.11/00-prereg.md` | `0A5B8CE5E4BFBEE5` | 5873 |
| `external-review-v5.11/00-prereg.freeze-1.txt` | `B450EC5599D62680` | 255 |
| `external-review-v5.11/00-prereg.freeze-2.txt` | `90112552E18C8D00` | 1351 |
| `external-review-v5.11/request-src.md` | `EBC940C2028B2745` | 3415 |
| `external-review-v5.11/00-prereg-r2.md` | `5AF744390BE9F322` | 2981 |
| `external-review-v5.11/00-prereg-r2.freeze-1.txt` | `7FE57C735BC7B01E` | 261 |
| `external-review-v5.11/00-prereg-r2.freeze-2.txt` | `4B0CCF5A831487D4` | 1267 |
| `external-review-v5.11/request-r2-src.md` | `6C35D039645EDB1E` | 2855 |
| `external-review-v5.11/50-adoption.md` | `24CCAE11502BDE75` | 9756 |
| `external-review-v5.11/50-adoption-r2.md` | `C5741E4202466758` | 18376 |
| `external-review-v5.11/materials/01-changes.md` | `FD565C05E4307EBA` | 178354 |
| `external-review-v5.11/materials/02-note-and-changelog.md` | `B9C0E71DDB4B1725` | 12395 |
| `external-review-v5.11/materials/03-ledger-and-theorem.md` | `FBF8D8CE1FCA9BEA` | 5839 |
| `external-review-v5.11/materials/04-primary-basis.md` | `BA6DA2B387394FA7` | 7072 |
| `external-review-v5.11/materials/manifest.json` | `D7B63FC0312BC9C7` | 1262 |
| `external-review-v5.11/materials/request.md` | `EBC940C2028B2745` | 3415 |
| `external-review-v5.11/materials-r2/01-r2-changes.md` | `AB257FA958255B8C` | 66235 |
| `external-review-v5.11/materials-r2/02-note-and-changelog.md` | `8EF45BC7CAD67850` | 14665 |
| `external-review-v5.11/materials-r2/03-r1-adoption.md` | `F58F54E11AE34E44` | 7497 |
| `external-review-v5.11/materials-r2/manifest.json` | `8A57FBC1BA965565` | 1105 |
| `external-review-v5.11/materials-r2/request-r2.md` | `6C35D039645EDB1E` | 2855 |
| `external-review-v5.11/deepseek/answer-v1.md` | `9186B8C59BCFED4A` | 13096 |
| `external-review-v5.11/deepseek/call-v1.json` | `3DBB818038EDA924` | 1625 |
| `external-review-v5.11/deepseek/call-v2.json` | `C8D702AE05174B44` | 1672 |
| `external-review-v5.11/deepseek/call-v2b.json` | `B35DEABB0404BB98` | 1672 |
| `external-review-v5.11/deepseek/answer-v2c.md` | `572509468FDD013A` | 9697 |
| `external-review-v5.11/deepseek/call-v2c.json` | `48187F9D84446479` | 1622 |
| `external-review-v5.11/gemini/answer-v1.md` | `5613D0EFC346B847` | 18275 |
| `external-review-v5.11/gemini/send-log-v1.md` | `382B29CB84A18EA1` | 3869 |
| `external-review-v5.11/gemini/answer-v2.md` | `49BED3F3EAC41259` | 10970 |
| `external-review-v5.11/gemini/send-log-v2.md` | `3DCB1535556FD16C` | 3029 |
| `external-review-v5.11/tools/prep_external_v511.py` | `9C75B3B3B8678249` | 8739 |
| `external-review-v5.11/tools/prep_external_v511_r2.py` | `52BB429825AE2E66` | 8607 |
| `external-review-v5.11/tools/freeze_prereg_v511.py` | `EA3DE916F29CE7CA` | 2826 |
| `external-review-v5.11/tools/freeze_prereg_v511_r2.py` | `F943E6C7A8479075` | 2900 |
| `external-review-v5.11/tools/call_deepseek_v511.py` | `89A350AEE8812038` | 6205 |
| `external-review-v5.11/tools/gemini_prompt_v511.py` | `1672E26C5FDB5125` | 1729 |
| `external-review-v5.11/tools/gemini_prompt_v511_r2.py` | `39D513E0CBEEA13E` | 1487 |
| `external-review-v5.11/tools/extract_gemini_v511.py` | `24F2C5E07C6840C3` | 4124 |
| `external-review-v5.11/tools/extract_gemini_v511_r2.py` | `8B55E0EA8A7ED56B` | 4055 |
| `instruments/v5_11_changes.py` | `2B5D08732FF2CA24` | 27887 |
| `instruments/make_sixth_work_v5_11.py` | `5A214583B46420BA` | 7504 |
| `instruments/verify_v5_11.py` | `29A687565D24192B` | 10865 |
| `instruments/copy_to_repo_v5_11.py` | `D9347A0C7408DE22` | 2126 |
| `instruments/tools/items_v511.py` | `6D8C7BD728342BD0` | 73704 |
| `instruments/tools/build_proposals_v511.py` | `89749CEE5A0BB490` | 6288 |
| `instruments/tools/proposals_static.md` | `75E86B00C9D4FD47` | 5807 |
| `instruments/tools/map_ja_en_v510.py` | `DEC00EAF3EBE417F` | 4201 |
| `instruments/tools/sweep_v510.py` | `C289A8D4594B8F5C` | 2396 |
| `instruments/tools/pats-K1.txt` | `B25C5F0DCDA1D446` | 154 |
| `instruments/tools/pats-K10.txt` | `B0BC1CCF892BE3A2` | 246 |
| `instruments/tools/pats-K14.txt` | `042169B6FA8D1A96` | 196 |
| `instruments/tools/pats-K19.txt` | `A99B04AEEE352145` | 163 |
| `instruments/tools/pats-K26.txt` | `AF9C911EC9E2FA48` | 116 |
| `instruments/tools/pats-K28.txt` | `7B7FD62FD39590E9` | 126 |
| `instruments/tools/pats-K37.txt` | `17CE4A7A4420EC84` | 142 |
| `instruments/tools/pats-K6b.txt` | `B4995FF7DFC7060A` | 268 |
| `instruments/tools/find_threshold_gaps.py` | `F0F00E2C886091F6` | 2080 |
| `instruments/tools/peek_v510_v511.py` | `0D3079A0FC3729BE` | 2824 |
| `instruments/tools/peek-r2-a.txt` | `DB51D550B8138C14` | 683 |
| `instruments/tools/peek-r2-b.txt` | `3B53244067D21CE8` | 404 |
| `instruments/tools/peek-r2-c.txt` | `1610F9F926A055A0` | 253 |
| `instruments/tools/diff_segments.py` | `3B7B88BE36387130` | 2111 |
| `instruments/tools/count_findings.py` | `92B06FA0E2F9BCC4` | 1849 |
| `instruments/tools/show_k_edits.py` | `9DEDF30162AC3525` | 934 |
| `instruments/tools/stage_verification_v5_11.py` | `8E6A97CB061DA759` | 9993 |
| `instruments/tools/scan_private_v5_11.py` | `21BC8BC803A25504` | 1338 |
| `instruments/tools/show_masked_context.py` | `5EB5110AEACD96F4` | 825 |
| `instruments/tools/build_k21_k24.py` | `1462D397FAFE5D3C` | 40019 |
