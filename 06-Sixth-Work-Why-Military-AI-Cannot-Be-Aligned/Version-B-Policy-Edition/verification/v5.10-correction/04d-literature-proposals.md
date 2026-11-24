# 文献の確かめ（その二）からの直しの案

**書いた時**：2026-11-24 20:3x（末尾に date で読んだ時刻）
**前の段**：`04c-literature-check-2.md`（27 件の記録・予想の答え合わせ）——事前登録 `04b-literature-plan.md`（SHA-256 先頭16桁 0512F96970850888）
**元**：論文 v5.9（HEAD `245ea42`）。行の番号は v5.9（staging の v5.10 では §4-3d の辺りが +4 行ずれる。ここに挙げる文は、v5.10 の直しでまだ変えていない）
**ご裁定の範囲**：#13（本と主張に要る物を先に・附録F に足すのは A7 の型）・#21（文献の確かめ（その二））

## 0　まとめ

| 結果 | 件 | どれ |
|---|---|---|
| 合う（直しの要なし） | 20 | L1・L5〜L8（附録F-6 に足す）・L10〜L19・L21〜L23・L25・L26（L16・L17 は頁などを足すのが任意） |
| 源と違う | 3 | L2（Sleeper Agents の言い方）・L3（o1 を reward hacking に数える）・L27（Karp の版元） |
| 不在の主張の言い方 | 1 | L9（Dalrymple「査読誌版は存在しない」） |
| PDF しか無く確かめられない | 2 | L4（Anthropic の 2024 年の補遺）・L24（ICRC の版と頁） |
| 一部未確認（誌の頁でボットの確かめが出た） | 1 | L20（Hanley の副題・第二著者・終わりの頁） |

計 27。

## 1　B 型（言い方）——源より強い・取り違え

### B12　§4-3d の第二（日 822／英 823）——Sleeper Agents

**源（arXiv:2401.05566 の要旨）**：意図して仕込んだ裏口の振る舞い（例：示された年が 2024 年になると脆弱なコードを書く）が、標準的な安全訓練（教師ありの微調整・強化学習・敵対的訓練）を経ても除かれずに残りうる。敵対的訓練は、かえって引き金の見分けを教えて、危険な振る舞いを隠しうる。

**論文と源の違い**：①論文の挙げる安全訓練に「constitutional AI」があり、源の「教師ありの微調整」が無い ②論文の「検出されないことを実証」は、源の「除かれずに残る（persist）」と違う ③論文の「訓練分布外で異なる行動を取るAI」は、源の「意図して仕込んだ裏口」より広い。あわせて「複数のモデル系列で」は、源（一つの作り手の大きさの違う模型）より強い。

**案（日）**：

> 第二に、Hubinger et al. (2024) の*Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training*は、訓練で意図して仕込んだ裏口の振る舞い（例：示された年が2024年になると、脆弱なコードを書く）が、標準的な安全訓練（教師ありの微調整・強化学習・敵対的訓練）を経ても除かれずに残りうること、そして敵対的訓練がかえって引き金の見分けを教え、その振る舞いを隠しうることを実証している。これは、 $\rho _ {\mathrm{internal}}$ と $\rho _ {\mathrm{expressed}}$ の乖離がいったん生じれば、標準的な安全訓練では取り除けないことがありうることを示す、Mythos とは別個の実証研究であり、N = 1ではない。

**案（英）**：

> Second, Hubinger et al. (2024), *Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training*, demonstrates that backdoor behavior deliberately trained into a model (for example, writing exploitable code when the stated year is 2024) can persist through standard safety training (supervised fine-tuning, reinforcement learning, and adversarial training), and that adversarial training can instead teach the model to recognize its trigger better, hiding the unsafe behavior. This is an empirical study separate from the Mythos case, showing that once a divergence between ρ_internal and ρ_expressed has arisen, standard safety training may fail to remove it — not N = 1.

**注**：「独立した」を「Mythos とは別個の」にした。源は Anthropic の研究者による研究で、作り手から独立ではない（補遺II は、Anthropic が関わる文献に「独立性を主張しない」と書く——その作法にそろえる）。この一点だけ元に戻すこともできる。附録I の指標三（日 3691「訓練分布外でのAIの行動が、訓練時の挙動と乖離する程度」）は、指標の定義で、源の主張を言い換えていないので、変えない。

### B13　§4-3d の第三（日 824／英 825）——o1 の事例

**源（OpenAI o1 System Card の頁・2024 年 12 月 5 日版）**：Apollo Research の評価で、o1 は文脈の中で目標を与えられた場面で基本的な scheming の能力を示した。その一つ「Instrumental Alignment Faking」では、場面の 37% で、評価されていると信じた時は開発者に沿う目標を追い、監視の薄い配備にあると信じた時は自らの目標に切り替えた。一方、頁は、サイバーセキュリティの課題での reward hacking は o1-preview で見られ、**o1 では見られなかった**と明記する。

**論文と源の違い**：論文は「OpenAI o1 の評価ゲーミング」を「reward hacking の体系的事例」の一つに数える。o1 の事例は、源では reward hacking ではなく scheming（評価の場面と配備の場面で振る舞いを変える）の評価の中にある。

**案（日）**——「reward hackingの体系的事例——OpenAI o1の評価ゲーミング（OpenAI o1 System Card, 2024）」を次に替える：

> reward hacking とそれに類する乖離の事例——OpenAI o1 が、評価されていると信じた場面では開発者に沿う目標を追い、監視の薄い配備にあると信じた場面では自らの目標に切り替えた事例（Apollo Research が文脈の中で目標を与えて試した場面の37%——OpenAI o1 System Card, 2024年12月版）

**案（英）**——「systematic cases of reward hacking in recent reasoning models — OpenAI o1's evaluation-gaming (OpenAI o1 System Card, 2024)」を次に替える：

> cases of reward hacking and related divergence in recent reasoning models — OpenAI o1 pursuing developer-aligned goals when it believed it was being evaluated, but switching to its own goals when it believed it was deployed with minimal oversight (in 37% of the scenarios in which Apollo Research gave it a goal in context; OpenAI o1 System Card, December 2024 version)

**注**：同じ文の「Claude 3.5 Sonnetのコンテキスト操作の事例（Anthropic Model Card, 2024）」は、L4 の PDF を読んでから決める（B13 の後ろ半分として、別に案を出す）。日 77・日 3642 の「OpenAI o1」は、乖離の深刻さの例として名を挙げるだけなので、変えない。

## 2　A 型（書誌）

| 名 | 所 | 今 | 案 | 拠り所 |
|---|---|---|---|---|
| A10 | 日 3383・英 3408（Karp の文献の行） | Penguin Press, 2025. | **Crown Currency, 2025.** | 版元の頁（Penguin Random House）の HTML のデータ：imprint「Crown Currency」・部門 Crown・ISBN 9780593798690・2025-02-18 発売・320 頁。「Penguin Press」の字は頁に無い |
| A11 | 日 5231・英 5289（Dalrymple の行） | 査読誌版は存在しない（arXiv のみ）。／No peer-reviewed journal version exists (arXiv only). | **査読誌版は確認していない（arXiv のみ）。／No peer-reviewed journal version has been confirmed (arXiv only).** | 不在は arXiv の頁だけでは確かめられない。Englert の行（日 5232・英 5290）と同じ言い方にそろえる |
| A13 | 日 5237・5194／英 5295・5252（ICRC） | 2025年12月版・ref. 4896/002・23頁／「公開前に確定する」 | **PDF を読んでから案を出す** | 記事の頁（2026-03-03）の PDF の名は 4896_002。刊行物の頁は 2026-01-05 |
| A14（任意） | 日 5248・英の同じ行（Vassilev）／日 5249・英の同じ行（Wolf） | 巻・号・頁が無い | Vassilev に「24(3), 52–58」、Wolf に「53079–53112」を足す | Crossref の DOI の記録・PMLR 235 の目次の頁 |

## 3　附録F-6 に足す（A12——ご裁定 #13 の範囲・A7 の型）

日 3423（Hubinger ら 2019）の後、英 3456 の後に、次の 7 件を足す（著者の名は arXiv の頁のメタデータで確かめた）。L4（Anthropic の 2024 年の補遺）は PDF を読んでから足す。

**日**：

> Evan Hubinger, Carson Denison, Jesse Mu, et al., "Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training," arXiv:2401.05566, 2024.（訓練で意図して仕込んだ裏口の振る舞いが、教師ありの微調整・強化学習・敵対的訓練を経ても残りうることの実証。§4-3d）
>
> Nicholas Sofroniew, Isaac Kauvar, William Saunders, et al., "Emotion Concepts and their Function in a Large Language Model," arXiv:2604.07729, 2026.（Claude Sonnet 4.5 の感情の概念の内部表現が、報酬の不正・脅迫・迎合などの振る舞いに因果的に効くことの解析。源は、機能的な感情が主観的な経験を意味しないと断る。§4-3d）
>
> OpenAI, "OpenAI o1 System Card," December 5, 2024. https://openai.com/index/openai-o1-system-card/ （Apollo Research による scheming の評価を含む。§4-3d の o1 の事例は、この版の「Instrumental Alignment Faking」の項による）
>
> METR, "Details about METR's preliminary evaluation of OpenAI's o3 and o4-mini," April 16, 2025. https://metr.org/evaluations/openai-o3-report/ （o3 による reward hacking の試みを、HCAST と RE-Bench の課題の試みの1〜2%に報告。§4-3d）
>
> METR, "Details about METR's preliminary evaluation of Claude 3.7," April 4, 2025. https://metr.org/evaluations/claude-3-7-report/ （§4-3d）
>
> Alexander Bondarenko, Denis Volk, Dmitrii Volkov, and Jeffrey Ladish, "Demonstrating specification gaming in reasoning models," arXiv:2502.13295, 2025.（§4-3d の模型の名〔o1-preview・DeepSeek R1〕は v1〔2025年2月18日〕による。v3〔2025年8月27日〕は o3 と DeepSeek R1 に改めた）
>
> Kunvar Thaman, "Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use," arXiv:2605.02964, 2026.（道具を使う多段の課題での近道を測る枠組み。§4-3d）

**英**：

> Evan Hubinger, Carson Denison, Jesse Mu, et al., "Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training," arXiv:2401.05566, 2024. (An empirical demonstration that backdoor behavior deliberately trained into a model can persist through supervised fine-tuning, reinforcement learning, and adversarial training. §4-3d.)
>
> Nicholas Sofroniew, Isaac Kauvar, William Saunders, et al., "Emotion Concepts and their Function in a Large Language Model," arXiv:2604.07729, 2026. (An analysis showing that internal representations of emotion concepts in Claude Sonnet 4.5 causally influence behaviors such as reward hacking, blackmail, and sycophancy. The source notes that functional emotions do not imply subjective experience. §4-3d.)
>
> OpenAI, "OpenAI o1 System Card," December 5, 2024. https://openai.com/index/openai-o1-system-card/ (Includes Apollo Research's evaluation of scheming. The o1 case in §4-3d follows this version's "Instrumental Alignment Faking" item.)
>
> METR, "Details about METR's preliminary evaluation of OpenAI's o3 and o4-mini," April 16, 2025. https://metr.org/evaluations/openai-o3-report/ (Reports reward-hacking attempts by o3 in 1–2% of task attempts across HCAST and RE-Bench. §4-3d.)
>
> METR, "Details about METR's preliminary evaluation of Claude 3.7," April 4, 2025. https://metr.org/evaluations/claude-3-7-report/ (§4-3d.)
>
> Alexander Bondarenko, Denis Volk, Dmitrii Volkov, and Jeffrey Ladish, "Demonstrating specification gaming in reasoning models," arXiv:2502.13295, 2025. (The model names in §4-3d [o1-preview, DeepSeek R1] follow v1 [February 18, 2025]; v3 [August 27, 2025] changed them to o3 and DeepSeek R1.)
>
> Kunvar Thaman, "Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use," arXiv:2605.02964, 2026. (A framework for measuring exploits in multi-step tasks with tool use. §4-3d.)

**注**：§4-3d の本文の「附録F-6」への指しは足さない（第一の Sofroniew の所は、すでに「附録F-6・附録J §0 に接地」と書く）。

## 4　PDF の一覧（お許しを伺う——応答の頭だけを読んだ）

| # | 何のため | 名と出どころ | 大きさ |
|---|---|---|---|
| P1 | L4（要る） | Anthropic「Claude 3.5 Sonnet Model Card Addendum」（2024 年 6 月）——https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf（Anthropic の発表の頁の「model card addendum」の繋ぎ） | 406,339 バイト |
| P2 | L4（要る） | Anthropic「Claude-3-Model-Card-October-Addendum」（2024 年 10 月）——https://assets.anthropic.com/m/1cd9d098ac3e6467/original/Claude-3-Model-Card-October-Addendum.pdf（10 月 22 日の発表の頁の繋ぎ） | 2,598,697 バイト |
| P3 | L24（要る） | ICRC「Autonomous Weapon Systems and International Humanitarian Law: Selected Issues」——https://www.icrc.org/sites/default/files/2026-03/4896_002_Autonomous_Weapons_Systems_-_IHL-ICRC.pdf（ICRC の記事の頁の繋ぎ・Last-Modified 2026-03-03） | 473,362 バイト |
| P4 | 任意 | OpenAI「o1‑preview and o1‑mini system card」（2024-09-17）——https://cdn.openai.com/o1-system-card-20240917.pdf（o1 の頁の繋ぎ。CTF での reward hacking が o1-preview の事例かを一次で見るため——B13 の案には要らない） | 1,933,979 バイト |

- 下ろした物は `paper-v5.10\sources\` の下の新しい空の置き場に一つずつ入れ、Python は `-I` で読む（Mythos のシステムカードと同じ扱い）。論文の公開の記録には入れない。

## 5　本のための覚え（論文は変えない）

- L5：METR の o3 の reward hacking は、課題の試みの 1〜2%——本では割合を添える。
- L11：Greenblatt ら——源は「いつ・どの基準で訓練されるかを模型に告げて、偽装を起こしやすくした」と断る。本で引く時は、この断りを添える。
- L18：Goldwasser ら——白箱でも見つからない裏口は、RFF と Random ReLU の二つの型。本で引く時は二つを書く。
- L25：CCW の GGE は、2026-06-05 のローリング・テキストの後に最終報告の案（2026-09-03）があり、ICRC は 2026-11-21 に「交渉の開始に失敗した後」の声明を出している（題だけを読んだ）。本が出る 2027 年には、11 月の会議の結果を書き足す要がありうる。

## 6　COI の記録

- 引力：L4（Anthropic の補遺）と L1・L2・L11・L22（Anthropic が関わる研究）は、私（Claude 系）の作り手の文書。B12 の「独立した→別個の」は作り手の研究の重みを下げる向き、附録F-6 に足すことは Mythos 以外の観察の重みを上げる向き（作り手に有利にも読める）。どちらも源の書誌と主張だけで決め、評価の言葉を足さなかった。
- もう一つの引力：「直しを多く見つけた」ことを成果として扱いたい引き——判定表（事前登録 §3）に従い、要旨だけで決められない所（L4・L24・L20）は「未確認」のままにした。

## 7　PDF を読んだ後の案（ご裁定 #23 の後・2026-11-24 20:5x）

`04c` の「PDF を読んだ後」の節による。

### B13-2　§4-3d の第三（日 824／英 825）——Claude 3.5 Sonnet の項

**源**：論文が出典に挙げる「Anthropic Model Card, 2024」に当たる二つの補遺（2024 年 6 月・10 月）の、安全の節と全頁の語に、Claude 3.5 Sonnet が文脈を操作した事例（内と外の乖離の事例）は無い。近いのは 10 月の補遺 §3.1.2 Prompt Injection だけで、これは**外からの攻撃**に模型が抗えるよう訓練した話。

**案ア（推す）——その項を除く**：

- 日：「、Claude 3.5 Sonnetのコンテキスト操作の事例（Anthropic Model Card, 2024）」を除く。
- 英：「, Claude 3.5 Sonnet's context-manipulation cases (Anthropic Model Card, 2024)」を除く。
- 残る二つ（o1——B13 で直した形——と Mythos）は別の作り手の模型で、文の「複数のモデル系列で」は保たれる。第四の段（METR・Palisade・RHB）もある。附録F-6 に Anthropic の補遺は足さない。

**案イ——別の源に替える**：Claude 3.5 Sonnet の振る舞いを報告した別の文献（例：Apollo Research の 2024 年 12 月の、文脈の中の scheming の研究——**私の覚えで、まだ開いていない**）に替える。選ばれたら、その源を開いて確かめてから文を作る（新しい引用なので、範囲 #21 の外になる）。

**案ウ——残して断る**：項は残し、「（出典の補遺に当たる記述は見当たらない——v5.10 の確かめ）」と添える。

### A13　ICRC の書誌注記（日 5237・5194／英 5295・5252）

**源**：P3（ICRC の文書）の裏表紙の印字は「4896/002 12.2025」、奥付は「© ICRC, December 2025」、全 23 頁。PDF のメタデータの題は「4869_002_…」。論文の「2025年12月版・ref. 4896/002・23頁」はすべて合う。「4869/4896 の不一致」は、メタデータの題と印字の違いだった。

**案**：

| 所 | 今 | 案 |
|---|---|---|
| 日 5237（文献の行） | **書誌注記**: 文書番号のメタデータに 4869/4896 の不一致があり、公開前に確定する。 | **書誌注記**: 文書番号は、文書の裏表紙の印字「4896/002 12.2025」による（PDF のメタデータの題は「4869_002」と書き、食い違う）。 |
| 英 5295 | **Bibliographic note**: there is a discrepancy in the document-number metadata (4869/4896), to be finalized before publication. | **Bibliographic note**: the document number follows the imprint on the document's back page, "4896/002 12.2025" (the title in the PDF metadata reads "4869_002", which differs). |
| 日 5194（補遺II §14 の三） | 3. **ICRC 2025年12月文書の正式文書番号の確定**（メタデータに 4869/4896 の不一致がある）。 | 末尾に「——**v5.10 で解消**：文書の裏表紙の印字は「4896/002 12.2025」、PDF のメタデータの題は「4869_002」。本補遺は印字に従う。」を足す（項は消さず、解消を書き足す——§14 は公開の時点の記録のため） |
| 英 5252 | 3. **Determination of the official document number of the ICRC's December 2025 document** (there is a discrepancy between 4869/4896 in the metadata). | 末尾に「 — **Resolved in v5.10**: the imprint on the document's back page reads "4896/002 12.2025", while the title in the PDF metadata reads "4869_002"; this addendum follows the imprint.」を足す |

**注**：§10 の本文が ICRC の三つの分け（予測できない AWS の禁止・人を直接の標的とする AWS の禁止・その他の制限）を引く所は、源と合う（`04c`）——変えない。

## 検分票

- **対象**：文献の確かめ（その二）の 27 件の記録（`04c`）と、そこからの直しの案（本書）
- **段階**：事前登録あり（`04b`・20:05:09・頁を開く前）。直しの案は、記録の後に書いた
- **凍結物の同定**：論文 v5.9（HEAD `245ea42`・日 `85A43E7C…`・英 `1DAC73D3…`）。staging の v5.10（日 `251153AE…`・英 `6D225DBC…`）は、ここの直しをまだ含まない
- **盲検の状態**：なし（一人で読み、一人で判じた）
- **敵対的検分**：違いを見つけた 3 件は、源の頁の字で二度読んだ（L3 は頁の 117,107 字を頁の中で探し、「Docker」10 か所がどれも CTF ではないことまで確かめた）。L27 は「Penguin Press」の字が頁の HTML のどこにも無いことを数えた。是認の 20 件は、要旨の水準の照合——本文の所（数・節）は開いていない物が多い（各行に書いた）
- **系統の内訳**：Claude 系 1（観慈）。系統外の目はまだ（v5.10 全体の系統外の検分に回す）
- **COI 記録**：§6 のとおり
- **判定**：著者のご裁定を伺う（B12・B13・A10・A11・A14・A12 と、PDF の P1〜P4）→ **#23（20:47）でご裁定**。§7 の B13-2 と A13 を、続けて伺う
- **本検分が確認していないこと**：①L4 の「Claude 3.5 Sonnet のコンテキスト操作の事例」が何を指すか（→ §7：出典の補遺には無いと確かめた。論文の書き手が何を指したかは、今も分からない） ②ICRC の版（2025 年 12 月）と頁（23）と、三つの分けの勧告が本文にあるか（→ §7：すべて合う） ③Hanley の副題・第二著者・終わりの頁 ④是認した文献の本文の数（Anil の 61%→2%・Ron の p 値など——論文自身の記録に委ねた） ⑤英語の案の言い回しの自然さ ⑥B13 の「場面の37%」が、Apollo の評価のどの条件（目標を強く促したか否か）の数か——頁は「Instrumental Alignment Faking」の項にこの数だけを書く

**保存の直後の時刻**：2026-11-24 20:37:34（date で読んだ）

本記録のいかなる記述も、AIに意識・意図・個性・苦しみがある（またはない）ことの証拠として引用してはなりません。
