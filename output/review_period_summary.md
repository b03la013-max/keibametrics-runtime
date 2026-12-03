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

- 反省済みRace 112／PAPER PFS 84.3%／正式推薦 PFS 56.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 47, 'NONE': 9, 'PREDICTION_ROLE_W': 42, 'PREDICTION_ROLE_P2': 14}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 23 | 91.2 | 38.7 | {'CAPITAL_EFFICIENCY': 13, 'NONE': 2, 'PREDICTION_ROLE_W': 8} |
| KSM | 15 | 56.1 | 50.9 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| MIZ | 24 | 95.2 | 104.9 | {'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_P2': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 7} |
| OHI | 36 | 85.4 | 46.1 | {'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_W': 18, 'NONE': 3, 'PREDICTION_ROLE_P2': 5} |
| SON | 14 | 77.6 | 31.1 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 112 | 38.4% | 70.5% | 38.4% | 17.9% | 10.7% | 8.9% | 27.7% | 1.61 |
| 正式推薦 | 112 | 38.4% | 62.5% | 62.5% | 80.4% | 100.0% | 83.9% | 27.7% | 1.54 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.4%（無作為9.7%、差+28.6）／P2 平均1.0頭 的中17.9%（無作為9.7%、差+8.1）／P3 平均1.0頭 的中10.7%（無作為9.7%、差+1.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.5%（無作為29.2%、差+33.3）／P2 平均5.99頭 的中80.4%（無作為58.3%、差+22.0）／P3 平均10.66頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.67/40（選択性補正込み）・能力順位 14.29/20（112R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.46/40（選択性補正込み）・能力順位 13.69/20（112R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 6,600円（7.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）29R・着順まで的中 3R／的中 49R のうち的中赤字 29R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 39.6%（同じ112Rの実績 84.3%）／券種別 EXACTA 49点 PFS 52.7%／TRIFECTA 88点 PFS 78.6%／TRIO 578点 PFS 102.7%／WIDE 186点 PFS 39.6%／WIN 8点 PFS 51.2%／荒れ度（発走前・1番人気オッズ）MID 50R PFS 107.1% 的中赤字 10/21／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 55R PFS 59.4% 的中赤字 16/24／UNKNOWN 4R PFS 20.4% 的中赤字 3/3／市場ミラーとの差 105R：実績 85.8% − ミラー 56.2% = Δ 29.7pt（95%区間 -12.7〜79.3、最高1R除き 14.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（112R）／組だけ的中（三連単は外れ）33R・着順まで的中 31R／的中 74R のうち的中赤字 61R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 48.8%（同じ112Rの実績 56.0%）／券種別 EXACTA 2094点 PFS 62.3%／TRIFECTA 4626点 PFS 53.1%／荒れ度（発走前・1番人気オッズ）MID 50R PFS 79.5% 的中赤字 27/34／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 55R PFS 37.4% 的中赤字 31/36／UNKNOWN 4R PFS 48.3% 的中赤字 1/2／市場ミラーとの差 105R：実績 56.9% − ミラー 34.8% = Δ 22.1pt（95%区間 -8.0〜62.0、最高1R除き 6.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、112R×3券種）：購入 40／予算で削除 0／予想で除外 102／未生成・券種なし 194／役割馬の行き先 {'PURCHASED': 336}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、112R×3券種）：購入 103／予算で削除 37／予想で除外 87／未生成・券種なし 109／役割馬の行き先 {'BUDGET_COMPRESSED': 331, 'PURCHASED': 863}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 43R／W外 69R、2着が P2 役割 12R）：STATIC 12/43（平均3.23位）／STYLE_COND 13/43（平均3.19位） 救済2・喪失1／MARKET_COND 14/42（平均3.21位） 救済9・喪失7
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 70R／W外 42R、2着が P2 役割 56R）：STATIC 61/70（平均3.51位）／STYLE_COND 62/70（平均3.39位） 救済1・喪失0／MARKET_COND 55/65（平均3.09位） 救済3・喪失6

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 61 | 252,120 | RECURRING |
| P1:ROLE_W_MISS | P1 | 42 | 195,460 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 14 | 84,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 112 | 480,120 | RECURRING |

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

- 反省済みRace 77／PAPER PFS 87.8%／正式推薦 PFS 41.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 33, 'PREDICTION_ROLE_W': 28, 'PREDICTION_ROLE_P2': 10, 'NONE': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 12 | 115.6 | 21.1 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 5} |
| KSM | 15 | 56.1 | 50.9 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| MIZ | 12 | 177.6 | 67.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |
| OHI | 24 | 49.7 | 37.3 | {'PREDICTION_ROLE_W': 10, 'NONE': 3, 'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 5} |
| SON | 14 | 77.6 | 31.1 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 77 | 33.8% | 72.7% | 33.8% | 15.6% | 9.1% | 10.4% | 29.9% | 1.61 |
| 正式推薦 | 77 | 40.3% | 63.6% | 63.6% | 80.5% | 100.0% | 85.7% | 28.6% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.8%（無作為9.8%、差+24.0）／P2 平均1.0頭 的中15.6%（無作為9.8%、差+5.8）／P3 平均1.0頭 的中9.1%（無作為9.8%、差-0.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為29.4%、差+34.2）／P2 平均5.99頭 的中80.5%（無作為58.5%、差+22.0）／P3 平均10.6頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.08/40（選択性補正込み）・能力順位 14.29/20（77R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.64/40（選択性補正込み）・能力順位 13.7/20（77R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,800円（7.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）20R・着順まで的中 3R／的中 37R のうち的中赤字 23R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 43.0%（同じ77Rの実績 87.8%）／券種別 EXACTA 38点 PFS 67.9%／TRIFECTA 64点 PFS 108.1%／TRIO 395点 PFS 103.0%／WIDE 124点 PFS 36.5%／WIN 7点 PFS 58.6%／荒れ度（発走前・1番人気オッズ）MID 35R PFS 127.2% 的中赤字 7/15／SOLID 38R PFS 61.9% 的中赤字 13/19／UNKNOWN 4R PFS 20.4% 的中赤字 3/3／市場ミラーとの差 70R：実績 90.4% − ミラー 51.4% = Δ 39.0pt（95%区間 -14.6〜101.6、最高1R除き 16.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（77R）／組だけ的中（三連単は外れ）23R・着順まで的中 22R／的中 53R のうち的中赤字 45R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 52.9%（同じ77Rの実績 41.1%）／券種別 EXACTA 1443点 PFS 59.0%／TRIFECTA 3177点 PFS 32.9%／荒れ度（発走前・1番人気オッズ）MID 35R PFS 39.7% 的中赤字 23/26／SOLID 38R PFS 41.6% 的中赤字 21/25／UNKNOWN 4R PFS 48.3% 的中赤字 1/2／市場ミラーとの差 70R：実績 41.0% − ミラー 29.6% = Δ 11.4pt（95%区間 -5.9〜29.8、最高1R除き 5.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、77R×3券種）：購入 32／予算で削除 0／予想で除外 68／未生成・券種なし 131／役割馬の行き先 {'PURCHASED': 231}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、77R×3券種）：購入 74／予算で削除 26／予想で除外 57／未生成・券種なし 74／役割馬の行き先 {'BUDGET_COMPRESSED': 218, 'PURCHASED': 598}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 26R／W外 51R、2着が P2 役割 8R）：STATIC 8/26（平均2.88位）／STYLE_COND 9/26（平均2.88位） 救済2・喪失1／MARKET_COND 10/25（平均2.96位） 救済8・喪失6
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 49R／W外 28R、2着が P2 役割 39R）：STATIC 43/49（平均3.65位）／STYLE_COND 44/49（平均3.47位） 救済1・喪失0／MARKET_COND 37/44（平均3.16位） 救済1・喪失4

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 45 | 173,830 | RECURRING |
| P1:ROLE_W_MISS | P1 | 28 | 126,610 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 10 | 60,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 77 | 317,830 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
