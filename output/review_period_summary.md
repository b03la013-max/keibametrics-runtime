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

- 反省済みRace 158／PAPER PFS 46.3%／正式推薦 PFS 61.6%
- 第一失敗：{'PREDICTION_ROLE_P2': 30, 'NONE': 24, 'PREDICTION_ROLE_W': 57, 'CAPITAL_EFFICIENCY': 47}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 38 | 81.2 | 42.7 | {'PREDICTION_ROLE_P2': 6, 'NONE': 7, 'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 10} |
| KNZ | 11 | 58.9 | 23.2 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |
| MIZ | 36 | 48.9 | 112.5 | {'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 9, 'NONE': 7} |
| NGY | 39 | 23.9 | 47.5 | {'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_P2': 7, 'NONE': 6} |
| SAG | 12 | 41.0 | 20.8 | {'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 3} |
| SON | 22 | 20.8 | 79.0 | {'PREDICTION_ROLE_P2': 4, 'NONE': 4, 'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 3} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 158 | 32.3% | 58.9% | 32.3% | 14.6% | 17.1% | 9.5% | 22.8% | 1.46 |
| 正式推薦 | 158 | 28.5% | 63.9% | 63.9% | 72.8% | 100.0% | 70.9% | 31.6% | 1.53 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.3%（無作為9.4%、差+22.9）／P2 平均1.0頭 的中14.6%（無作為9.4%、差+5.2）／P3 平均1.0頭 的中17.1%（無作為9.4%、差+7.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.9%（無作為28.2%、差+35.7）／P2 平均6.0頭 的中72.8%（無作為56.4%、差+16.4）／P3 平均10.87頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.38/40（選択性補正込み）・能力順位 13.85/20（158R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.57/40（選択性補正込み）・能力順位 13.88/20（158R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 8,900円（7.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）34R・着順まで的中 2R／的中 49R のうち的中赤字 26R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 53.2%（同じ158Rの実績 46.0%）／券種別 EXACTA 65点 PFS 24.6%／TRIFECTA 120点 PFS 19.4%／TRIO 814点 PFS 47.0%／WIDE 266点 PFS 59.4%／WIN 10点 PFS 72.0%／荒れ度（発走前・1番人気オッズ）MID 84R PFS 48.8% 的中赤字 6/19／OPEN 6R PFS 99.1% 的中赤字 0/2／SOLID 63R PFS 42.4% 的中赤字 19/27／UNKNOWN 5R PFS 7.7% 的中赤字 1/1／市場ミラーとの差 153R：実績 47.7% − ミラー 58.2% = Δ -10.5pt（95%区間 -40.8〜18.3、最高1R除き -16.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（158R）／組だけ的中（三連単は外れ）29R・着順まで的中 50R／的中 81R のうち的中赤字 56R／損益分岐の倍率 平均 56.8倍／同じ点数を無作為に選んだ場合の期待PFS 43.7%（同じ158Rの実績 61.3%）／券種別 EXACTA 2543点 PFS 70.2%／TRIFECTA 6487点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 84R PFS 60.6% 的中赤字 23/37／OPEN 6R PFS 120.0% 的中赤字 3/4／SOLID 63R PFS 62.6% 的中赤字 29/39／UNKNOWN 5R PFS 2.6% 的中赤字 1/1／市場ミラーとの差 153R：実績 63.1% − ミラー 75.5% = Δ -12.5pt（95%区間 -44.5〜20.6、最高1R除き -18.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、158R×3券種）：購入 41／予算で削除 0／予想で除外 157／未生成・券種なし 276／役割馬の行き先 {'PURCHASED': 474}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、158R×3券種）：購入 128／予算で削除 35／予想で除外 162／未生成・券種なし 149／役割馬の行き先 {'PURCHASED': 1174, 'BUDGET_COMPRESSED': 544}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 51R／W外 107R、2着が P2 役割 8R）：STATIC 8/51（平均3.71位）／STYLE_COND 7/51（平均3.69位） 救済0・喪失1／MARKET_COND 15/50（平均2.88位） 救済10・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 101R／W外 57R、2着が P2 役割 71R）：STATIC 83/101（平均3.76位）／STYLE_COND 82/101（平均3.76位） 救済2・喪失3／MARKET_COND 89/98（平均2.87位） 救済13・喪失5

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 57 | 285,090 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 56 | 214,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 30 | 174,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 158 | 645,140 | RECURRING |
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

- 反省済みRace 332／PAPER PFS 61.8%／正式推薦 PFS 73.5%
- 第一失敗：{'PREDICTION_ROLE_P2': 49, 'NONE': 48, 'PREDICTION_ROLE_W': 120, 'CAPITAL_EFFICIENCY': 115}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 38 | 81.2 | 42.7 | {'PREDICTION_ROLE_P2': 6, 'NONE': 7, 'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 10} |
| KNZ | 23 | 87.2 | 22.1 | {'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 1} |
| KOC | 15 | 27.9 | 140.5 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2} |
| KSM | 36 | 63.4 | 69.6 | {'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 10, 'NONE': 5} |
| MIZ | 48 | 83.1 | 101.3 | {'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 16, 'PREDICTION_ROLE_P2': 8, 'NONE': 7} |
| NGY | 39 | 23.9 | 47.5 | {'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_P2': 7, 'NONE': 6} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 27 | 35.7 | 56.2 | {'NONE': 5, 'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 7} |
| SON | 58 | 61.0 | 108.0 | {'PREDICTION_ROLE_W': 25, 'PREDICTION_ROLE_P2': 9, 'CAPITAL_EFFICIENCY': 16, 'NONE': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 332 | 33.4% | 63.3% | 33.4% | 17.2% | 15.4% | 10.2% | 26.2% | 1.54 |
| 正式推薦 | 332 | 33.7% | 63.9% | 63.9% | 77.7% | 100.0% | 76.2% | 33.1% | 1.55 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.4%（無作為9.6%、差+23.8）／P2 平均1.0頭 的中17.2%（無作為9.6%、差+7.5）／P3 平均1.0頭 的中15.4%（無作為9.6%、差+5.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.9%（無作為28.9%、差+34.9）／P2 平均5.99頭 的中77.7%（無作為57.7%、差+20.1）／P3 平均10.71頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.02/40（選択性補正込み）・能力順位 13.99/20（332R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.56/40（選択性補正込み）・能力順位 13.83/20（332R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 19,100円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）81R・着順まで的中 6R／的中 133R のうち的中赤字 80R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 50.4%（同じ332Rの実績 61.6%）／券種別 EXACTA 144点 PFS 70.7%／TRIFECTA 256点 PFS 40.5%／TRIO 1710点 PFS 66.1%／WIDE 549点 PFS 54.1%／WIN 24点 PFS 85.0%／荒れ度（発走前・1番人気オッズ）MID 161R PFS 76.0% 的中赤字 23/52／OPEN 10R PFS 82.9% 的中赤字 0/3／SOLID 150R PFS 50.5% 的中赤字 52/73／UNKNOWN 11R PFS 19.8% 的中赤字 5/5／市場ミラーとの差 318R：実績 62.9% − ミラー 55.5% = Δ 7.5pt（95%区間 -15.4〜30.7、最高1R除き 2.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（332R）／組だけ的中（三連単は外れ）70R・着順まで的中 110R／的中 199R のうち的中赤字 145R／損益分岐の倍率 平均 58.5倍／同じ点数を無作為に選んだ場合の期待PFS 50.4%（同じ332Rの実績 73.3%）／券種別 EXACTA 5687点 PFS 82.8%／TRIFECTA 13781点 PFS 69.4%／荒れ度（発走前・1番人気オッズ）MID 161R PFS 62.9% 的中赤字 67/93／OPEN 10R PFS 415.9% 的中赤字 4/6／SOLID 150R PFS 67.9% 的中赤字 71/96／UNKNOWN 11R PFS 22.9% 的中赤字 3/4／市場ミラーとの差 317R：実績 75.5% − ミラー 59.1% = Δ 16.4pt（95%区間 -8.5〜47.1、最高1R除き 6.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、332R×3券種）：購入 109／予算で削除 0／予想で除外 311／未生成・券種なし 576／役割馬の行き先 {'PURCHASED': 996}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、332R×3券種）：購入 301／予算で削除 89／予想で除外 294／未生成・券種なし 312／役割馬の行き先 {'BUDGET_COMPRESSED': 1054, 'PURCHASED': 2502}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 111R／W外 221R、2着が P2 役割 31R）：STATIC 31/111（平均3.3位）／STYLE_COND 31/111（平均3.29位） 救済3・喪失3／MARKET_COND 35/108（平均2.87位） 救済22・喪失18
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 212R／W外 120R、2着が P2 役割 163R）：STATIC 182/212（平均3.57位）／STYLE_COND 182/212（平均3.53位） 救済3・喪失3／MARKET_COND 184/203（平均2.96位） 救済19・喪失11

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 145 | 574,080 | RECURRING |
| P1:ROLE_W_MISS | P1 | 120 | 589,360 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 49 | 288,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 332 | 1,340,780 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 6 | 26,200 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
