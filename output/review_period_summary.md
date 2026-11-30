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

- 反省済みRace 18／PAPER PFS 66.0%／正式推薦 PFS 112.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 7, 'NONE': 2, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 6 | 30.8 | 46.6 | {'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 8 | 7.4 | 209.9 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| OHI | 4 | 246.8 | 14.9 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 3} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 61.1% | 77.8% | 61.1% | 11.1% | 22.2% | 11.1% | 22.2% | 1.67 |
| 正式推薦 | 18 | 33.3% | 66.7% | 66.7% | 72.2% | 100.0% | 88.9% | 33.3% | 1.61 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中61.1%（無作為10.3%、差+50.8）／P2 平均1.0頭 的中11.1%（無作為10.3%、差+0.8）／P3 平均1.0頭 的中22.2%（無作為10.3%、差+11.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為31.0%、差+35.7）／P2 平均6.0頭 的中72.2%（無作為61.9%、差+10.3）／P3 平均10.22頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.0/40（選択性補正込み）・能力順位 14.29/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.52/40（選択性補正込み）・能力順位 13.47/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（8.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 29.8%（同じ18Rの実績 66.0%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 92点 PFS 92.8%／WIDE 30点 PFS 38.7%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 32.3% 的中赤字 2/3／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 7R PFS 12.7% 的中赤字 2/2／市場ミラーとの差 18R：実績 66.0% − ミラー 74.0% = Δ -8.0pt（95%区間 -108.2〜105.5、最高1R除き -51.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 31.0%（同じ18Rの実績 112.1%）／券種別 EXACTA 342点 PFS 77.5%／TRIFECTA 738点 PFS 128.2%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 238.9% 的中赤字 2/4／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 7R PFS 9.0% 的中赤字 4/4／市場ミラーとの差 18R：実績 112.1% − ミラー 63.9% = Δ 48.3pt（95%区間 -93.4〜272.6、最高1R除き -46.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 4／予算で削除 0／予想で除外 19／未生成・券種なし 31／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 15／予算で削除 4／予想で除外 17／未生成・券種なし 18／役割馬の行き先 {'BUDGET_COMPRESSED': 47, 'PURCHASED': 137}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 7R、2着が P2 役割 1R）：STATIC 1/11（平均3.82位）／STYLE_COND 1/11（平均3.64位） 救済0・喪失0／MARKET_COND 2/11（平均3.09位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 6R、2着が P2 役割 9R）：STATIC 9/12（平均3.83位）／STYLE_COND 9/12（平均3.75位） 救済0・喪失0／MARKET_COND 11/12（平均2.58位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 8 | 38,380 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 34,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 86,380 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 512／PAPER PFS 58.5%／正式推薦 PFS 73.9%
- 第一失敗：{'NONE': 61, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 147, 'PREDICTION_ROLE_W': 182, 'PREDICTION_ROLE_P2': 85, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 61 | 73.3 | 54.6 | {'NONE': 9, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 23, 'PREDICTION_ROLE_W': 12, 'PREDICTION_ROLE_P2': 8, 'EXACT_ORIENTATION': 1} |
| KOC | 47 | 48.0 | 111.7 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 15} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 80 | 41.2 | 64.3 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 9, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 22, 'PREDICTION_ROLE_W': 21, 'PREDICTION_ROLE_P2': 16, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 64 | 84.2 | 52.8 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 12, 'EXACT_ORIENTATION': 2} |
| SAG | 56 | 44.6 | 29.4 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 15, 'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 15, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 512 | 33.6% | 67.4% | 33.6% | 13.7% | 14.5% | 8.2% | 23.4% | 1.54 |
| 正式推薦 | 474 | 33.3% | 61.6% | 61.6% | 73.6% | 100.0% | 68.8% | 35.0% | 1.45 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.2%（無作為9.6%、差+24.5）／P2 平均1.0頭 的中13.1%（無作為9.6%、差+3.5）／P3 平均1.0頭 的中14.6%（無作為9.6%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.0%（無作為28.8%、差+34.2）／P2 平均6.0頭 的中73.8%（無作為57.5%、差+16.3）／P3 平均10.71頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.76/40（選択性補正込み）・能力順位 13.96/20（332R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.23/40（選択性補正込み）・能力順位 13.55/20（325R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 10,800円（5.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）66R・着順まで的中 2R／的中 101R のうち的中赤字 53R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 52.1%（同じ275Rの実績 57.0%）／券種別 EXACTA 84点 PFS 29.5%／TRIFECTA 144点 PFS 11.1%／TRIO 1417点 PFS 54.1%／WIDE 483点 PFS 84.9%／WIN 15点 PFS 34.0%／荒れ度（発走前・1番人気オッズ）MID 136R PFS 60.2% 的中赤字 19/45／OPEN 15R PFS 100.0% 的中赤字 1/5／SOLID 121R PFS 46.1% 的中赤字 32/49／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 272R：実績 55.7% − ミラー 54.8% = Δ 0.9pt（95%区間 -19.7〜20.5、最高1R除き -2.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（21.3%）／保護層の資金比率 0.0（275R）／組だけ的中（三連単は外れ）72R・着順まで的中 65R／的中 156R のうち的中赤字 122R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 56.5%（同じ275Rの実績 58.4%）／券種別 EXACTA 4473点 PFS 55.2%／TRIFECTA 8966点 PFS 60.2%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 136R PFS 63.2% 的中赤字 55/74／OPEN 15R PFS 68.7% 的中赤字 4/7／SOLID 121R PFS 52.6% 的中赤字 60/72／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 272R：実績 58.8% − ミラー 66.4% = Δ -7.7pt（95%区間 -34.6〜20.9、最高1R除き -15.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、170R×3券種）：購入 45／予算で削除 0／予想で除外 152／未生成・券種なし 313／役割馬の行き先 {'PURCHASED': 510}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、170R×3券種）：購入 168／予算で削除 49／予想で除外 158／未生成・券種なし 135／役割馬の行き先 {'PURCHASED': 1286, 'BUDGET_COMPRESSED': 531}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 63R／W外 107R、2着が P2 役割 9R）：STATIC 9/63（平均3.73位）／STYLE_COND 12/63（平均3.6位） 救済4・喪失1／MARKET_COND 15/61（平均3.0位） 救済12・喪失5
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 107R／W外 63R、2着が P2 役割 78R）：STATIC 84/107（平均4.15位）／STYLE_COND 84/107（平均4.06位） 救済1・喪失1／MARKET_COND 97/105（平均3.09位） 救済18・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 206 | 1,022,390 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 189 | 720,710 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 94 | 522,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 512 | 2,116,910 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 7 | 32,450 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
