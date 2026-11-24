# 第六著作 v5.10 訂正工程 ―― 監査証跡（2026-11-24〜25）

**本文の訂正**（変更表の項 日本語版 146・英語版 144——ほかに日付の行と冒頭の【v5.10】の注記を日英に一つずつ）：本書の中の指し・数え方・言い方を、本書の別の所と確信度台帳にそろえ、引用の言い方と書誌を源に合わせ、条件付き優位性逆説定理の記述に、導出が頼る未検証の能力依存の条件（α = k·P·C）を明記した。判別不可能性ギャップの「分離した監査のもとで」の限定の残り、『うる』と「と読める（解釈）」の残り、主柱（4）と中心的論証（6）の数え方の残りも直した。論証の組み立て・確信度台帳の印（●・○→●・◐・○）・補遺I・II の中心の命題は不変。詳しくは CHANGELOG.md の v5.10 の項。
**公開**：コミット `850fbf0`（2026-11-25）——v5 のファイルの中で直した（v5.1〜v5.9 と同じ）。v5.9 の状態は `4f3755c` に残る（その後の `245ea42` は v5.9 の検分の記録を足しただけ）

## 工程の骨格

1. **発見**（2026-11-24）——本書を一般向けの本にする企画の中で、企画会議（Claude 系）と系統外の二つの読み手（OpenRouter の DeepSeek V4.1 Flash・Google AI Studio の Gemini 4 Hydrogen——企画書と v5.9 を読んだ）が、本文の訂正の候補を見つけた
2. **候補の一覧と段取り**（`01-candidates-and-plan.md`）→ **同じ型の洗い直し**（`02-sweeps-v5.9.txt`）と**指しの機械の照らし**（`02b-xref-check-v5.9.txt`）→ **言い回しの案**（`03-wording-proposals.md`）→ 著者の裁定
3. **文献の確かめ**（`04-literature-check.md`・`04b-literature-plan.md`・`04c-literature-check-2.md`・`04d-literature-proposals.md`）——公式の頁を開いて字のまま照らした。下ろした PDF（システムカードとその補遺・ICRC の文書）は、他者の著作物なので同梱しない（指紋は 04c に記す）
4. **作る道具と機械の確かめ**（`instruments/`・`05-build-record.md`）——直しの言い方は `v5_10_changes.py` に一つにまとめ、作る道具と確かめる道具が同じものを読む。**置き場の外の写し（staging）で組んだ**。確かめる道具には、直しの表とは独立の「残りの数え」と、型の網（β > 1 と優位性逆説の網・「外から見える」の網）を入れ、例外は開いて照らした行だけに限った
5. **系統外の検分 一巡目**（`external-review-v5.10/`）——v5.10 の差分と日本語版の全文を読ませた。二人とも、条件付き優位性逆説定理を β > 1 だけで引く所の残りと、判別不可能性ギャップの限定の残りを独立に指摘した
6. **二巡目**（`external-review-v5.10-r2/`）——一巡目の後の直しを読ませた。要旨の反証の第四などの同じ型の残りと読みにくさ（S1〜S17）
7. **本の下書きの照らし**——同じ型の残り 4 か所（§3-3b・附録C-2b・附録C-3b・附録J-5a）を見つけ、機械の網で日英の全文を拾い直して直した（網は確かめる道具に常設）
8. **三巡目**（`external-review-v5.10-r3/`——差分だけ）——二巡目の後の直しを読ませた。【重大】無し。読みにくさと記録の漏れ（R1〜R10——ケース三の略の指す先など。三つは二人が独立に同じ所を挙げた）
9. **裁定**（2026-11-25 07:50）——三巡目の直しを入れて組み直し、機械の確かめに合格した版（日英は八度目の組み立て・変更履歴は九度目——公開の行を [x] に）を確定。公開のコミットは、先に push されていたほかの作業のコミットの上に載せ直した（目次の build.sh は、その作業が足した二つの節の上に、こちらの 4 行の替えを当てた形——`05-build-record.md` §5h）。**三巡目の後の直しは、系統外の目を経ていない**（事前登録の既定——四巡目はしない）

どの巡も、**答えを見る前に、予想と判定の表を凍結した**（各巡の `00-prereg.md`）。予想の当たり外れは各巡の `50-adoption.md` に記す。

### SHA の連鎖（本文・LF・SHA-256 先頭16桁）

| 段 | JA | EN | 何を通ったか |
|---|---|---|---|
| v5.9（元・`4f3755c`——その後の `245ea42` は本文のファイルに触れていない） | `85A43E7C94BAAEF9` | `1DAC73D34A1D047E` | 企画会議と系統外の二人（企画書と v5.9） |
| 三度目の組み立て（一巡目に渡した版） | `31EE850AD3A75396` | `6ACDC1E0056BB703` | 系統外の検分 一巡目 |
| 四度目の組み立て（二巡目に渡した版） | `C0BDDC6A350AE237` | `0162CF02D417B9EE` | 二巡目 |
| 六度目の組み立て（三巡目に渡した版） | `D01D1944198B00B1` | `10A9940BEFA07A70` | 三巡目（差分だけ） |
| **v5.10（日英は八度目・変更履歴は九度目の組み立て・公開 `850fbf0`）** | `EBB10FF5BA1C6D62` | `5A015030D80B9C61` | 三巡目の後の直し（系統外の目なし）・機械の確かめ 2,751 合格 |

## 読む順序（推奨）

1. `01-candidates-and-plan.md` ―― 候補の一覧と段取り
2. `03-wording-proposals.md` ―― 言い回しの案とご裁定（`02-sweeps-v5.9.txt` は洗い直しの当たりの全部・`02b` は指しの照らし）
3. `04c-literature-check-2.md`・`04d-literature-proposals.md` ―― 文献の確かめ（その二）と直しの案（`04`・`04b` はその一と段取り）
4. `05-build-record.md` ―― 八度の組み立てと機械の確かめ（訂正の覚え書きつき）
5. `external-review-v5.10/`・`-r2/`・`-r3/` ―― 系統外の検分（`00-prereg.md` 事前登録 → `materials/` 渡した物 → `deepseek/`・`gemini/` 答えの逐語と呼びの記録 → `50-adoption.md` 採否）
6. `instruments/` ―― 実際の編集と確かめ（`instruments/tools/` は洗い直し・照らし・直しを入れる道具と、この束を組む道具）

## 公開の写しで伏せた所（`instruments/tools/stage_verification_v5_10.py` が数えて替えた）

計 〔本の作業場〕 5・〔鍵のファイル〕 7・〔会話の記録〕 3・名の字を符号の形に 6・〔伏せた〕（アカウントの識別子） 1・〔一時の置き場〕 1（〔鍵のファイル〕＝鍵を読むファイルの住所・〔会話の記録〕＝作業の会話の記録の住所・〔一時の置き場〕・〔本の作業場〕＝手元のフォルダの住所・〔伏せた〕＝通信の業者の答えの中のアカウントの識別子・名の字を符号の形に＝伏せの道具の中の著者の名の字を、働きの同じ符号の形に）

- `external-review-v5.10-r2/materials/manifest.json`：〔本の作業場〕 2
- `external-review-v5.10-r2/tools/call_deepseek.py`：〔鍵のファイル〕 2
- `external-review-v5.10-r2/tools/extract_gemini_v510_r2.py`：〔会話の記録〕 1
- `external-review-v5.10-r2/tools/prep_materials_v510_r2.py`：名の字を符号の形に 3
- `external-review-v5.10-r3/deepseek/call-v1.json`：〔伏せた〕（アカウントの識別子） 1
- `external-review-v5.10-r3/materials/manifest.json`：〔一時の置き場〕 1・〔本の作業場〕 1
- `external-review-v5.10-r3/tools/call_deepseek.py`：〔鍵のファイル〕 2
- `external-review-v5.10-r3/tools/extract_gemini_v510_r3.py`：〔会話の記録〕 1
- `external-review-v5.10/00-prereg.md`：〔鍵のファイル〕 1
- `external-review-v5.10/materials/manifest.json`：〔本の作業場〕 2
- `external-review-v5.10/tools/call_deepseek.py`：〔鍵のファイル〕 2
- `external-review-v5.10/tools/extract_gemini_v510.py`：〔会話の記録〕 1
- `external-review-v5.10/tools/prep_materials_v510.py`：名の字を符号の形に 3

- 著者の名の字は、論文の本文の抜き書き（`02-sweeps-v5.9.txt` の 1 か所——本文の帰属の文。v5.9 の束の差分・抜粋と同じ扱い）にだけ残す。メールのアドレスの形と鍵の形は、どのファイルにも無い（道具が確かめた）。
- 系統外の読み手に渡した物（`materials/`）は、渡した時のまま（著者の名を〔著者〕に替えた写し）。

## 入れなかった物

- 読み手の考えの写し（DeepSeek の reasoning・Gemini の thoughts）と通信の生の記録（stream-raw）——v5.9 の束と同じく、答えの逐語だけを入れた（指紋は各巡の呼びの記録 `call-*.json` に残る）
- DeepSeek に送った一通の文（`deepseek/message-v1.txt`）——`materials/` の物とお願いの文をつないだだけの重複
- 道具の古い写し（直す前の写し）・本の作業場の決めの表の道具・下ろした PDF（他者の著作物）

## 収載ファイルと SHA（SHA-256 先頭16桁・LF）

| ファイル | SHA | バイト |
|---|---|---|
| `01-candidates-and-plan.md` | `7F70FDBD4509A7B9` | 15,166 |
| `02-sweeps-v5.9.txt` | `F879E2A5C4CEDB07` | 164,063 |
| `02b-xref-check-v5.9.txt` | `A9B4FB5C425F63D3` | 4,134 |
| `03-wording-proposals.md` | `EBBF528D6A45680D` | 48,729 |
| `04-literature-check.md` | `B3A2A05F1871B08D` | 7,085 |
| `04b-literature-plan.md` | `0512F96970850888` | 6,058 |
| `04c-literature-check-2.md` | `F1E0EEEA6CF80E46` | 26,894 |
| `04d-literature-proposals.md` | `0EECE5A80B44D703` | 21,790 |
| `05-build-record.md` | `BA9CB3A803666D3E` | 34,837 |
| `external-review-v5.10/00-prereg.md` | `87C1D052300FC41B` | 6,258 |
| `external-review-v5.10/50-adoption.md` | `937E252FEC6370D5` | 19,881 |
| `external-review-v5.10/materials/request-v5.10.md` | `A94D7F47E8D26D88` | 6,583 |
| `external-review-v5.10/materials/diff-v5.10.txt` | `3789E3A88BF88ED2` | 225,923 |
| `external-review-v5.10/materials/paper-v5.10-ja-numbered.md` | `06EDDE0BDA1FD780` | 789,048 |
| `external-review-v5.10/materials/manifest.json` | `E361354D1691AB40` | 1,207 |
| `external-review-v5.10/deepseek/answer-v1.md` | `3D6AD8D54C30D469` | 17,476 |
| `external-review-v5.10/deepseek/call-v1.json` | `574E56513FAE6BFE` | 1,625 |
| `external-review-v5.10/gemini/answer-v1.md` | `FDB5307C76A0814E` | 18,297 |
| `external-review-v5.10/gemini/call-v1.json` | `3CBBC5DAE2EE3297` | 2,900 |
| `external-review-v5.10/tools/prep_materials_v510.py` | `CE5B803E28CC2633` | 4,747 |
| `external-review-v5.10/tools/call_deepseek.py` | `93D9837671771BAE` | 5,752 |
| `external-review-v5.10/tools/extract_gemini_v510.py` | `206957A248F53BED` | 3,219 |
| `external-review-v5.10-r2/00-prereg.md` | `291006A2E0D1A105` | 4,290 |
| `external-review-v5.10-r2/50-adoption.md` | `F80D935D388C78C1` | 15,954 |
| `external-review-v5.10-r2/materials/request-v5.10-r2.md` | `ADDF37E4553779B1` | 6,289 |
| `external-review-v5.10-r2/materials/diff-v5.10.txt` | `04FB5B4A249489C6` | 298,440 |
| `external-review-v5.10-r2/materials/paper-v5.10-ja-numbered.md` | `EE5D094834A726E0` | 791,024 |
| `external-review-v5.10-r2/materials/manifest.json` | `A217D84FA616626D` | 1,207 |
| `external-review-v5.10-r2/deepseek/answer-v1.md` | `6E8C5F4082466BC7` | 8,501 |
| `external-review-v5.10-r2/deepseek/call-v1.json` | `6B81397C3C0F753D` | 1,634 |
| `external-review-v5.10-r2/gemini/answer-v1.md` | `A5475248CB1FBDA8` | 15,602 |
| `external-review-v5.10-r2/gemini/call-v1.json` | `417FBFE3D3CA4118` | 2,012 |
| `external-review-v5.10-r2/tools/prep_materials_v510_r2.py` | `E42F8389665FC045` | 4,777 |
| `external-review-v5.10-r2/tools/call_deepseek.py` | `F4F0AD6219A75B81` | 5,764 |
| `external-review-v5.10-r2/tools/extract_gemini_v510_r2.py` | `08B73947E8E3D99A` | 3,681 |
| `external-review-v5.10-r3/00-prereg.md` | `6D1F2A8800AC712E` | 6,943 |
| `external-review-v5.10-r3/50-adoption.md` | `D7FFD9984C79CA14` | 11,995 |
| `external-review-v5.10-r3/materials/request-v5.10-r3.md` | `57193405B79F0786` | 13,417 |
| `external-review-v5.10-r3/materials/diff-r3.txt` | `7783A57E09EC1636` | 148,212 |
| `external-review-v5.10-r3/materials/manifest.json` | `08A1C271B7A4EA71` | 1,580 |
| `external-review-v5.10-r3/deepseek/answer-v2.md` | `A1C2BA9E9F55DB22` | 6,758 |
| `external-review-v5.10-r3/deepseek/call-v1.json` | `E87E097DDBE7B39A` | 1,674 |
| `external-review-v5.10-r3/deepseek/call-v2.json` | `7138E8AC63776A46` | 1,621 |
| `external-review-v5.10-r3/gemini/answer-v1.md` | `C48EBBFE02A151E7` | 9,266 |
| `external-review-v5.10-r3/gemini/call-v1.json` | `DBEF43741BE9BF41` | 2,180 |
| `external-review-v5.10-r3/gemini/measure-v1.json` | `6FF3C3F4341D1389` | 289 |
| `external-review-v5.10-r3/tools/prep_materials_v510_r3.py` | `90CEFEA0579877E5` | 8,119 |
| `external-review-v5.10-r3/tools/call_deepseek.py` | `16765904CC7C42E6` | 5,782 |
| `external-review-v5.10-r3/tools/extract_gemini_v510_r3.py` | `0D01E8A6140536DD` | 3,480 |
| `instruments/v5_10_changes.py` | `D57AB664063A4228` | 142,339 |
| `instruments/make_sixth_work_v5_10.py` | `A383866F21635236` | 7,062 |
| `instruments/verify_v5_10.py` | `0660D7FFB7E0D97A` | 32,662 |
| `instruments/tools/sweep_v510.py` | `0F6265AB849F9546` | 5,007 |
| `instruments/tools/sweep_v54_remnants.py` | `21651EDEF1257226` | 2,288 |
| `instruments/tools/xref_check.py` | `514B3CFF45DBFD9C` | 3,680 |
| `instruments/tools/map_ja_en.py` | `3C2B298F6A0589D9` | 4,579 |
| `instruments/tools/show_en.py` | `45DB9A548F9C2541` | 1,572 |
| `instruments/tools/pdf_text.py` | `C2E966F9763EE0CF` | 859 |
| `instruments/tools/find_targets_r2.py` | `62344D77284044D6` | 3,282 |
| `instruments/tools/apply_r2_rulings_to_changes.py` | `FB276EE044E3919A` | 16,465 |
| `instruments/tools/apply_r3_rulings.py` | `05910A5CDF71FF2C` | 10,182 |
| `instruments/tools/stage_verification_v5_10.py` | `B778CC8C5E906035` | 7,851 |
