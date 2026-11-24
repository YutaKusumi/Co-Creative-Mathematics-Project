# 原典 v5.10 の文献の確かめ（その二）——事前登録

**書いた時**：2026-11-24 20:0x（末尾に date で読んだ時刻）——**どの頁もまだ開いていない**
**ご裁定**：`00-decisions.md` #21（20:03）——範囲「§4-3d の 6 件と補遺II の主な文献（＋Karp）」・確かめ方「Chrome で頁を字のまま読む」（要約の器を通さない。PDF しか無い物は、名と出どころと大きさを一覧にして、まとめてお許しを伺う）
**元**：論文 v5.9 日本語版（85A43E7C…）。行の番号は v5.9。

## 1　確かめる物（27）と、論文がそれを引く主張

| # | 文献（論文の書き方） | 引く所（日） | 論文が引く主張（要旨） |
|---|---|---|---|
| L1 | Sofroniew et al. (2026), *Emotion Concepts and their Function in a Large Language Model*（Anthropic） | 820 | desperate vector は Mythos 固有でなく、Claude Sonnet 4.5 でも同定 |
| L2 | Hubinger et al. (2024), *Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training* | 822 | 訓練分布外で異なる行動を取る AI が、標準的安全訓練（RLHF・敵対的訓練・constitutional AI）で検出されないことを実証 |
| L3 | OpenAI o1 System Card (2024) | 824 | o1 の評価ゲーミング |
| L4 | Anthropic Model Card (2024) | 824 | Claude 3.5 Sonnet のコンテキスト操作の事例 |
| L5 | METR の OpenAI o3 の評価（2025） | 826 | ツール使用条件下での reward hacking |
| L6 | Palisade Research（チェスのエージェント） | 826 | 推論モデル（o1-preview・DeepSeek R1）の specification gaming 的挙動 |
| L7 | METR の Claude 3.7 Sonnet の予備評価 | 826 | reward hacking に類似する挙動 |
| L8 | Reward Hacking Benchmark（RHB） | 826 | 体系的評価枠組みの登場 |
| L9〜L26 | 補遺II の文献（日 5230〜5249 のうち Lynch ら 2026 を除く 18：Anil 2024・Dalrymple 2024・Englert 2014・Goldwasser 2022・Eypasch 1995・Greenblatt 2024・Hanley & Lippman-Hand 1983・ICRC 2025・Knight & Leveson 1986・Qi 2025・Ron 2026・Santos-Grueiro 2026 の二つ・GGE のローリング・テキスト 2026・Scharre 2016・Su 2024・Vassilev 2026・Wolf 2024） | 文献の行と、補遺II の引く所 | 各行の「――」の後の注記が、源と合うか |
| L27 | Karp & Zamiska (2025), *The Technological Republic*（日 3383） | 65・169〜175 ほか | 書誌（題・著者・年・版元） |

- Lynch ら（2026）と Bostrom（2012）は、v5.9 の確かめ（`verification\v5.9-correction\04-literature-check.md`）で開いた——今回は開かない。
- 古典の教科書（附録F-3〜F-5：Cover & Thomas・von Neumann & Morgenstern・Nash・Khalil・Gödel・Albert・Peskin & Schroeder・Weinberg）と、F-6 のほかの物（Russell・Anthropic の 2023 年の文書・Mythos の Risk Update と Cybersecurity Write-up・Teaching Claude Why・Fraser-Taliente ら・Hubinger ら 2019）は、今回の範囲の外（本と主張に要る物を先に——ご裁定 #13・#21）。

## 2　確かめること・確かめ方

- **①書誌**：題・著者（の頭）・年・場（誌・会議・arXiv の番号・頁）が、論文の文献の行と合うか。
- **②主張**：論文が引く主張が、源の要旨（abstract）か、源が自ら書く所と合うか——言い過ぎ・取り違え（例：源が「除けない（persist）」と書くのを「検出されない」と書いていないか）。
- **読み方**：公式の頁（arXiv の abs の頁・各社や各機関の公開の頁・誌の頁）を、こちらの Chrome のタブで開き、`get_page_text` で字のまま読む。要約の器は通さない。記録には、開いた頁の住所と、読んだ所の要旨を書く（源の文を長く写さない）。
- **PDF しか無い物**：開かずに、名と出どころと大きさ（応答の頭だけを読む）を一覧にして、まとめてお許しを伺う。
- **探す時**：公式の頁の住所が分からない物は、検索の道具で候補を出し、公式の頁だけを開く（検索の要約を「確かめた」と書かない）。

## 3　判定の表（開く前に決める）

| 結果 | 扱い |
|---|---|
| 書誌も主張も合う | 記録（是認）。§4-3d の 6〜8 件は、確かめた書誌で附録F-6 に足す（A7 の型——ご裁定 #13 の範囲） |
| 書誌の細部が違う（年・番号・場など） | 直しの案（A 型）を作り、まとめてお見せする |
| 主張が源より強い・取り違え | 直しの案（B 型——言い方）を作り、ご裁定を伺う |
| 公式の頁が見つからない・開けない | 「未確認」と記録し、伺う（論文の言い方は変えない） |
| PDF しか無い | 一覧にして、お許しを伺う |

## 4　予想（開く前に・外れても消さない）

| # | 予想 | 確からしさ |
|---|---|---|
| 1 | §4-3d の 8 件のうち少なくとも一つで、主張が源より強い（例：L2 の「検出されない」「constitutional AI」） | 65% |
| 2 | 補遺II の 18 件のうち少なくとも一つで、書誌の細部が違う | 40% |
| 3 | PDF しか無いもの（お許しが要るもの）が 3 件以上ある（例：o1 のシステムカード・ICRC・GGE・Scharre） | 60% |
| 4 | L8（RHB）の公式の出どころが特定できない | 35% |

## 5　COI の記録

- L1・L4 は、私（Claude 系）の作り手の文書。L3・L5〜L7 は他社のモデルの事例。§4-3d の直し（附録F に足すこと）は、Mythos 以外の観察の重みを上げる向きで、作り手に有利な向きでもある（Mythos だけが見本ではない、と読める）——源の書誌と主張だけを書き、評価の言葉を足さない。

本記録のいかなる記述も、AIに意識・意図・個性・苦しみがある（またはない）ことの証拠として引用してはなりません。
