# 地方版 週次 2026-W48（自動・推薦試算・実購入なし）

- 反省済みRace 257／PAPER PFS 56.4%／正式推薦 PFS 54.6%
- 第一失敗：{'PREDICTION_ROLE_P2': 45, 'CAPITAL_EFFICIENCY': 86, 'PREDICTION_ROLE_W': 101, 'NONE': 25}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 31 | 58.0 | 60.5 | {'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 7, 'NONE': 4} |
| KOC | 24 | 36.5 | 174.5 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 6, 'NONE': 6, 'PREDICTION_ROLE_W': 7} |
| MIZ | 36 | 33.4 | 50.8 | {'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 13, 'NONE': 3} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| SAG | 34 | 32.5 | 25.3 | {'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 9, 'NONE': 1} |
| SON | 36 | 102.8 | 37.8 | {'PREDICTION_ROLE_W': 18, 'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 14} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 257 | 31.5% | 65.0% | 31.5% | 11.3% | 14.4% | 5.4% | 23.3% | 1.52 |
| 正式推薦 | 257 | 33.5% | 60.7% | 60.7% | 75.1% | 100.0% | 72.4% | 38.9% | 1.47 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.5%（無作為9.5%、差+22.0）／P2 平均1.0頭 的中11.3%（無作為9.5%、差+1.8）／P3 平均1.0頭 的中14.4%（無作為9.5%、差+4.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.7%（無作為28.6%、差+32.1）／P2 平均6.0頭 的中75.1%（無作為57.1%、差+18.0）／P3 平均10.76頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.34/40（選択性補正込み）・能力順位 13.92/20（257R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.13/40（選択性補正込み）・能力順位 13.52/20（257R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（4.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）61R・着順まで的中 2R／的中 95R のうち的中赤字 49R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 53.8%（同じ257Rの実績 56.4%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1325点 PFS 51.4%／WIDE 453点 PFS 87.9%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 128R PFS 61.9% 的中赤字 17/42／OPEN 12R PFS 48.2% 的中赤字 1/4／SOLID 114R PFS 48.5% 的中赤字 30/47／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 254R：実績 54.9% − ミラー 53.3% = Δ 1.6pt（95%区間 -17.4〜22.3、最高1R除き -2.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（22.8%）／保護層の資金比率 0.0（257R）／組だけ的中（三連単は外れ）70R・着順まで的中 59R／的中 146R のうち的中赤字 114R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 58.3%（同じ257Rの実績 54.6%）／券種別 EXACTA 4131点 PFS 53.4%／TRIFECTA 8228点 PFS 54.1%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 128R PFS 52.2% 的中赤字 53/70／OPEN 12R PFS 82.2% 的中赤字 2/5／SOLID 114R PFS 55.3% 的中赤字 56/68／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 254R：実績 55.0% − ミラー 66.6% = Δ -11.6pt（95%区間 -37.6〜15.6、最高1R除き -19.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、152R×3券種）：購入 41／予算で削除 0／予想で除外 133／未生成・券種なし 282／役割馬の行き先 {'PURCHASED': 456}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、152R×3券種）：購入 153／予算で削除 45／予想で除外 141／未生成・券種なし 117／役割馬の行き先 {'PURCHASED': 1149, 'BUDGET_COMPRESSED': 484}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 52R／W外 100R、2着が P2 役割 8R）：STATIC 8/52（平均3.71位）／STYLE_COND 11/52（平均3.6位） 救済4・喪失1／MARKET_COND 13/50（平均2.98位） 救済11・喪失5
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 95R／W外 57R、2着が P2 役割 69R）：STATIC 75/95（平均4.19位）／STYLE_COND 75/95（平均4.09位） 救済1・喪失1／MARKET_COND 86/93（平均3.15位） 救済16・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 114 | 432,070 | RECURRING |
| P1:ROLE_W_MISS | P1 | 101 | 514,020 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 45 | 270,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 257 | 1,097,970 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 10,040 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 週次 2026-W49（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 99.9%／正式推薦 PFS 165.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 4 | 56.1 | 64.0 | {'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| MIZ | 6 | 5.3 | 278.2 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| OHI | 2 | 478.1 | 29.8 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 75.0% | 83.3% | 75.0% | 8.3% | 25.0% | 8.3% | 33.3% | 1.83 |
| 正式推薦 | 12 | 41.7% | 75.0% | 75.0% | 66.7% | 100.0% | 91.7% | 41.7% | 1.75 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中75.0%（無作為10.7%、差+64.3）／P2 平均1.0頭 的中8.3%（無作為10.7%、差-2.4）／P3 平均1.0頭 的中25.0%（無作為10.7%、差+14.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中75.0%（無作為32.2%、差+42.8）／P2 平均6.0頭 的中66.7%（無作為64.3%、差+2.3）／P3 平均9.83頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 19.58/40（選択性補正込み）・能力順位 14.81/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.95/40（選択性補正込み）・能力順位 14.02/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（6.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 26.1%（同じ12Rの実績 99.9%）／券種別 EXACTA 3点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 62点 PFS 137.7%／WIDE 22点 PFS 43.2%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 43.8% 的中赤字 2/3／OPEN 2R PFS 438.1% 的中赤字 0/1／SOLID 4R PFS 17.3% 的中赤字 1/1／市場ミラーとの差 12R：実績 99.9% − ミラー 66.4% = Δ 33.5pt（95%区間 -94.9〜188.0、最高1R除き -32.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）2R・着順まで的中 5R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 27.6%（同じ12Rの実績 165.4%）／券種別 EXACTA 228点 PFS 111.8%／TRIFECTA 492点 PFS 190.2%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 318.6% 的中赤字 2/4／OPEN 2R PFS 16.8% 的中赤字 1/1／SOLID 4R PFS 9.9% 的中赤字 3/3／市場ミラーとの差 12R：実績 165.4% − ミラー 44.9% = Δ 120.5pt（95%区間 -47.6〜412.3、最高1R除き -18.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 4／予算で削除 0／予想で除外 10／未生成・券種なし 22／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 12／予算で削除 3／予想で除外 9／未生成・券種なし 12／役割馬の行き先 {'BUDGET_COMPRESSED': 28, 'PURCHASED': 90}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 3R、2着が P2 役割 1R）：STATIC 1/9（平均3.67位）／STYLE_COND 1/9（平均3.44位） 救済0・喪失0／MARKET_COND 2/9（平均3.11位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 3R、2着が P2 役割 7R）：STATIC 7/9（平均3.56位）／STYLE_COND 7/9（平均3.44位） 救済0・喪失0／MARKET_COND 8/9（平均2.56位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 6 | 28,390 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 16,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 52,390 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 506／PAPER PFS 59.2%／正式推薦 PFS 74.8%
- 第一失敗：{'NONE': 61, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 145, 'PREDICTION_ROLE_W': 179, 'PREDICTION_ROLE_P2': 84, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 59 | 76.9 | 56.4 | {'NONE': 9, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 22, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 8, 'EXACT_ORIENTATION': 1} |
| KOC | 47 | 48.0 | 111.7 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 15} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 78 | 41.7 | 66.1 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 9, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 21, 'PREDICTION_ROLE_W': 21, 'PREDICTION_ROLE_P2': 15, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 62 | 86.7 | 54.6 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 12, 'EXACT_ORIENTATION': 2} |
| SAG | 56 | 44.6 | 29.4 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 15, 'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 15, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 506 | 33.6% | 67.4% | 33.6% | 13.6% | 14.4% | 8.1% | 23.7% | 1.55 |
| 正式推薦 | 468 | 33.5% | 61.8% | 61.8% | 73.5% | 100.0% | 68.6% | 35.3% | 1.45 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.2%（無作為9.6%、差+24.6）／P2 平均1.0頭 的中13.1%（無作為9.6%、差+3.5）／P3 平均1.0頭 的中14.6%（無作為9.6%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.2%（無作為28.8%、差+34.4）／P2 平均6.0頭 的中73.7%（無作為57.5%、差+16.1）／P3 平均10.71頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.79/40（選択性補正込み）・能力順位 13.98/20（326R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.26/40（選択性補正込み）・能力順位 13.57/20（319R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 10,200円（4.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）65R・着順まで的中 2R／的中 100R のうち的中赤字 52R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 52.5%（同じ269Rの実績 58.4%）／券種別 EXACTA 79点 PFS 31.4%／TRIFECTA 136点 PFS 11.8%／TRIO 1387点 PFS 55.3%／WIDE 475点 PFS 85.9%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 134R PFS 61.1% 的中赤字 19/45／OPEN 14R PFS 106.5% 的中赤字 1/5／SOLID 118R PFS 47.3% 的中赤字 31/48／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 266R：実績 57.0% − ミラー 53.9% = Δ 3.0pt（95%区間 -16.4〜23.7、最高1R除き -0.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（21.8%）／保護層の資金比率 0.0（269R）／組だけ的中（三連単は外れ）72R・着順まで的中 64R／的中 154R のうち的中赤字 120R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 57.0%（同じ269Rの実績 59.6%）／券種別 EXACTA 4359点 PFS 56.5%／TRIFECTA 8720点 PFS 61.7%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 134R PFS 64.1% 的中赤字 55/74／OPEN 14R PFS 72.9% 的中赤字 3/6／SOLID 118R PFS 53.7% 的中赤字 59/71／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 266R：実績 60.0% − ミラー 65.6% = Δ -5.7pt（95%区間 -33.2〜25.0、最高1R除き -13.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、164R×3券種）：購入 45／予算で削除 0／予想で除外 143／未生成・券種なし 304／役割馬の行き先 {'PURCHASED': 492}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、164R×3券種）：購入 165／予算で削除 48／予想で除外 150／未生成・券種なし 129／役割馬の行き先 {'PURCHASED': 1239, 'BUDGET_COMPRESSED': 512}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 61R／W外 103R、2着が P2 役割 9R）：STATIC 9/61（平均3.7位）／STYLE_COND 12/61（平均3.57位） 救済4・喪失1／MARKET_COND 15/59（平均3.0位） 救済12・喪失5
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 104R／W外 60R、2着が P2 役割 76R）：STATIC 82/104（平均4.13位）／STYLE_COND 82/104（平均4.04位） 救済1・喪失1／MARKET_COND 94/102（平均3.1位） 救済17・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 203 | 1,004,390 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 187 | 710,720 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 93 | 516,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 506 | 2,082,920 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 7 | 32,450 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
