# 地方版 週次 2026-W49（自動・推薦試算・実購入なし）

- 反省済みRace 209／PAPER PFS 75.8%／正式推薦 PFS 84.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 82, 'NONE': 27, 'PREDICTION_ROLE_W': 77, 'PREDICTION_ROLE_P2': 23}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 23 | 91.2 | 38.7 | {'CAPITAL_EFFICIENCY': 13, 'NONE': 2, 'PREDICTION_ROLE_W': 8} |
| KOC | 15 | 27.9 | 140.5 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2} |
| KSM | 36 | 63.4 | 69.6 | {'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 10, 'NONE': 5} |
| MIZ | 24 | 95.2 | 104.9 | {'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_P2': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 7} |
| OHI | 60 | 86.1 | 66.7 | {'CAPITAL_EFFICIENCY': 23, 'PREDICTION_ROLE_W': 26, 'NONE': 6, 'PREDICTION_ROLE_P2': 5} |
| SAG | 15 | 31.1 | 84.5 | {'NONE': 5, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 36 | 88.5 | 121.6 | {'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 13, 'NONE': 4} |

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

- 反省済みRace 9／PAPER PFS 62.4%／正式推薦 PFS 21.6%
- 第一失敗：{'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 7 | 86.3 | 27.8 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |
| NGY | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| SAG | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_P2': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 9 | 22.2% | 55.6% | 22.2% | 0.0% | 33.3% | 11.1% | 22.2% | 1.67 |
| 正式推薦 | 9 | 33.3% | 55.6% | 55.6% | 66.7% | 100.0% | 66.7% | 33.3% | 1.44 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中22.2%（無作為9.7%、差+12.5）／P2 平均1.0頭 的中0.0%（無作為9.7%、差-9.7）／P3 平均1.0頭 的中33.3%（無作為9.7%、差+23.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.6%（無作為29.2%、差+26.3）／P2 平均6.0頭 的中66.7%（無作為58.5%、差+8.2）／P3 平均10.33頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.78/40（選択性補正込み）・能力順位 14.5/20（9R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.52/40（選択性補正込み）・能力順位 14.07/20（9R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（14.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 3R のうち的中赤字 2R／損益分岐の倍率 平均 9.2倍／同じ点数を無作為に選んだ場合の期待PFS 106.5%（同じ9Rの実績 62.4%）／券種別 EXACTA 6点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 47点 PFS 90.4%／WIDE 14点 PFS 66.4%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 27.7% 的中赤字 1/1／SOLID 4R PFS 94.6% 的中赤字 1/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 8R：実績 68.2% − ミラー 202.1% = Δ -133.9pt（95%区間 -546.6〜116.1、最高1R除き -237.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（9R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 96.3%（同じ9Rの実績 21.6%）／券種別 EXACTA 147点 PFS 3.6%／TRIFECTA 393点 PFS 28.4%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 21.6% 的中赤字 1/1／SOLID 4R PFS 27.0% 的中赤字 2/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 8R：実績 24.3% − ミラー 2.1% = Δ 22.2pt（95%区間 0.0〜54.6、最高1R除き 11.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 2／予算で削除 0／予想で除外 11／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 27}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 5／予算で削除 0／予想で除外 13／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 66, 'BUDGET_COMPRESSED': 27}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 7R、2着が P2 役割 0R）：STATIC 0/2（平均3.5位）／STYLE_COND 0/2（平均4.0位） 救済0・喪失0／MARKET_COND 1/2（平均4.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 4R、2着が P2 役割 2R）：STATIC 4/5（平均4.2位）／STYLE_COND 3/5（平均4.2位） 救済0・喪失1／MARKET_COND 3/4（平均2.75位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 18,240 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 6,320 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 9 | 42,320 | RECURRING |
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

- 反省済みRace 183／PAPER PFS 75.0%／正式推薦 PFS 80.7%
- 第一失敗：{'CAPITAL_EFFICIENCY': 70, 'PREDICTION_ROLE_W': 67, 'NONE': 24, 'PREDICTION_ROLE_P2': 22}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 12 | 115.6 | 21.1 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 5} |
| KOC | 15 | 27.9 | 140.5 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2} |
| KSM | 36 | 63.4 | 69.6 | {'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 10, 'NONE': 5} |
| MIZ | 19 | 144.2 | 53.1 | {'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 2} |
| NGY | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 16 | 27.6 | 79.2 | {'NONE': 5, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |
| SON | 36 | 88.5 | 121.6 | {'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 13, 'NONE': 4} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 183 | 33.9% | 66.7% | 33.9% | 18.6% | 14.8% | 10.9% | 29.0% | 1.62 |
| 正式推薦 | 183 | 38.3% | 63.4% | 63.4% | 81.4% | 100.0% | 80.3% | 34.4% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.9%（無作為9.9%、差+24.0）／P2 平均1.0頭 的中18.6%（無作為9.9%、差+8.7）／P3 平均1.0頭 的中14.8%（無作為9.9%、差+4.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.4%（無作為29.6%、差+33.8）／P2 平均5.98頭 的中81.4%（無作為58.8%、差+22.6）／P3 平均10.55頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.51/40（選択性補正込み）・能力順位 14.15/20（183R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.49/40（選択性補正込み）・能力順位 13.8/20（183R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 11,400円（7.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）49R・着順まで的中 4R／的中 87R のうち的中赤字 56R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 51.1%（同じ183Rの実績 75.0%）／券種別 EXACTA 85点 PFS 100.9%／TRIFECTA 152点 PFS 53.0%／TRIO 943点 PFS 83.8%／WIDE 297点 PFS 49.9%／WIN 14点 PFS 94.3%／荒れ度（発走前・1番人気オッズ）MID 81R PFS 101.5% 的中赤字 18/34／OPEN 4R PFS 57.5% 的中赤字 0/1／SOLID 91R PFS 58.7% 的中赤字 34/48／UNKNOWN 7R PFS 28.4% 的中赤字 4/4／市場ミラーとの差 173R：実績 76.4% − ミラー 61.0% = Δ 15.4pt（95%区間 -21.5〜52.5、最高1R除き 6.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（183R）／組だけ的中（三連単は外れ）43R・着順まで的中 63R／的中 121R のうち的中赤字 92R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 58.1%（同じ183Rの実績 80.7%）／券種別 EXACTA 3291点 PFS 89.1%／TRIFECTA 7687点 PFS 77.1%／荒れ度（発走前・1番人気オッズ）MID 81R PFS 63.1% 的中赤字 45/57／OPEN 4R PFS 774.8% 的中赤字 1/2／SOLID 91R PFS 69.5% 的中赤字 44/59／UNKNOWN 7R PFS 32.6% 的中赤字 2/3／市場ミラーとの差 172R：実績 83.7% − ミラー 42.5% = Δ 41.3pt（95%区間 5.1〜88.4、最高1R除き 23.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、183R×3券種）：購入 70／予算で削除 0／予想で除外 165／未生成・券種なし 314／役割馬の行き先 {'PURCHASED': 549}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、183R×3券種）：購入 178／予算で削除 54／予想で除外 145／未生成・券種なし 172／役割馬の行き先 {'BUDGET_COMPRESSED': 537, 'PURCHASED': 1394}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 62R／W外 121R、2着が P2 役割 23R）：STATIC 23/62（平均2.97位）／STYLE_COND 24/62（平均2.98位） 救済3・喪失2／MARKET_COND 21/60（平均2.9位） 救済13・喪失15
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 116R／W外 67R、2着が P2 役割 94R）：STATIC 103/116（平均3.43位）／STYLE_COND 103/116（平均3.36位） 救済1・喪失1／MARKET_COND 98/109（平均3.04位） 救済6・喪失7

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 92 | 365,960 | RECURRING |
| P1:ROLE_W_MISS | P1 | 67 | 322,510 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 22 | 132,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 183 | 737,960 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 6 | 26,200 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
