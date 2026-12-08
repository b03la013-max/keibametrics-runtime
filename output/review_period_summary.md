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

- 反省済みRace 82／PAPER PFS 57.7%／正式推薦 PFS 51.1%
- 第一失敗：{'PREDICTION_ROLE_P2': 18, 'NONE': 8, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 31}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 19 | 76.3 | 33.3 | {'PREDICTION_ROLE_P2': 4, 'NONE': 2, 'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 5} |
| KNZ | 7 | 87.6 | 24.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 24 | 69.7 | 98.8 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 8, 'NONE': 4} |
| NGY | 20 | 24.8 | 38.1 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_P2': 6, 'NONE': 2} |
| SAG | 12 | 41.0 | 20.8 | {'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 3} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 82 | 34.1% | 61.0% | 34.1% | 14.6% | 15.9% | 12.2% | 28.0% | 1.54 |
| 正式推薦 | 82 | 36.6% | 69.5% | 69.5% | 73.2% | 100.0% | 82.9% | 34.1% | 1.65 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.1%（無作為9.5%、差+24.7）／P2 平均1.0頭 的中14.6%（無作為9.5%、差+5.2）／P3 平均1.0頭 的中15.9%（無作為9.5%、差+6.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中69.5%（無作為28.4%、差+41.1）／P2 平均6.0頭 的中73.2%（無作為56.8%、差+16.4）／P3 平均10.79頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.84/40（選択性補正込み）・能力順位 14.14/20（82R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.16/40（選択性補正込み）・能力順位 14.32/20（82R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 5,400円（8.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）21R・着順まで的中 2R／的中 32R のうち的中赤字 20R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 48.6%（同じ82Rの実績 57.1%）／券種別 EXACTA 35点 PFS 45.7%／TRIFECTA 72点 PFS 32.4%／TRIO 424点 PFS 57.2%／WIDE 138点 PFS 70.4%／WIN 4点 PFS 137.5%／荒れ度（発走前・1番人気オッズ）MID 38R PFS 61.8% 的中赤字 3/9／OPEN 4R PFS 145.3% 的中赤字 0/2／SOLID 38R PFS 46.7% 的中赤字 16/20／UNKNOWN 2R PFS 29.3% 的中赤字 1/1／市場ミラーとの差 80R：実績 57.7% − ミラー 69.5% = Δ -11.8pt（95%区間 -69.1〜39.3、最高1R除き -23.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（82R）／組だけ的中（三連単は外れ）21R・着順まで的中 28R／的中 49R のうち的中赤字 40R／損益分岐の倍率 平均 59.5倍／同じ点数を無作為に選んだ場合の期待PFS 38.4%（同じ82Rの実績 50.7%）／券種別 EXACTA 1419点 PFS 61.9%／TRIFECTA 3501点 PFS 46.2%／荒れ度（発走前・1番人気オッズ）MID 38R PFS 43.0% 的中赤字 14/18／OPEN 4R PFS 173.7% 的中赤字 3/4／SOLID 38R PFS 50.8% 的中赤字 22/26／UNKNOWN 2R PFS 5.9% 的中赤字 1/1／市場ミラーとの差 80R：実績 51.9% − ミラー 83.5% = Δ -31.6pt（95%区間 -72.7〜-1.2、最高1R除き -32.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、82R×3券種）：購入 28／予算で削除 0／予想で除外 76／未生成・券種なし 142／役割馬の行き先 {'PURCHASED': 246}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、82R×3券種）：購入 74／予算で削除 22／予想で除外 74／未生成・券種なし 76／役割馬の行き先 {'PURCHASED': 624, 'BUDGET_COMPRESSED': 261}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 28R／W外 54R、2着が P2 役割 5R）：STATIC 5/28（平均3.79位）／STYLE_COND 4/28（平均3.82位） 救済0・喪失1／MARKET_COND 9/28（平均2.32位） 救済7・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 57R／W外 25R、2着が P2 役割 39R）：STATIC 46/57（平均3.86位）／STYLE_COND 45/57（平均3.79位） 救済1・喪失2／MARKET_COND 50/55（平均2.78位） 救済9・喪失4

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 40 | 155,530 | RECURRING |
| P1:ROLE_W_MISS | P1 | 25 | 118,390 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 18 | 108,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 82 | 353,530 | RECURRING |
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

- 反省済みRace 256／PAPER PFS 70.0%／正式推薦 PFS 73.3%
- 第一失敗：{'PREDICTION_ROLE_P2': 37, 'NONE': 32, 'PREDICTION_ROLE_W': 88, 'CAPITAL_EFFICIENCY': 99}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 19 | 76.3 | 33.3 | {'PREDICTION_ROLE_P2': 4, 'NONE': 2, 'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 5} |
| KNZ | 19 | 104.6 | 22.3 | {'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| KOC | 15 | 27.9 | 140.5 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2} |
| KSM | 36 | 63.4 | 69.6 | {'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 10, 'NONE': 5} |
| MIZ | 36 | 109.1 | 88.4 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 13, 'PREDICTION_ROLE_P2': 3, 'NONE': 4} |
| NGY | 20 | 24.8 | 38.1 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_P2': 6, 'NONE': 2} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 27 | 35.7 | 56.2 | {'NONE': 5, 'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 7} |
| SON | 36 | 88.8 | 121.6 | {'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 13, 'NONE': 4} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 256 | 34.4% | 65.2% | 34.4% | 18.0% | 14.5% | 11.3% | 28.9% | 1.59 |
| 正式推薦 | 256 | 37.9% | 65.6% | 65.6% | 79.3% | 100.0% | 81.6% | 34.4% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.4%（無作為9.7%、差+24.6）／P2 平均1.0頭 的中18.0%（無作為9.7%、差+8.2）／P3 平均1.0頭 的中14.5%（無作為9.7%、差+4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.6%（無作為29.2%、差+36.4）／P2 平均5.98頭 的中79.3%（無作為58.2%、差+21.1）／P3 平均10.64頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.36/40（選択性補正込み）・能力順位 14.13/20（256R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.74/40（選択性補正込み）・能力順位 13.96/20（256R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 15,600円（7.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）68R・着順まで的中 6R／的中 116R のうち的中赤字 74R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 48.1%（同じ256Rの実績 69.7%）／券種別 EXACTA 114点 PFS 89.3%／TRIFECTA 208点 PFS 49.9%／TRIO 1320点 PFS 75.0%／WIDE 421点 PFS 56.1%／WIN 18点 PFS 103.9%／荒れ度（発走前・1番人気オッズ）MID 115R PFS 90.9% 的中赤字 20/42／OPEN 8R PFS 102.9% 的中赤字 0/3／SOLID 125R PFS 53.4% 的中赤字 49/66／UNKNOWN 8R PFS 31.7% 的中赤字 5/5／市場ミラーとの差 245R：実績 70.6% − ミラー 58.4% = Δ 12.1pt（95%区間 -16.0〜41.7、最高1R除き 5.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（256R）／組だけ的中（三連単は外れ）62R・着順まで的中 88R／的中 167R のうち的中赤字 129R／損益分岐の倍率 平均 59.8倍／同じ点数を無作為に選んだ場合の期待PFS 50.5%（同じ256Rの実績 73.2%）／券種別 EXACTA 4563点 PFS 83.4%／TRIFECTA 10795点 PFS 68.8%／荒れ度（発走前・1番人気オッズ）MID 115R PFS 57.9% 的中赤字 58/74／OPEN 8R PFS 500.8% 的中赤字 4/6／SOLID 125R PFS 65.2% 的中赤字 64/83／UNKNOWN 8R PFS 30.0% 的中赤字 3/4／市場ミラーとの差 244R：実績 75.2% − ミラー 57.2% = Δ 18.0pt（95%区間 -11.5〜53.0、最高1R除き 5.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、256R×3券種）：購入 96／予算で削除 0／予想で除外 230／未生成・券種なし 442／役割馬の行き先 {'PURCHASED': 768}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、256R×3券種）：購入 247／予算で削除 76／予想で除外 206／未生成・券種なし 239／役割馬の行き先 {'BUDGET_COMPRESSED': 771, 'PURCHASED': 1952}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 88R／W外 168R、2着が P2 役割 28R）：STATIC 28/88（平均3.22位）／STYLE_COND 28/88（平均3.23位） 救済3・喪失3／MARKET_COND 29/86（平均2.69位） 救済19・喪失18
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 168R／W外 88R、2着が P2 役割 131R）：STATIC 145/168（平均3.55位）／STYLE_COND 145/168（平均3.48位） 救済2・喪失2／MARKET_COND 145/160（平均2.96位） 救済15・喪失10

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 129 | 515,170 | RECURRING |
| P1:ROLE_W_MISS | P1 | 88 | 422,660 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 37 | 222,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 256 | 1,049,170 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 6 | 26,200 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
