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

- 反省済みRace 31／PAPER PFS 63.9%／正式推薦 PFS 83.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 13, 'NONE': 3, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 11 | 64.2 | 58.0 | {'CAPITAL_EFFICIENCY': 6, 'NONE': 2, 'PREDICTION_ROLE_W': 3} |
| MIZ | 12 | 5.1 | 142.0 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |
| OHI | 8 | 155.1 | 29.6 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 5} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 51.6% | 71.0% | 51.6% | 16.1% | 12.9% | 6.5% | 19.4% | 1.58 |
| 正式推薦 | 31 | 35.5% | 64.5% | 64.5% | 77.4% | 100.0% | 80.6% | 25.8% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中51.6%（無作為9.7%、差+41.9）／P2 平均1.0頭 的中16.1%（無作為9.7%、差+6.4）／P3 平均1.0頭 的中12.9%（無作為9.7%、差+3.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.5%（無作為29.1%、差+35.4）／P2 平均6.0頭 的中77.4%（無作為58.2%、差+19.2）／P3 平均10.74頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.61/40（選択性補正込み）・能力順位 14.21/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.24/40（選択性補正込み）・能力順位 13.68/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 31.6%（同じ31Rの実績 63.9%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 161点 PFS 88.9%／WIDE 54点 PFS 32.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 36.6% 的中赤字 3/5／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 15R PFS 41.8% 的中赤字 3/4／市場ミラーとの差 31R：実績 63.9% − ミラー 71.0% = Δ -7.1pt（95%区間 -83.3〜71.2、最高1R除き -32.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）8R・着順まで的中 8R／的中 18R のうち的中赤字 14R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 37.8%（同じ31Rの実績 83.2%）／券種別 EXACTA 579点 PFS 59.7%／TRIFECTA 1281点 PFS 93.8%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 160.4% 的中赤字 3/6／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 15R PFS 29.9% 的中赤字 9/10／市場ミラーとの差 31R：実績 83.2% − ミラー 42.2% = Δ 41.0pt（95%区間 -43.0〜165.7、最高1R除き -12.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 6／予算で削除 0／予想で除外 32／未生成・券種なし 55／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 25／予算で削除 10／予想で除外 27／未生成・券種なし 31／役割馬の行き先 {'BUDGET_COMPRESSED': 99, 'PURCHASED': 234}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 15R、2着が P2 役割 3R）：STATIC 3/16（平均3.94位）／STYLE_COND 3/16（平均3.81位） 救済0・喪失0／MARKET_COND 4/16（平均3.56位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 11R、2着が P2 役割 16R）：STATIC 17/20（平均3.25位）／STYLE_COND 17/20（平均3.25位） 救済0・喪失0／MARKET_COND 17/20（平均2.9位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 68,950 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 58,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 146,950 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 525／PAPER PFS 58.6%／正式推薦 PFS 73.1%
- 第一失敗：{'NONE': 62, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 153, 'PREDICTION_ROLE_W': 187, 'PREDICTION_ROLE_P2': 86, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 66 | 75.7 | 56.2 | {'NONE': 10, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 25, 'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 8, 'EXACT_ORIENTATION': 1} |
| KOC | 47 | 48.0 | 111.7 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 15} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 84 | 39.3 | 61.1 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 9, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_W': 22, 'PREDICTION_ROLE_P2': 17, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 68 | 82.9 | 52.3 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 27, 'CAPITAL_EFFICIENCY': 14, 'EXACT_ORIENTATION': 2} |
| SAG | 56 | 44.6 | 29.4 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 15, 'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 15, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 525 | 33.7% | 67.2% | 33.7% | 13.9% | 14.1% | 8.0% | 23.2% | 1.54 |
| 正式推薦 | 487 | 33.5% | 61.6% | 61.6% | 73.9% | 100.0% | 68.8% | 34.5% | 1.45 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.3%（無作為9.6%、差+24.7）／P2 平均1.0頭 的中13.4%（無作為9.6%、差+3.8）／P3 平均1.0頭 的中14.1%（無作為9.6%、差+4.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.9%（無作為28.7%、差+34.2）／P2 平均6.0頭 的中74.1%（無作為57.4%、差+16.8）／P3 平均10.73頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.76/40（選択性補正込み）・能力順位 13.97/20（345R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.27/40（選択性補正込み）・能力順位 13.57/20（338R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 11,400円（5.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）68R・着順まで的中 2R／的中 105R のうち的中赤字 55R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 51.3%（同じ288Rの実績 57.2%）／券種別 EXACTA 87点 PFS 28.5%／TRIFECTA 152点 PFS 10.5%／TRIO 1486点 PFS 55.5%／WIDE 507点 PFS 82.0%／WIN 15点 PFS 34.0%／荒れ度（発走前・1番人気オッズ）MID 141R PFS 59.5% 的中赤字 20/47／OPEN 15R PFS 100.0% 的中赤字 1/5／SOLID 129R PFS 47.7% 的中赤字 33/51／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 285R：実績 55.9% − ミラー 55.3% = Δ 0.6pt（95%区間 -18.6〜20.3、最高1R除き -3.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（20.3%）／保護層の資金比率 0.0（288R）／組だけ的中（三連単は外れ）78R・着順まで的中 67R／的中 164R のうち的中赤字 128R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 56.1%（同じ288Rの実績 57.7%）／券種別 EXACTA 4710点 PFS 54.2%／TRIFECTA 9509点 PFS 59.4%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 141R PFS 62.2% 的中赤字 56/76／OPEN 15R PFS 68.7% 的中赤字 4/7／SOLID 129R PFS 52.3% 的中赤字 65/78／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 285R：実績 58.1% − ミラー 64.0% = Δ -5.9pt（95%区間 -31.1〜23.3、最高1R除き -12.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、183R×3券種）：購入 47／予算で削除 0／予想で除外 165／未生成・券種なし 337／役割馬の行き先 {'PURCHASED': 549}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、183R×3券種）：購入 178／予算で削除 55／予想で除外 168／未生成・券種なし 148／役割馬の行き先 {'PURCHASED': 1383, 'BUDGET_COMPRESSED': 583}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 68R／W外 115R、2着が P2 役割 11R）：STATIC 11/68（平均3.76位）／STYLE_COND 14/68（平均3.65位） 救済4・喪失1／MARKET_COND 17/66（平均3.12位） 救済12・喪失5
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 115R／W外 68R、2着が P2 役割 85R）：STATIC 92/115（平均4.03位）／STYLE_COND 92/115（平均3.95位） 救済1・喪失1／MARKET_COND 103/113（平均3.11位） 救済18・喪失5

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 211 | 1,046,390 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 195 | 751,280 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 95 | 528,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 525 | 2,177,480 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 7 | 32,450 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
