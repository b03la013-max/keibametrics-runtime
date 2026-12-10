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

- 反省済みRace 167／PAPER PFS 47.5%／正式推薦 PFS 61.1%
- 第一失敗：{'PREDICTION_ROLE_P2': 30, 'NONE': 25, 'PREDICTION_ROLE_W': 60, 'CAPITAL_EFFICIENCY': 52}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 42 | 76.0 | 43.9 | {'PREDICTION_ROLE_P2': 6, 'NONE': 8, 'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 12} |
| KNZ | 11 | 58.9 | 23.2 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |
| MIZ | 36 | 48.9 | 112.5 | {'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 9, 'NONE': 7} |
| NGY | 42 | 24.2 | 47.0 | {'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 7, 'NONE': 6} |
| SAG | 12 | 41.0 | 20.8 | {'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 3} |
| SON | 24 | 33.7 | 75.6 | {'PREDICTION_ROLE_P2': 4, 'NONE': 4, 'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 4} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 167 | 31.7% | 59.3% | 31.7% | 14.4% | 17.4% | 9.6% | 24.6% | 1.47 |
| 正式推薦 | 167 | 28.1% | 64.1% | 64.1% | 74.3% | 100.0% | 70.7% | 31.7% | 1.55 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.7%（無作為9.4%、差+22.4）／P2 平均1.0頭 的中14.4%（無作為9.4%、差+5.0）／P3 平均1.0頭 的中17.4%（無作為9.4%、差+8.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.1%（無作為28.1%、差+36.0）／P2 平均6.0頭 的中74.3%（無作為56.2%、差+18.0）／P3 平均10.89頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.44/40（選択性補正込み）・能力順位 13.92/20（167R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.74/40（選択性補正込み）・能力順位 13.99/20（167R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,500円（7.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）38R・着順まで的中 3R／的中 54R のうち的中赤字 29R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 50.7%（同じ167Rの実績 47.2%）／券種別 EXACTA 70点 PFS 26.6%／TRIFECTA 128点 PFS 23.0%／TRIO 861点 PFS 47.9%／WIDE 280点 PFS 60.8%／WIN 11点 PFS 65.5%／荒れ度（発走前・1番人気オッズ）MID 88R PFS 51.0% 的中赤字 6/21／OPEN 7R PFS 83.8% 的中赤字 0/2／SOLID 67R PFS 43.4% 的中赤字 22/30／UNKNOWN 5R PFS 7.7% 的中赤字 1/1／市場ミラーとの差 162R：実績 48.9% − ミラー 60.2% = Δ -11.4pt（95%区間 -40.3〜16.2、最高1R除き -17.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（167R）／組だけ的中（三連単は外れ）31R・着順まで的中 53R／的中 87R のうち的中赤字 61R／損益分岐の倍率 平均 55.4倍／同じ点数を無作為に選んだ場合の期待PFS 42.6%（同じ167Rの実績 60.8%）／券種別 EXACTA 2651点 PFS 69.8%／TRIFECTA 6649点 PFS 57.2%／荒れ度（発走前・1番人気オッズ）MID 88R PFS 59.8% 的中赤字 25/39／OPEN 7R PFS 108.8% 的中赤字 3/4／SOLID 67R PFS 63.1% 的中赤字 32/43／UNKNOWN 5R PFS 2.6% 的中赤字 1/1／市場ミラーとの差 162R：実績 62.5% − ミラー 76.4% = Δ -13.9pt（95%区間 -47.5〜16.4、最高1R除き -19.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、167R×3券種）：購入 48／予算で削除 0／予想で除外 162／未生成・券種なし 291／役割馬の行き先 {'PURCHASED': 501}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、167R×3券種）：購入 137／予算で削除 39／予想で除外 168／未生成・券種なし 157／役割馬の行き先 {'PURCHASED': 1228, 'BUDGET_COMPRESSED': 591}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 53R／W外 114R、2着が P2 役割 8R）：STATIC 8/53（平均3.77位）／STYLE_COND 7/53（平均3.75位） 救済0・喪失1／MARKET_COND 15/52（平均2.85位） 救済10・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 107R／W外 60R、2着が P2 役割 77R）：STATIC 89/107（平均3.64位）／STYLE_COND 88/107（平均3.64位） 救済2・喪失3／MARKET_COND 95/104（平均2.8位） 救済13・喪失5

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 61 | 222,470 | RECURRING |
| P1:ROLE_W_MISS | P1 | 60 | 294,090 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 30 | 174,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 167 | 662,170 | RECURRING |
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

- 反省済みRace 341／PAPER PFS 62.0%／正式推薦 PFS 73.1%
- 第一失敗：{'PREDICTION_ROLE_P2': 49, 'NONE': 49, 'PREDICTION_ROLE_W': 123, 'CAPITAL_EFFICIENCY': 120}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 42 | 76.0 | 43.9 | {'PREDICTION_ROLE_P2': 6, 'NONE': 8, 'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 12} |
| KNZ | 23 | 87.2 | 22.1 | {'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 1} |
| KOC | 15 | 27.9 | 140.5 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2} |
| KSM | 36 | 63.4 | 69.6 | {'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 10, 'NONE': 5} |
| MIZ | 48 | 83.1 | 101.3 | {'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 16, 'PREDICTION_ROLE_P2': 8, 'NONE': 7} |
| NGY | 42 | 24.2 | 47.0 | {'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 7, 'NONE': 6} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 27 | 35.7 | 56.2 | {'NONE': 5, 'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 7} |
| SON | 60 | 65.3 | 106.3 | {'PREDICTION_ROLE_W': 26, 'PREDICTION_ROLE_P2': 9, 'CAPITAL_EFFICIENCY': 17, 'NONE': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 341 | 33.1% | 63.3% | 33.1% | 17.0% | 15.5% | 10.3% | 27.0% | 1.55 |
| 正式推薦 | 341 | 33.4% | 63.9% | 63.9% | 78.3% | 100.0% | 76.0% | 33.1% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.1%（無作為9.6%、差+23.5）／P2 平均1.0頭 的中17.0%（無作為9.6%、差+7.4）／P3 平均1.0頭 的中15.5%（無作為9.6%、差+5.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.9%（無作為28.9%、差+35.0）／P2 平均5.99頭 的中78.3%（無作為57.5%、差+20.7）／P3 平均10.72頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.04/40（選択性補正込み）・能力順位 14.02/20（341R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.64/40（選択性補正込み）・能力順位 13.89/20（341R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 19,700円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）85R・着順まで的中 7R／的中 138R のうち的中赤字 83R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 49.3%（同じ341Rの実績 61.8%）／券種別 EXACTA 149点 PFS 70.1%／TRIFECTA 264点 PFS 41.6%／TRIO 1757点 PFS 66.0%／WIDE 563点 PFS 54.9%／WIN 25点 PFS 81.6%／荒れ度（発走前・1番人気オッズ）MID 165R PFS 76.5% 的中赤字 23/54／OPEN 11R PFS 74.6% 的中赤字 0/3／SOLID 154R PFS 50.7% 的中赤字 55/76／UNKNOWN 11R PFS 19.8% 的中赤字 5/5／市場ミラーとの差 327R：実績 63.1% − ミラー 56.6% = Δ 6.5pt（95%区間 -15.5〜29.1、最高1R除き 1.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（341R）／組だけ的中（三連単は外れ）72R・着順まで的中 113R／的中 205R のうち的中赤字 150R／損益分岐の倍率 平均 57.7倍／同じ点数を無作為に選んだ場合の期待PFS 49.8%（同じ341Rの実績 72.9%）／券種別 EXACTA 5795点 PFS 82.4%／TRIFECTA 13943点 PFS 69.0%／荒れ度（発走前・1番人気オッズ）MID 165R PFS 62.4% 的中赤字 69/95／OPEN 11R PFS 393.7% 的中赤字 4/6／SOLID 154R PFS 68.0% 的中赤字 74/100／UNKNOWN 11R PFS 22.9% 的中赤字 3/4／市場ミラーとの差 326R：実績 75.1% − ミラー 59.7% = Δ 15.4pt（95%区間 -10.1〜46.2、最高1R除き 5.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、341R×3券種）：購入 116／予算で削除 0／予想で除外 316／未生成・券種なし 591／役割馬の行き先 {'PURCHASED': 1023}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、341R×3券種）：購入 310／予算で削除 93／予想で除外 300／未生成・券種なし 320／役割馬の行き先 {'BUDGET_COMPRESSED': 1101, 'PURCHASED': 2556}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 113R／W外 228R、2着が P2 役割 31R）：STATIC 31/113（平均3.34位）／STYLE_COND 31/113（平均3.33位） 救済3・喪失3／MARKET_COND 35/110（平均2.85位） 救済22・喪失18
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 218R／W外 123R、2着が P2 役割 169R）：STATIC 188/218（平均3.51位）／STYLE_COND 188/218（平均3.48位） 救済3・喪失3／MARKET_COND 190/209（平均2.92位） 救済19・喪失11

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 150 | 582,110 | RECURRING |
| P1:ROLE_W_MISS | P1 | 123 | 598,360 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 49 | 288,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 341 | 1,357,810 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 6 | 26,200 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
