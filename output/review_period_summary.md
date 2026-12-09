# 地方版 週次 2026-W49（自動・推薦試算・実購入なし）

- 反省済みRace 209／PAPER PFS 75.9%／正式推薦 PFS 84.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 82, 'NONE': 27, 'PREDICTION_ROLE_W': 77, 'PREDICTION_ROLE_P2': 23}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 23 | 91.2 | 38.7 | {'CAPITAL_EFFICIENCY': 13, 'NONE': 2, 'PREDICTION_ROLE_W': 8} |
| KOC | 15 | 27.9 | 140.5 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2} |
| KSM | 36 | 63.4 | 69.6 | {'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 10, 'NONE': 5} |
| MIZ | 24 | 95.2 | 104.9 | {'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_P2': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 7} |
| OHI | 60 | 86.1 | 66.7 | {'CAPITAL_EFFICIENCY': 23, 'PREDICTION_ROLE_W': 26, 'NONE': 6, 'PREDICTION_ROLE_P2': 5} |
| SAG | 15 | 31.1 | 84.5 | {'NONE': 5, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 36 | 88.8 | 121.6 | {'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 13, 'NONE': 4} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 209 | 36.8% | 67.0% | 36.8% | 20.1% | 13.9% | 10.0% | 28.2% | 1.61 |
| 正式推薦 | 209 | 37.8% | 63.2% | 63.2% | 81.8% | 100.0% | 80.9% | 33.0% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.8%（無作為9.8%、差+27.0）／P2 平均1.0頭 的中20.1%（無作為9.8%、差+10.3）／P3 平均1.0頭 的中13.9%（無作為9.8%、差+4.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.2%（無作為29.5%、差+33.6）／P2 平均5.98頭 的中81.8%（無作為58.7%、差+23.2）／P3 平均10.6頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.83/40（選択性補正込み）・能力順位 14.16/20（209R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.46/40（選択性補正込み）・能力順位 13.77/20（209R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 12,000円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）56R・着順まで的中 4R／的中 96R のうち的中赤字 60R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 45.2%（同じ209Rの実績 75.8%）／券種別 EXACTA 90点 PFS 95.3%／TRIFECTA 160点 PFS 50.3%／TRIO 1079点 PFS 86.6%／WIDE 345点 PFS 48.5%／WIN 15点 PFS 88.0%／荒れ度（発走前・1番人気オッズ）MID 92R PFS 97.8% 的中赤字 20/39／OPEN 7R PFS 169.0% 的中赤字 0/2／SOLID 104R PFS 56.0% 的中赤字 36/51／UNKNOWN 6R PFS 32.4% 的中赤字 4/4／市場ミラーとの差 200R：実績 76.8% − ミラー 55.2% = Δ 21.6pt（95%区間 -6.2〜54.7、最高1R除き 13.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（209R）／組だけ的中（三連単は外れ）51R・着順まで的中 69R／的中 139R のうち的中赤字 105R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 53.4%（同じ209Rの実績 84.6%）／券種別 EXACTA 3795点 PFS 89.1%／TRIFECTA 8743点 PFS 82.6%／荒れ度（発走前・1番人気オッズ）MID 92R PFS 82.7% 的中赤字 48/64／OPEN 7R PFS 449.0% 的中赤字 3/4／SOLID 104R PFS 64.4% 的中赤字 52/68／UNKNOWN 6R PFS 38.0% 的中赤字 2/3／市場ミラーとの差 199R：実績 87.0% − ミラー 44.6% = Δ 42.4pt（95%区間 8.3〜83.9、最高1R除き 27.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、209R×3券種）：購入 76／予算で削除 0／予想で除外 188／未生成・券種なし 363／役割馬の行き先 {'PURCHASED': 627}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、209R×3券種）：購入 202／予算で削除 65／予想で除外 162／未生成・券種なし 198／役割馬の行き先 {'BUDGET_COMPRESSED': 623, 'PURCHASED': 1593}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 77R／W外 132R、2着が P2 役割 27R）：STATIC 27/77（平均3.13位）／STYLE_COND 28/77（平均3.1位） 救済3・喪失2／MARKET_COND 24/75（平均3.03位） 救済13・喪失16
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 132R／W外 77R、2着が P2 役割 109R）：STATIC 117/132（平均3.36位）／STYLE_COND 118/132（平均3.3位） 救済1・喪失0／MARKET_COND 113/126（平均3.03位） 救済8・喪失8

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 105 | 437,930 | RECURRING |
| P1:ROLE_W_MISS | P1 | 77 | 373,120 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 23 | 138,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 209 | 857,930 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 5 | 20,200 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 週次 2026-W50（自動・推薦試算・実購入なし）

- 反省済みRace 106／PAPER PFS 50.5%／正式推薦 PFS 54.2%
- 第一失敗：{'PREDICTION_ROLE_P2': 23, 'NONE': 12, 'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 37}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 24 | 78.1 | 35.8 | {'PREDICTION_ROLE_P2': 5, 'NONE': 3, 'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 6} |
| KNZ | 11 | 58.9 | 23.2 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |
| MIZ | 29 | 53.4 | 99.4 | {'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 9, 'NONE': 5} |
| NGY | 24 | 29.8 | 54.3 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 6, 'NONE': 3} |
| SAG | 12 | 41.0 | 20.8 | {'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 3} |
| SON | 6 | 18.0 | 33.2 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 106 | 34.0% | 61.3% | 34.0% | 14.2% | 17.9% | 13.2% | 26.4% | 1.5 |
| 正式推薦 | 106 | 34.0% | 67.9% | 67.9% | 70.8% | 100.0% | 78.3% | 34.9% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.0%（無作為9.4%、差+24.5）／P2 平均1.0頭 的中14.2%（無作為9.4%、差+4.7）／P3 平均1.0頭 的中17.9%（無作為9.4%、差+8.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.9%（無作為28.3%、差+39.6）／P2 平均6.0頭 的中70.8%（無作為56.6%、差+14.2）／P3 平均10.84頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.83/40（選択性補正込み）・能力順位 14.09/20（106R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.99/40（選択性補正込み）・能力順位 14.21/20（106R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 7,800円（8.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）26R・着順まで的中 2R／的中 38R のうち的中赤字 23R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 46.4%（同じ106Rの実績 50.1%）／券種別 EXACTA 55点 PFS 29.1%／TRIFECTA 104点 PFS 22.4%／TRIO 548点 PFS 53.1%／WIDE 170点 PFS 62.2%／WIN 8点 PFS 90.0%／荒れ度（発走前・1番人気オッズ）MID 53R PFS 52.4% 的中赤字 5/12／OPEN 4R PFS 145.3% 的中赤字 0/2／SOLID 45R PFS 45.5% 的中赤字 17/23／UNKNOWN 4R PFS 8.9% 的中赤字 1/1／市場ミラーとの差 102R：実績 52.3% − ミラー 62.1% = Δ -9.8pt（95%区間 -53.2〜30.2、最高1R除き -19.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（106R）／組だけ的中（三連単は外れ）26R・着順まで的中 37R／的中 59R のうち的中赤字 46R／損益分岐の倍率 平均 59.5倍／同じ点数を無作為に選んだ場合の期待PFS 41.5%（同じ106Rの実績 53.8%）／券種別 EXACTA 1806点 PFS 56.7%／TRIFECTA 4554点 PFS 52.6%／荒れ度（発走前・1番人気オッズ）MID 53R PFS 52.7% 的中赤字 16/23／OPEN 4R PFS 173.7% 的中赤字 3/4／SOLID 45R PFS 51.7% 的中赤字 26/31／UNKNOWN 4R PFS 3.0% 的中赤字 1/1／市場ミラーとの差 102R：実績 55.8% − ミラー 92.8% = Δ -37.0pt（95%区間 -82.0〜-2.2、最高1R除き -37.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、106R×3券種）：購入 33／予算で削除 0／予想で除外 107／未生成・券種なし 178／役割馬の行き先 {'PURCHASED': 318}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、106R×3券種）：購入 93／予算で削除 25／予想で除外 102／未生成・券種なし 98／役割馬の行き先 {'PURCHASED': 808, 'BUDGET_COMPRESSED': 341}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 36R／W外 70R、2着が P2 役割 5R）：STATIC 5/36（平均3.89位）／STYLE_COND 4/36（平均3.86位） 救済0・喪失1／MARKET_COND 10/35（平均2.66位） 救済8・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 72R／W外 34R、2着が P2 役割 49R）：STATIC 59/72（平均3.81位）／STYLE_COND 58/72（平均3.75位） 救済1・喪失2／MARKET_COND 63/69（平均2.74位） 救済10・喪失4

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 46 | 177,590 | RECURRING |
| P1:ROLE_W_MISS | P1 | 34 | 171,090 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 23 | 138,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 106 | 458,290 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 529／PAPER PFS 59.5%／正式推薦 PFS 73.6%
- 第一失敗：{'NONE': 62, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 154, 'PREDICTION_ROLE_W': 190, 'PREDICTION_ROLE_P2': 86, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 66 | 75.7 | 56.2 | {'NONE': 10, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 25, 'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 8, 'EXACT_ORIENTATION': 1} |
| KOC | 47 | 48.0 | 111.7 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 15} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 84 | 39.3 | 61.1 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 9, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_W': 22, 'PREDICTION_ROLE_P2': 17, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 72 | 88.0 | 56.8 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 30, 'CAPITAL_EFFICIENCY': 15, 'EXACT_ORIENTATION': 2} |
| SAG | 56 | 44.6 | 29.4 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 15, 'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 15, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 529 | 33.6% | 66.9% | 33.6% | 14.4% | 14.2% | 7.9% | 23.4% | 1.54 |
| 正式推薦 | 491 | 33.4% | 61.3% | 61.3% | 74.1% | 100.0% | 68.8% | 34.4% | 1.45 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.2%（無作為9.6%、差+24.6）／P2 平均1.0頭 的中14.0%（無作為9.6%、差+4.4）／P3 平均1.0頭 的中14.3%（無作為9.6%、差+4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.6%（無作為28.7%、差+33.9）／P2 平均6.0頭 的中74.4%（無作為57.4%、差+17.0）／P3 平均10.74頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.81/40（選択性補正込み）・能力順位 13.98/20（349R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.25/40（選択性補正込み）・能力順位 13.57/20（342R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 11,400円（5.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）70R・着順まで的中 2R／的中 107R のうち的中赤字 55R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 51.1%（同じ292Rの実績 58.9%）／券種別 EXACTA 87点 PFS 28.5%／TRIFECTA 152点 PFS 10.5%／TRIO 1508点 PFS 57.5%／WIDE 515点 PFS 82.8%／WIN 15点 PFS 34.0%／荒れ度（発走前・1番人気オッズ）MID 143R PFS 61.6% 的中赤字 20/48／OPEN 15R PFS 100.0% 的中赤字 1/5／SOLID 131R PFS 49.2% 的中赤字 33/52／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 289R：実績 57.6% − ミラー 54.9% = Δ 2.7pt（95%区間 -17.1〜21.5、最高1R除き -0.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（20.0%）／保護層の資金比率 0.0（292R）／組だけ的中（三連単は外れ）80R・着順まで的中 68R／的中 167R のうち的中赤字 130R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 56.1%（同じ292Rの実績 58.7%）／券種別 EXACTA 4782点 PFS 55.6%／TRIFECTA 9677点 PFS 60.5%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 143R PFS 64.8% 的中赤字 57/78／OPEN 15R PFS 68.7% 的中赤字 4/7／SOLID 131R PFS 51.7% 的中赤字 66/79／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 289R：実績 59.1% − ミラー 64.0% = Δ -5.0pt（95%区間 -29.7〜22.3、最高1R除き -11.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、187R×3券種）：購入 49／予算で削除 0／予想で除外 167／未生成・券種なし 345／役割馬の行き先 {'PURCHASED': 561}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、187R×3券種）：購入 182／予算で削除 56／予想で除外 171／未生成・券種なし 152／役割馬の行き先 {'PURCHASED': 1414, 'BUDGET_COMPRESSED': 597}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 69R／W外 118R、2着が P2 役割 12R）：STATIC 12/69（平均3.72位）／STYLE_COND 15/69（平均3.61位） 救済4・喪失1／MARKET_COND 17/67（平均3.13位） 救済12・喪失6
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 116R／W外 71R、2着が P2 役割 86R）：STATIC 93/116（平均4.01位）／STYLE_COND 93/116（平均3.93位） 救済1・喪失1／MARKET_COND 104/114（平均3.11位） 救済18・喪失5

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 214 | 1,056,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 197 | 760,620 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 95 | 528,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 529 | 2,192,820 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 7 | 32,450 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-12（自動・推薦試算・実購入なし）

- 反省済みRace 280／PAPER PFS 66.1%／正式推薦 PFS 72.6%
- 第一失敗：{'PREDICTION_ROLE_P2': 42, 'NONE': 36, 'PREDICTION_ROLE_W': 97, 'CAPITAL_EFFICIENCY': 105}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 24 | 78.1 | 35.8 | {'PREDICTION_ROLE_P2': 5, 'NONE': 3, 'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 6} |
| KNZ | 23 | 87.2 | 22.1 | {'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 1} |
| KOC | 15 | 27.9 | 140.5 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2} |
| KSM | 36 | 63.4 | 69.6 | {'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 10, 'NONE': 5} |
| MIZ | 41 | 91.4 | 90.2 | {'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 5, 'NONE': 5} |
| NGY | 24 | 29.8 | 54.3 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 6, 'NONE': 3} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 27 | 35.7 | 56.2 | {'NONE': 5, 'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 7} |
| SON | 42 | 77.0 | 109.0 | {'PREDICTION_ROLE_W': 16, 'PREDICTION_ROLE_P2': 7, 'CAPITAL_EFFICIENCY': 14, 'NONE': 5} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 280 | 34.3% | 65.0% | 34.3% | 17.5% | 15.4% | 11.8% | 28.2% | 1.57 |
| 正式推薦 | 280 | 36.8% | 65.4% | 65.4% | 77.9% | 100.0% | 80.0% | 34.6% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.3%（無作為9.7%、差+24.6）／P2 平均1.0頭 的中17.5%（無作為9.7%、差+7.8）／P3 平均1.0頭 的中15.4%（無作為9.7%、差+5.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.4%（無作為29.1%、差+36.2）／P2 平均5.99頭 的中77.9%（無作為58.0%、差+19.9）／P3 平均10.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.31/40（選択性補正込み）・能力順位 14.11/20（280R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.71/40（選択性補正込み）・能力順位 13.95/20（280R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 18,000円（7.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）73R・着順まで的中 6R／的中 122R のうち的中赤字 77R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 47.3%（同じ280Rの実績 65.8%）／券種別 EXACTA 134点 PFS 76.0%／TRIFECTA 240点 PFS 43.2%／TRIO 1444点 PFS 71.9%／WIDE 453点 PFS 54.0%／WIN 22点 PFS 92.7%／荒れ度（発走前・1番人気オッズ）MID 130R PFS 83.8% 的中赤字 22/45／OPEN 8R PFS 102.9% 的中赤字 0/3／SOLID 132R PFS 52.6% 的中赤字 50/69／UNKNOWN 10R PFS 21.2% 的中赤字 5/5／市場ミラーとの差 267R：実績 67.4% − ミラー 56.5% = Δ 10.9pt（95%区間 -14.4〜36.6、最高1R除き 5.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（280R）／組だけ的中（三連単は外れ）67R・着順まで的中 97R／的中 177R のうち的中赤字 135R／損益分岐の倍率 平均 59.8倍／同じ点数を無作為に選んだ場合の期待PFS 50.6%（同じ280Rの実績 72.4%）／券種別 EXACTA 4950点 PFS 79.8%／TRIFECTA 11848点 PFS 69.3%／荒れ度（発走前・1番人気オッズ）MID 130R PFS 60.1% 的中赤字 60/79／OPEN 8R PFS 500.8% 的中赤字 4/6／SOLID 132R PFS 64.7% 的中赤字 68/88／UNKNOWN 10R PFS 24.0% 的中赤字 3/4／市場ミラーとの差 266R：実績 74.8% − ミラー 63.0% = Δ 11.8pt（95%区間 -17.1〜45.9、最高1R除き 0.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、280R×3券種）：購入 101／予算で削除 0／予想で除外 261／未生成・券種なし 478／役割馬の行き先 {'PURCHASED': 840}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、280R×3券種）：購入 266／予算で削除 79／予想で除外 234／未生成・券種なし 261／役割馬の行き先 {'BUDGET_COMPRESSED': 851, 'PURCHASED': 2136}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 96R／W外 184R、2着が P2 役割 28R）：STATIC 28/96（平均3.3位）／STYLE_COND 28/96（平均3.29位） 救済3・喪失3／MARKET_COND 30/93（平均2.78位） 救済20・喪失18
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 183R／W外 97R、2着が P2 役割 141R）：STATIC 158/183（平均3.56位）／STYLE_COND 158/183（平均3.49位） 救済2・喪失2／MARKET_COND 158/174（平均2.93位） 救済16・喪失10

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 135 | 537,230 | RECURRING |
| P1:ROLE_W_MISS | P1 | 97 | 475,360 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 42 | 252,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 280 | 1,153,930 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 6 | 26,200 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
