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

- 反省済みRace 25／PAPER PFS 58.0%／正式推薦 PFS 84.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 11, 'NONE': 2, 'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 21.8 | 36.9 | {'CAPITAL_EFFICIENCY': 6, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 10 | 6.1 | 169.8 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |
| OHI | 6 | 207.1 | 11.7 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 4} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 52.0% | 72.0% | 52.0% | 16.0% | 16.0% | 8.0% | 20.0% | 1.6 |
| 正式推薦 | 25 | 36.0% | 64.0% | 64.0% | 76.0% | 100.0% | 80.0% | 24.0% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中52.0%（無作為10.0%、差+42.0）／P2 平均1.0頭 的中16.0%（無作為10.0%、差+6.0）／P3 平均1.0頭 的中16.0%（無作為10.0%、差+6.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.0%（無作為30.0%、差+34.0）／P2 平均6.0頭 的中76.0%（無作為59.9%、差+16.1）／P3 平均10.48頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.68/40（選択性補正込み）・能力順位 14.04/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.65/40（選択性補正込み）・能力順位 13.36/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（6.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 8R のうち的中赤字 5R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 29.2%（同じ25Rの実績 58.0%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 127点 PFS 77.0%／WIDE 44点 PFS 36.1%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 45.0% 的中赤字 3/5／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 11R PFS 8.9% 的中赤字 2/2／市場ミラーとの差 25R：実績 58.0% − ミラー 68.8% = Δ -10.8pt（95%区間 -97.5〜83.0、最高1R除き -43.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）6R・着順まで的中 6R／的中 14R のうち的中赤字 12R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 40.5%（同じ25Rの実績 84.0%）／券種別 EXACTA 468点 PFS 67.0%／TRIFECTA 1032点 PFS 91.7%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 174.7% 的中赤字 3/5／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 11R PFS 12.1% 的中赤字 7/7／市場ミラーとの差 25R：実績 84.0% − ミラー 50.1% = Δ 33.8pt（95%区間 -69.9〜186.7、最高1R除き -33.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 5／予算で削除 0／予想で除外 25／未生成・券種なし 45／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 19／予算で削除 8／予想で除外 23／未生成・券種なし 25／役割馬の行き先 {'BUDGET_COMPRESSED': 73, 'PURCHASED': 189}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 12R、2着が P2 役割 2R）：STATIC 2/13（平均4.0位）／STYLE_COND 2/13（平均3.85位） 救済0・喪失0／MARKET_COND 3/13（平均3.38位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 9R、2着が P2 役割 13R）：STATIC 13/16（平均3.38位）／STYLE_COND 13/16（平均3.38位） 救済0・喪失0／MARKET_COND 14/16（平均2.75位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 12 | 57,530 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 52,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 123,530 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 519／PAPER PFS 58.2%／正式推薦 PFS 73.1%
- 第一失敗：{'NONE': 61, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 151, 'PREDICTION_ROLE_W': 185, 'PREDICTION_ROLE_P2': 85, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 64 | 70.3 | 52.5 | {'NONE': 9, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 25, 'PREDICTION_ROLE_W': 13, 'PREDICTION_ROLE_P2': 8, 'EXACT_ORIENTATION': 1} |
| KOC | 47 | 48.0 | 111.7 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 15} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 82 | 40.3 | 62.7 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 9, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 23, 'PREDICTION_ROLE_W': 22, 'PREDICTION_ROLE_P2': 16, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 66 | 85.1 | 51.3 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 26, 'CAPITAL_EFFICIENCY': 13, 'EXACT_ORIENTATION': 2} |
| SAG | 56 | 44.6 | 29.4 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 15, 'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 15, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 519 | 33.5% | 67.2% | 33.5% | 13.9% | 14.3% | 8.1% | 23.3% | 1.54 |
| 正式推薦 | 481 | 33.5% | 61.5% | 61.5% | 73.8% | 100.0% | 68.6% | 34.5% | 1.45 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.1%（無作為9.6%、差+24.5）／P2 平均1.0頭 的中13.4%（無作為9.6%、差+3.8）／P3 平均1.0頭 的中14.4%（無作為9.6%、差+4.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.9%（無作為28.8%、差+34.1）／P2 平均6.0頭 的中74.0%（無作為57.5%、差+16.5）／P3 平均10.72頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.73/40（選択性補正込み）・能力順位 13.95/20（339R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.23/40（選択性補正込み）・能力順位 13.54/20（332R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 10,800円（4.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）67R・着順まで的中 2R／的中 103R のうち的中赤字 54R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 51.6%（同じ282Rの実績 56.5%）／券種別 EXACTA 84点 PFS 29.5%／TRIFECTA 144点 PFS 11.1%／TRIO 1452点 PFS 53.6%／WIDE 497点 PFS 83.3%／WIN 15点 PFS 34.0%／荒れ度（発走前・1番人気オッズ）MID 139R PFS 60.6% 的中赤字 20/47／OPEN 15R PFS 100.0% 的中赤字 1/5／SOLID 125R PFS 44.8% 的中赤字 32/49／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 279R：実績 55.2% − ミラー 54.7% = Δ 0.4pt（95%区間 -18.2〜20.3、最高1R除き -3.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（20.8%）／保護層の資金比率 0.0（282R）／組だけ的中（三連単は外れ）76R・着順まで的中 65R／的中 160R のうち的中赤字 126R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 56.7%（同じ282Rの実績 57.2%）／券種別 EXACTA 4599点 PFS 54.8%／TRIFECTA 9260点 PFS 58.2%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 139R PFS 61.9% 的中赤字 56/75／OPEN 15R PFS 68.7% 的中赤字 4/7／SOLID 125R PFS 51.5% 的中赤字 63/75／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 279R：実績 57.6% − ミラー 65.1% = Δ -7.5pt（95%区間 -34.0〜22.4、最高1R除き -14.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、177R×3券種）：購入 46／予算で削除 0／予想で除外 158／未生成・券種なし 327／役割馬の行き先 {'PURCHASED': 531}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、177R×3券種）：購入 172／予算で削除 53／予想で除外 164／未生成・券種なし 142／役割馬の行き先 {'PURCHASED': 1338, 'BUDGET_COMPRESSED': 557}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 65R／W外 112R、2着が P2 役割 10R）：STATIC 10/65（平均3.77位）／STYLE_COND 13/65（平均3.65位） 救済4・喪失1／MARKET_COND 16/63（平均3.06位） 救済12・喪失5
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 111R／W外 66R、2着が P2 役割 82R）：STATIC 88/111（平均4.07位）／STYLE_COND 88/111（平均3.99位） 救済1・喪失1／MARKET_COND 100/109（平均3.09位） 救済18・喪失4

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 209 | 1,040,390 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 193 | 739,860 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 94 | 522,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 519 | 2,154,060 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 7 | 32,450 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
