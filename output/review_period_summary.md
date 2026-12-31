# 地方版 週次 2026-W52（自動・推薦試算・実購入なし）

- 反省済みRace 302／PAPER PFS 51.5%／正式推薦 PFS 58.7%
- 第一失敗：{'PREDICTION_ROLE_W': 132, 'NONE': 28, 'CAPITAL_EFFICIENCY': 91, 'PREDICTION_ROLE_P2': 47, 'TICKET_SELECTION': 4}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：10R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 41 | 148.7 | 74.2 | {'PREDICTION_ROLE_W': 15, 'NONE': 6, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_P2': 7} |
| KOC | 12 | 27.9 | 41.4 | {'PREDICTION_ROLE_W': 7, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3} |
| MIZ | 36 | 18.9 | 28.1 | {'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 7, 'NONE': 2} |
| NGY | 60 | 33.0 | 34.8 | {'PREDICTION_ROLE_W': 30, 'CAPITAL_EFFICIENCY': 20, 'PREDICTION_ROLE_P2': 8, 'NONE': 2} |
| OHI | 22 | 23.7 | 136.0 | {'PREDICTION_ROLE_W': 10, 'NONE': 5, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 1} |
| SAG | 35 | 28.0 | 149.2 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 9, 'PREDICTION_ROLE_W': 15} |
| SON | 36 | 78.6 | 30.9 | {'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_P2': 3, 'NONE': 5, 'TICKET_SELECTION': 1} |
| URW | 60 | 31.1 | 21.6 | {'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 26, 'NONE': 2, 'PREDICTION_ROLE_P2': 12, 'TICKET_SELECTION': 2} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 302 | 29.5% | 59.9% | 29.5% | 17.2% | 13.2% | 9.3% | 22.5% | 1.52 |
| 正式推薦 | 302 | 30.5% | 56.3% | 56.3% | 75.8% | 100.0% | 57.9% | 23.8% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.5%（無作為9.6%、差+19.8）／P2 平均1.0頭 的中17.2%（無作為9.6%、差+7.6）／P3 平均1.0頭 的中13.2%（無作為9.6%、差+3.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中56.3%（無作為28.9%、差+27.4）／P2 平均6.0頭 的中75.8%（無作為57.8%、差+18.0）／P3 平均10.62頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.44/40（選択性補正込み）・能力順位 13.88/20（302R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.74/40（選択性補正込み）・能力順位 13.71/20（302R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 15,000円（6.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）61R・着順まで的中 8R／的中 106R のうち的中赤字 65R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 58.2%（同じ302Rの実績 50.6%）／券種別 EXACTA 117点 PFS 72.1%（返還 100円・1R、返還後の有効投資 11,600円で PFS 72.7%）／TRIFECTA 200点 PFS 60.3%／TRIO 1571点 PFS 48.0%（返還 3,000円・10R、返還後の有効投資 154,100円で PFS 48.9%）／WIDE 512点 PFS 48.5%（返還 1,000円・7R、返還後の有効投資 50,200円で PFS 49.4%）／WIN 21点 PFS 84.3%／荒れ度（発走前・1番人気オッズ）MID 136R PFS 40.2% 的中赤字 21/37／OPEN 19R PFS 21.2% 的中赤字 1/2／SOLID 141R PFS 64.7% 的中赤字 41/64／UNKNOWN 6R PFS 35.7% 的中赤字 2/3／市場ミラーとの差 296R：実績 50.9% − ミラー 54.7% = Δ -3.9pt（95%区間 -25.5〜19.7、最高1R除き -10.3pt）／市場ミラー対象外 6/302R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY、2026-12-23:SON_01 NO_PREPOST_POPULARITY、2026-12-24:SON_01 NO_PREPOST_POPULARITY、2026-12-26:MIZ_01 NO_PREPOST_POPULARITY、2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）302R：PARTIAL 292R・UNKNOWN 10R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 46R、NO_PRE_RACE_ODDS_TRIFECTA 25R、NO_PRE_RACE_ODDS_TRIO 302R、NO_PRE_RACE_ODDS_WIDE 256R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 93,000円（6.7%）／保護層の資金比率 0.0（302R）／組だけ的中（三連単は外れ）59R・着順まで的中 55R／的中 129R のうち的中赤字 101R／損益分岐の倍率 平均 45.3倍／同じ点数を無作為に選んだ場合の期待PFS 56.9%（同じ302Rの実績 57.9%）／券種別 EXACTA 4209点 PFS 72.4%（返還 3,800円・8R、返還後の有効投資 417,100円で PFS 73.1%）／TRIFECTA 8969点 PFS 48.6%（返還 12,700円・7R、返還後の有効投資 884,200円で PFS 49.3%）／TRIO 682点 PFS 91.6%（返還 1,300円・3R、返還後の有効投資 66,900円で PFS 93.4%）／荒れ度（発走前・1番人気オッズ）MID 136R PFS 62.4% 的中赤字 35/47／OPEN 19R PFS 15.2% 的中赤字 3/4／SOLID 141R PFS 61.4% 的中赤字 59/74／UNKNOWN 6R PFS 27.2% 的中赤字 4/4／市場ミラーとの差 296R：実績 58.6% − ミラー 50.0% = Δ 8.7pt（95%区間 -26.2〜51.2、最高1R除き -8.0pt）／市場ミラー対象外 6/302R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY、2026-12-23:SON_01 NO_PREPOST_POPULARITY、2026-12-24:SON_01 NO_PREPOST_POPULARITY、2026-12-26:MIZ_01 NO_PREPOST_POPULARITY、2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）302R：PARTIAL 241R・UNKNOWN 61R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 302R、NO_PRE_RACE_ODDS_TRIFECTA 302R、NO_PRE_RACE_ODDS_TRIO 63R）
- PAPER 実着順の組の行き先（B1・証拠のみ、302R×3券種）：購入 94／予算で削除 0／予想で除外 279／未生成・券種なし 533／役割馬の行き先 {'PURCHASED': 906}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、302R×3券種）：購入 203／予算で削除 93／予想で除外 353／未生成・券種なし 257／役割馬の行き先 {'PURCHASED': 2067, 'BUDGET_COMPRESSED': 1141}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 89R／W外 213R、2着が P2 役割 26R）：STATIC 26/89（平均3.88位）／STYLE_COND 22/89（平均3.79位） 救済2・喪失6／MARKET_COND 28/88（平均3.22位） 救済16・喪失14
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 170R／W外 132R、2着が P2 役割 123R）：STATIC 135/170（平均3.86位）／STYLE_COND 135/170（平均3.84位） 救済2・喪失2／MARKET_COND 138/166（平均3.25位） 救済21・喪失14

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 132 | 588,340 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 101 | 292,580 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 47 | 223,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 7 | 16,480 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 302 | 1,079,880 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 6 | 11,790 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 週次 2026-W53（自動・推薦試算・実購入なし）

- 反省済みRace 187／PAPER PFS 117.0%／正式推薦 PFS 64.0%
- 第一失敗：{'PREDICTION_ROLE_W': 70, 'CAPITAL_EFFICIENCY': 65, 'PREDICTION_ROLE_P2': 20, 'W_WIDTH_OR_ROLE': 1, 'NONE': 30, 'WINNER_NOT_DISCOVERED': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：18R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 24 | 54.4 | 20.4 | {'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 3, 'W_WIDTH_OR_ROLE': 1, 'NONE': 2} |
| KSM | 45 | 29.5 | 35.1 | {'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 22, 'NONE': 3, 'PREDICTION_ROLE_P2': 4} |
| MIZ | 36 | 89.5 | 124.4 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 9, 'NONE': 15, 'PREDICTION_ROLE_P2': 4} |
| OHI | 46 | 336.2 | 90.4 | {'NONE': 9, 'PREDICTION_ROLE_W': 19, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_P2': 6, 'WINNER_NOT_DISCOVERED': 1} |
| SON | 36 | 30.6 | 35.2 | {'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 18, 'NONE': 1, 'PREDICTION_ROLE_P2': 3} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 187 | 36.4% | 63.1% | 36.4% | 20.3% | 18.7% | 9.1% | 24.1% | 1.56 |
| 正式推薦 | 185 | 31.9% | 62.2% | 62.2% | 82.2% | 100.0% | 73.0% | 40.0% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.4%（無作為10.0%、差+26.4）／P2 平均1.0頭 的中20.3%（無作為10.0%、差+10.4）／P3 平均1.0頭 的中18.7%（無作為10.0%、差+8.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.2%（無作為29.9%、差+32.2）／P2 平均5.99頭 的中82.2%（無作為59.8%、差+22.4）／P3 平均10.49頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.07/40（選択性補正込み）・能力順位 13.88/20（187R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.37/40（選択性補正込み）・能力順位 14.1/20（185R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,000円（6.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）42R・着順まで的中 6R／的中 69R のうち的中赤字 38R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 36.9%（同じ187Rの実績 116.8%）／券種別 EXACTA 71点 PFS 46.8%／TRIFECTA 120点 PFS 67.8%／TRIO 963点 PFS 135.3%（返還 200円・2R、返還後の有効投資 96,100円で PFS 135.5%）／WIDE 317点 PFS 97.4%／WIN 13点 PFS 61.5%／荒れ度（発走前・1番人気オッズ）MID 89R PFS 42.1% 的中赤字 14/26／OPEN 9R PFS 1408.8% 的中赤字 0/1／SOLID 78R PFS 73.1% 的中赤字 22/39／UNKNOWN 11R PFS 16.8% 的中赤字 2/3／市場ミラーとの差 174R：実績 122.1% − ミラー 81.4% = Δ 40.7pt（95%区間 -55.7〜214.2、最高1R除き -27.2pt）／市場ミラー対象外 13/187R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:OHI_12 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY、2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）187R：COMPUTED 7R・PARTIAL 173R・UNKNOWN 7R、Q_min 平均 0.0・回収割れの決着を含む 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 21R、NO_PRE_RACE_ODDS_TRIFECTA 12R、NO_PRE_RACE_ODDS_TRIO 131R、NO_PRE_RACE_ODDS_WIDE 159R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 164,500円（14.8%）／保護層の資金比率 0.0（185R）／組だけ的中（三連単は外れ）41R・着順まで的中 67R／的中 113R のうち的中赤字 81R／損益分岐の倍率 平均 59.9倍／同じ点数を無作為に選んだ場合の期待PFS 36.9%（同じ185Rの実績 63.9%）／券種別 EXACTA 3227点 PFS 73.1%（返還 300円・1R、返還後の有効投資 322,400円で PFS 73.2%）／TRIFECTA 7203点 PFS 59.4%（返還 900円・1R、返還後の有効投資 719,400円で PFS 59.4%）／TRIO 670点 PFS 68.7%（返還 500円・1R、返還後の有効投資 66,500円で PFS 69.2%）／荒れ度（発走前・1番人気オッズ）MID 88R PFS 40.6% 的中赤字 39/48／OPEN 9R PFS 34.2% 的中赤字 1/3／SOLID 78R PFS 93.8% 的中赤字 39/57／UNKNOWN 10R PFS 64.6% 的中赤字 2/5／市場ミラーとの差 173R：実績 63.4% − ミラー 49.1% = Δ 14.3pt（95%区間 -10.8〜43.0、最高1R除き 5.8pt）／市場ミラー対象外 12/185R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY、2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）185R：COMPUTED 35R・PARTIAL 87R・UNKNOWN 63R、Q_min 平均 0.194・回収割れの決着を含む 33R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 150R、NO_PRE_RACE_ODDS_TRIFECTA 112R、NO_PRE_RACE_ODDS_TRIO 53R）
- PAPER 実着順の組の行き先（B1・証拠のみ、187R×3券種）：購入 61／予算で削除 0／予想で除外 169／未生成・券種なし 331／役割馬の行き先 {'PURCHASED': 561}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、185R×3券種）：購入 205／予算で削除 39／予想で除外 160／未生成・券種なし 151／役割馬の行き先 {'PURCHASED': 1427, 'BUDGET_COMPRESSED': 513}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 68R／W外 119R、2着が P2 役割 23R）：STATIC 23/68（平均3.4位）／STYLE_COND 24/68（平均3.46位） 救済1・喪失0／MARKET_COND 15/65（平均3.15位） 救済6・喪失14
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 115R／W外 70R、2着が P2 役割 95R）：STATIC 101/115（平均3.08位）／STYLE_COND 103/115（平均2.97位） 救済2・喪失0／MARKET_COND 103/109（平均3.06位） 救済10・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 81 | 320,060 | RECURRING |
| P1:ROLE_W_MISS | P1 | 72 | 386,340 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 20 | 116,470 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 187 | 753,460 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 9 | 29,920 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 529／PAPER PFS 59.5%／正式推薦 PFS 73.6%
- 第一失敗：{'NONE': 62, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 154, 'PREDICTION_ROLE_W': 190, 'PREDICTION_ROLE_P2': 86, 'EXACT_ORIENTATION': 4}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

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
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 11,400円（5.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）70R・着順まで的中 2R／的中 107R のうち的中赤字 55R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 51.1%（同じ292Rの実績 58.9%）／券種別 EXACTA 87点 PFS 28.5%／TRIFECTA 152点 PFS 10.5%／TRIO 1508点 PFS 57.5%／WIDE 515点 PFS 82.8%／WIN 15点 PFS 34.0%／荒れ度（発走前・1番人気オッズ）MID 143R PFS 61.6% 的中赤字 20/48／OPEN 15R PFS 100.0% 的中赤字 1/5／SOLID 131R PFS 49.2% 的中赤字 33/52／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 289R：実績 57.6% − ミラー 54.9% = Δ 2.7pt（95%区間 -17.1〜21.5、最高1R除き -0.9pt）／市場ミラー対象外 3/292R（2026-11-25:SON_01 NOT_RECORDED、2026-11-26:SON_01 NOT_RECORDED、2026-11-27:SON_01 NOT_RECORDED）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（20.0%）／保護層の資金比率 0.0（292R）／組だけ的中（三連単は外れ）80R・着順まで的中 68R／的中 167R のうち的中赤字 130R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 56.1%（同じ292Rの実績 58.7%）／券種別 EXACTA 4782点 PFS 55.6%／TRIFECTA 9677点 PFS 60.5%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 143R PFS 64.8% 的中赤字 57/78／OPEN 15R PFS 68.7% 的中赤字 4/7／SOLID 131R PFS 51.7% 的中赤字 66/79／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 289R：実績 59.1% − ミラー 64.0% = Δ -5.0pt（95%区間 -29.7〜22.3、最高1R除き -11.9pt）／市場ミラー対象外 3/292R（2026-11-25:SON_01 NOT_RECORDED、2026-11-26:SON_01 NOT_RECORDED、2026-11-27:SON_01 NOT_RECORDED）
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

- 反省済みRace 1201／PAPER PFS 69.8%／正式推薦 PFS 65.4%
- 第一失敗：{'PREDICTION_ROLE_P2': 153, 'NONE': 162, 'PREDICTION_ROLE_W': 476, 'CAPITAL_EFFICIENCY': 394, 'TICKET_SELECTION': 11, 'WINNER_NOT_DISCOVERED': 2, 'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：28R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 107 | 102.6 | 60.1 | {'CAPITAL_EFFICIENCY': 45, 'PREDICTION_ROLE_W': 34, 'PREDICTION_ROLE_P2': 12, 'NONE': 16} |
| KOC | 98 | 51.8 | 62.9 | {'NONE': 17, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_W': 48, 'PREDICTION_ROLE_P2': 8, 'W_WIDTH_OR_ROLE': 1} |
| KSM | 125 | 40.9 | 49.3 | {'CAPITAL_EFFICIENCY': 56, 'PREDICTION_ROLE_P2': 12, 'PREDICTION_ROLE_W': 42, 'NONE': 11, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 168 | 69.3 | 84.4 | {'CAPITAL_EFFICIENCY': 52, 'PREDICTION_ROLE_W': 60, 'PREDICTION_ROLE_P2': 25, 'NONE': 31} |
| NGY | 120 | 33.7 | 43.2 | {'PREDICTION_ROLE_W': 53, 'CAPITAL_EFFICIENCY': 41, 'PREDICTION_ROLE_P2': 15, 'NONE': 10, 'TICKET_SELECTION': 1} |
| OHI | 116 | 165.8 | 84.7 | {'PREDICTION_ROLE_W': 47, 'NONE': 20, 'CAPITAL_EFFICIENCY': 35, 'PREDICTION_ROLE_P2': 12, 'TICKET_SELECTION': 1, 'WINNER_NOT_DISCOVERED': 1} |
| SAG | 107 | 36.3 | 86.0 | {'NONE': 17, 'PREDICTION_ROLE_W': 41, 'PREDICTION_ROLE_P2': 21, 'CAPITAL_EFFICIENCY': 28} |
| SON | 180 | 59.4 | 72.7 | {'PREDICTION_ROLE_W': 77, 'PREDICTION_ROLE_P2': 18, 'CAPITAL_EFFICIENCY': 63, 'NONE': 19, 'TICKET_SELECTION': 2, 'W_WIDTH_OR_ROLE': 1} |
| URW | 60 | 31.1 | 21.6 | {'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 26, 'NONE': 2, 'PREDICTION_ROLE_P2': 12, 'TICKET_SELECTION': 2} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 1201 | 33.5% | 61.7% | 33.5% | 18.2% | 15.2% | 10.2% | 24.5% | 1.54 |
| 正式推薦 | 1195 | 32.3% | 60.2% | 60.2% | 79.4% | 100.0% | 65.9% | 29.3% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.5%（無作為9.9%、差+23.6）／P2 平均1.0頭 的中18.2%（無作為9.9%、差+8.4）／P3 平均1.0頭 的中15.2%（無作為9.9%、差+5.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.2%（無作為29.6%、差+30.6）／P2 平均5.99頭 的中79.4%（無作為59.1%、差+20.4）／P3 平均10.49頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.15/40（選択性補正込み）・能力順位 13.91/20（1201R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.07/40（選択性補正込み）・能力順位 13.82/20（1195R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 68,100円（7.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）265R・着順まで的中 34R／的中 464R のうち的中赤字 282R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 47.8%（同じ1201Rの実績 69.4%）／券種別 EXACTA 526点 PFS 69.1%（返還 100円・1R、返還後の有効投資 52,500円で PFS 69.2%）／TRIFECTA 912点 PFS 59.9%／TRIO 6203点 PFS 72.0%（返還 4,400円・16R、返還後の有効投資 615,900円で PFS 72.5%）／WIDE 1985点 PFS 65.3%（返還 1,200円・8R、返還後の有効投資 197,300円で PFS 65.7%）／WIN 92点 PFS 78.7%／荒れ度（発走前・1番人気オッズ）MID 556R PFS 57.9% 的中赤字 80/158／OPEN 63R PFS 258.5% 的中赤字 3/15／SOLID 538R PFS 64.0% 的中赤字 185/272／UNKNOWN 44R PFS 40.2% 的中赤字 14/19／市場ミラーとの差 1151R：実績 70.3% − ミラー 64.5% = Δ 5.7pt（95%区間 -16.1〜34.2、最高1R除き -4.4pt）／市場ミラー対象外 50/1201R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）625R：COMPUTED 7R・PARTIAL 597R・UNKNOWN 21R、Q_min 平均 0.0・回収割れの決着を含む 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 99R、NO_PRE_RACE_ODDS_TRIFECTA 54R、NO_PRE_RACE_ODDS_TRIO 569R、NO_PRE_RACE_ODDS_WIDE 519R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 257,500円（4.4%）／保護層の資金比率 0.0（1195R）／組だけ的中（三連単は外れ）202R・着順まで的中 326R／的中 622R のうち的中赤字 452R／損益分岐の倍率 平均 48.7倍／同じ点数を無作為に選んだ場合の期待PFS 48.4%（同じ1195Rの実績 65.1%）／券種別 EXACTA 18043点 PFS 74.0%（返還 4,900円・11R、返還後の有効投資 1,799,400円で PFS 74.2%）／TRIFECTA 39091点 PFS 60.5%（返還 16,000円・10R、返還後の有効投資 3,893,100円で PFS 60.8%）／TRIO 1352点 PFS 80.3%（返還 1,800円・4R、返還後の有効投資 133,400円で PFS 81.4%）／荒れ度（発走前・1番人気オッズ）MID 553R PFS 54.6% 的中赤字 184/251／OPEN 63R PFS 103.5% 的中赤字 12/20／SOLID 538R PFS 75.7% 的中赤字 241/332／UNKNOWN 41R PFS 31.3% 的中赤字 15/19／市場ミラーとの差 1147R：実績 66.5% − ミラー 57.5% = Δ 9.1pt（95%区間 -6.3〜25.6、最高1R除き 5.0pt）／市場ミラー対象外 48/1195R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）619R：COMPUTED 35R・PARTIAL 457R・UNKNOWN 127R、Q_min 平均 0.194・回収割れの決着を含む 33R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 584R、NO_PRE_RACE_ODDS_TRIFECTA 546R、NO_PRE_RACE_ODDS_TRIO 116R）
- PAPER 実着順の組の行き先（B1・証拠のみ、1201R×3券種）：購入 398／予算で削除 0／予想で除外 1123／未生成・券種なし 2082／役割馬の行き先 {'PURCHASED': 3603}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、1195R×3券種）：購入 982／予算で削除 334／予想で除外 1187／未生成・券種なし 1082／役割馬の行き先 {'BUDGET_COMPRESSED': 4142, 'PURCHASED': 8389}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 402R／W外 799R、2着が P2 役割 114R）：STATIC 114/402（平均3.47位）／STYLE_COND 109/402（平均3.48位） 救済10・喪失15／MARKET_COND 121/389（平均2.99位） 救済71・喪失61
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 719R／W外 476R、2着が P2 役割 566R）：STATIC 616/719（平均3.45位）／STYLE_COND 617/719（平均3.42位） 救済8・喪失7／MARKET_COND 622/693（平均3.02位） 救済68・喪失40

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 481 | 2,138,900 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 452 | 1,475,990 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 154 | 757,830 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 14 | 37,480 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 1201 | 4,184,990 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 27 | 89,520 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
