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

- 反省済みRace 92／PAPER PFS 87.7%／正式推薦 PFS 57.7%
- 第一失敗：{'CAPITAL_EFFICIENCY': 41, 'NONE': 6, 'PREDICTION_ROLE_W': 35, 'PREDICTION_ROLE_P2': 10}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 23 | 91.2 | 38.7 | {'CAPITAL_EFFICIENCY': 13, 'NONE': 2, 'PREDICTION_ROLE_W': 8} |
| KSM | 10 | 42.6 | 36.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3} |
| MIZ | 24 | 95.2 | 104.9 | {'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_P2': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 7} |
| OHI | 26 | 84.4 | 45.6 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 14, 'NONE': 2, 'PREDICTION_ROLE_P2': 3} |
| SON | 9 | 113.5 | 38.4 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 92 | 38.0% | 67.4% | 38.0% | 19.6% | 10.9% | 8.7% | 27.2% | 1.58 |
| 正式推薦 | 92 | 37.0% | 62.0% | 62.0% | 81.5% | 100.0% | 83.7% | 25.0% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.0%（無作為9.8%、差+28.2）／P2 平均1.0頭 的中19.6%（無作為9.8%、差+9.8）／P3 平均1.0頭 的中10.9%（無作為9.8%、差+1.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.0%（無作為29.4%、差+32.6）／P2 平均5.99頭 的中81.5%（無作為58.6%、差+22.9）／P3 平均10.6頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.67/40（選択性補正込み）・能力順位 14.18/20（92R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.28/40（選択性補正込み）・能力順位 13.46/20（92R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 6,000円（8.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）23R・着順まで的中 3R／的中 41R のうち的中赤字 26R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 36.2%（同じ92Rの実績 87.7%）／券種別 EXACTA 42点 PFS 61.4%／TRIFECTA 80点 PFS 86.5%／TRIO 474点 PFS 105.9%／WIDE 152点 PFS 40.9%／WIN 6点 PFS 41.7%／荒れ度（発走前・1番人気オッズ）MID 37R PFS 110.2% 的中赤字 8/15／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 50R PFS 63.5% 的中赤字 16/23／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 89R：実績 89.7% − ミラー 57.6% = Δ 32.1pt（95%区間 -17.9〜85.8、最高1R除き 14.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（92R）／組だけ的中（三連単は外れ）27R・着順まで的中 23R／的中 61R のうち的中赤字 51R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 46.0%（同じ92Rの実績 57.7%）／券種別 EXACTA 1725点 PFS 62.7%／TRIFECTA 3795点 PFS 55.4%／荒れ度（発走前・1番人気オッズ）MID 37R PFS 87.9% 的中赤字 17/23／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 50R PFS 38.8% 的中赤字 31/35／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 89R：実績 58.8% − ミラー 37.5% = Δ 21.3pt（95%区間 -13.4〜67.3、最高1R除き 2.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、92R×3券種）：購入 34／予算で削除 0／予想で除外 84／未生成・券種なし 158／役割馬の行き先 {'PURCHASED': 276}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、92R×3券種）：購入 82／予算で削除 33／予想で除外 71／未生成・券種なし 90／役割馬の行き先 {'BUDGET_COMPRESSED': 269, 'PURCHASED': 706}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 35R／W外 57R、2着が P2 役割 11R）：STATIC 11/35（平均3.09位）／STYLE_COND 11/35（平均3.06位） 救済1・喪失1／MARKET_COND 11/35（平均3.2位） 救済6・喪失6
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 57R／W外 35R、2着が P2 役割 47R）：STATIC 51/57（平均3.33位）／STYLE_COND 52/57（平均3.25位） 救済1・喪失0／MARKET_COND 48/55（平均3.04位） 救済2・喪失4

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 51 | 223,070 | RECURRING |
| P1:ROLE_W_MISS | P1 | 35 | 166,330 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 10 | 60,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 92 | 409,070 | RECURRING |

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

- 反省済みRace 57／PAPER PFS 94.5%／正式推薦 PFS 38.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 27, 'PREDICTION_ROLE_W': 21, 'PREDICTION_ROLE_P2': 6, 'NONE': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 12 | 115.6 | 21.1 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 5} |
| KSM | 10 | 42.6 | 36.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3} |
| MIZ | 12 | 177.6 | 67.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |
| OHI | 14 | 23.3 | 30.2 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3} |
| SON | 9 | 113.5 | 38.4 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 57 | 31.6% | 68.4% | 31.6% | 17.5% | 8.8% | 10.5% | 29.8% | 1.56 |
| 正式推薦 | 57 | 38.6% | 63.2% | 63.2% | 82.5% | 100.0% | 86.0% | 24.6% | 1.49 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.6%（無作為9.9%、差+21.7）／P2 平均1.0頭 的中17.5%（無作為9.9%、差+7.6）／P3 平均1.0頭 的中8.8%（無作為9.9%、差-1.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.2%（無作為29.7%、差+33.5）／P2 平均5.98頭 的中82.5%（無作為59.0%、差+23.4）／P3 平均10.47頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.88/40（選択性補正込み）・能力順位 14.1/20（57R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.41/40（選択性補正込み）・能力順位 13.32/20（57R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（8.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）14R・着順まで的中 3R／的中 29R のうち的中赤字 20R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 38.6%（同じ57Rの実績 94.5%）／券種別 EXACTA 31点 PFS 83.2%／TRIFECTA 56点 PFS 123.6%／TRIO 291点 PFS 108.4%／WIDE 90点 PFS 37.7%／WIN 5点 PFS 50.0%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 143.8% 的中赤字 5/9／SOLID 33R PFS 68.5% 的中赤字 13/18／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 54R：実績 97.9% − ミラー 52.3% = Δ 45.6pt（95%区間 -21.8〜126.7、最高1R除き 17.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（57R）／組だけ的中（三連単は外れ）17R・着順まで的中 14R／的中 40R のうち的中赤字 35R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 50.0%（同じ57Rの実績 38.6%）／券種別 EXACTA 1074点 PFS 58.5%／TRIFECTA 2346点 PFS 29.5%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 30.2% 的中赤字 13/15／SOLID 33R PFS 44.3% 的中赤字 21/24／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 54R：実績 39.4% − ミラー 32.4% = Δ 7.0pt（95%区間 -13.6〜31.1、最高1R除き -0.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、57R×3券種）：購入 26／予算で削除 0／予想で除外 50／未生成・券種なし 95／役割馬の行き先 {'PURCHASED': 171}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、57R×3券種）：購入 53／予算で削除 22／予想で除外 41／未生成・券種なし 55／役割馬の行き先 {'BUDGET_COMPRESSED': 156, 'PURCHASED': 441}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 39R、2着が P2 役割 7R）：STATIC 7/18（平均2.44位）／STYLE_COND 7/18（平均2.5位） 救済1・喪失1／MARKET_COND 7/18（平均2.83位） 救済5・喪失5
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 36R／W外 21R、2着が P2 役割 30R）：STATIC 33/36（平均3.42位）／STYLE_COND 34/36（平均3.28位） 救済1・喪失0／MARKET_COND 30/34（平均3.09位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 35 | 144,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 21 | 97,480 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 57 | 246,780 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
