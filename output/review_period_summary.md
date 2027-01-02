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

- 反省済みRace 257／PAPER PFS 94.9%／正式推薦 PFS 63.4%
- 第一失敗：{'PREDICTION_ROLE_P2': 25, 'PREDICTION_ROLE_W': 97, 'CAPITAL_EFFICIENCY': 91, 'NONE': 38, 'W_WIDTH_OR_ROLE': 1, 'TICKET_SELECTION': 4, 'WINNER_NOT_DISCOVERED': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：24R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 24 | 47.4 | 108.9 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 5, 'NONE': 5} |
| KOC | 36 | 47.6 | 28.7 | {'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_P2': 5, 'W_WIDTH_OR_ROLE': 1, 'NONE': 4} |
| KSM | 45 | 29.5 | 35.1 | {'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 22, 'NONE': 3, 'PREDICTION_ROLE_P2': 4} |
| MIZ | 36 | 89.5 | 124.4 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 9, 'NONE': 15, 'PREDICTION_ROLE_P2': 4} |
| NGY | 22 | 30.8 | 40.6 | {'TICKET_SELECTION': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 8, 'NONE': 1} |
| OHI | 46 | 336.2 | 90.4 | {'NONE': 9, 'PREDICTION_ROLE_W': 19, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_P2': 6, 'WINNER_NOT_DISCOVERED': 1} |
| SON | 48 | 28.0 | 32.5 | {'PREDICTION_ROLE_W': 18, 'CAPITAL_EFFICIENCY': 26, 'NONE': 1, 'PREDICTION_ROLE_P2': 3} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 257 | 33.1% | 62.3% | 33.1% | 18.7% | 18.3% | 7.4% | 23.3% | 1.54 |
| 正式推薦 | 255 | 30.6% | 62.0% | 62.0% | 81.6% | 100.0% | 74.1% | 36.9% | 1.63 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.1%（無作為9.7%、差+23.4）／P2 平均1.0頭 的中18.7%（無作為9.7%、差+9.0）／P3 平均1.0頭 的中18.3%（無作為9.7%、差+8.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.0%（無作為29.2%、差+32.8）／P2 平均6.0頭 的中81.6%（無作為58.3%、差+23.2）／P3 平均10.69頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.4/40（選択性補正込み）・能力順位 13.88/20（257R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.49/40（選択性補正込み）・能力順位 14.07/20（255R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 11,400円（5.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）57R・着順まで的中 6R／的中 89R のうち的中赤字 47R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 53.8%（同じ257Rの実績 94.8%）／券種別 EXACTA 89点 PFS 37.3%／TRIFECTA 152点 PFS 53.6%／TRIO 1333点 PFS 107.9%（返還 200円・2R、返還後の有効投資 133,100円で PFS 108.1%）／WIDE 443点 PFS 82.1%／WIN 16点 PFS 66.9%／荒れ度（発走前・1番人気オッズ）MID 131R PFS 40.6% 的中赤字 17/36／OPEN 12R PFS 1077.2% 的中赤字 1/2／SOLID 102R PFS 64.0% 的中赤字 26/47／UNKNOWN 12R PFS 18.3% 的中赤字 3/4／市場ミラーとの差 243R：実績 97.8% − ミラー 73.0% = Δ 24.7pt（95%区間 -43.9〜147.6、最高1R除き -24.1pt）／市場ミラー対象外 14/257R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:OHI_12 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY、2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）257R：COMPUTED 12R・PARTIAL 237R・UNKNOWN 8R、Q_min 平均 0.0・回収割れの決着を含む 12R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 23R、NO_PRE_RACE_ODDS_TRIFECTA 13R、NO_PRE_RACE_ODDS_TRIO 154R、NO_PRE_RACE_ODDS_WIDE 222R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 164,500円（10.8%）／保護層の資金比率 0.0（255R）／組だけ的中（三連単は外れ）54R・着順まで的中 87R／的中 153R のうち的中赤字 112R／損益分岐の倍率 平均 59.9倍／同じ点数を無作為に選んだ場合の期待PFS 48.3%（同じ255Rの実績 63.4%）／券種別 EXACTA 4435点 PFS 82.6%（返還 300円・1R、返還後の有効投資 443,200円で PFS 82.6%）／TRIFECTA 10163点 PFS 54.8%（返還 900円・1R、返還後の有効投資 1,015,400円で PFS 54.9%）／TRIO 702点 PFS 65.6%（返還 500円・1R、返還後の有効投資 69,700円で PFS 66.1%）／荒れ度（発走前・1番人気オッズ）MID 130R PFS 54.2% 的中赤字 55/71／OPEN 12R PFS 29.7% 的中赤字 3/5／SOLID 102R PFS 79.5% 的中赤字 51/71／UNKNOWN 11R PFS 59.7% 的中赤字 3/6／市場ミラーとの差 242R：実績 63.2% − ミラー 48.5% = Δ 14.7pt（95%区間 -7.9〜40.2、最高1R除き 8.6pt）／市場ミラー対象外 13/255R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY、2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）255R：COMPUTED 79R・PARTIAL 106R・UNKNOWN 70R、Q_min 平均 0.087・回収割れの決着を含む 77R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 176R、NO_PRE_RACE_ODDS_TRIFECTA 129R、NO_PRE_RACE_ODDS_TRIO 53R）
- PAPER 実着順の組の行き先（B1・証拠のみ、257R×3券種）：購入 76／予算で削除 0／予想で除外 235／未生成・券種なし 460／役割馬の行き先 {'PURCHASED': 771}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、255R×3券種）：購入 265／予算で削除 66／予想で除外 216／未生成・券種なし 218／役割馬の行き先 {'PURCHASED': 2003, 'BUDGET_COMPRESSED': 722}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 85R／W外 172R、2着が P2 役割 28R）：STATIC 28/85（平均3.36位）／STYLE_COND 28/85（平均3.47位） 救済1・喪失1／MARKET_COND 18/81（平均3.23位） 救済8・喪失17
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 158R／W外 97R、2着が P2 役割 133R）：STATIC 142/158（平均2.99位）／STYLE_COND 144/158（平均2.96位） 救済2・喪失0／MARKET_COND 142/151（平均3.13位） 救済12・喪失5

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 112 | 435,260 | RECURRING |
| P1:ROLE_W_MISS | P1 | 99 | 532,920 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 25 | 146,040 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 257 | 1,048,660 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 9 | 29,920 | RECURRING |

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

# 地方版 月次 2027-01（自動・推薦試算・実購入なし）

- 反省済みRace 70／PAPER PFS 35.3%／正式推薦 PFS 61.9%
- 第一失敗：{'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 27, 'CAPITAL_EFFICIENCY': 26, 'NONE': 8, 'TICKET_SELECTION': 4}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：6R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 24 | 47.4 | 108.9 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 5, 'NONE': 5} |
| KOC | 12 | 31.5 | 44.6 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 5, 'NONE': 2} |
| NGY | 22 | 30.8 | 40.6 | {'TICKET_SELECTION': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 8, 'NONE': 1} |
| SON | 12 | 19.9 | 24.2 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 70 | 24.3% | 60.0% | 24.3% | 14.3% | 17.1% | 2.9% | 21.4% | 1.47 |
| 正式推薦 | 70 | 27.1% | 61.4% | 61.4% | 80.0% | 100.0% | 77.1% | 28.6% | 1.51 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中24.3%（無作為9.1%、差+15.2）／P2 平均1.0頭 的中14.3%（無作為9.1%、差+5.2）／P3 平均1.0頭 的中17.1%（無作為9.1%、差+8.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.4%（無作為27.2%、差+34.2）／P2 平均6.0頭 的中80.0%（無作為54.5%、差+25.5）／P3 平均11.21頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.63/40（選択性補正込み）・能力順位 13.89/20（70R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.8/40（選択性補正込み）・能力順位 13.97/20（70R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（4.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）15R・着順まで的中 0R／的中 20R のうち的中赤字 9R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 99.5%（同じ70Rの実績 35.3%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 370点 PFS 36.8%／WIDE 126点 PFS 43.6%／WIN 3点 PFS 90.0%／荒れ度（発走前・1番人気オッズ）MID 42R PFS 37.6% 的中赤字 3/10／OPEN 3R PFS 19.0% 的中赤字 1/1／SOLID 24R PFS 33.5% 的中赤字 4/8／UNKNOWN 1R PFS 35.7% 的中赤字 1/1／市場ミラーとの差 69R：実績 35.3% − ミラー 51.5% = Δ -16.2pt（95%区間 -49.3〜14.9、最高1R除き -22.0pt）／市場ミラー対象外 1/70R（2027-01-02:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）70R：COMPUTED 5R・PARTIAL 64R・UNKNOWN 1R、Q_min 平均 0.0・回収割れの決着を含む 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 23R、NO_PRE_RACE_ODDS_WIDE 63R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（70R）／組だけ的中（三連単は外れ）13R・着順まで的中 20R／的中 40R のうち的中赤字 31R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 78.5%（同じ70Rの実績 61.9%）／券種別 EXACTA 1208点 PFS 107.7%／TRIFECTA 2960点 PFS 43.9%／TRIO 32点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 42R PFS 82.8% 的中赤字 16/23／OPEN 3R PFS 16.3% 的中赤字 2/2／SOLID 24R PFS 33.2% 的中赤字 12/14／UNKNOWN 1R PFS 9.8% 的中赤字 1/1／市場ミラーとの差 69R：実績 62.6% − ミラー 47.2% = Δ 15.4pt（95%区間 -28.3〜67.7、最高1R除き 1.9pt）／市場ミラー対象外 1/70R（2027-01-02:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）70R：COMPUTED 44R・PARTIAL 19R・UNKNOWN 7R、Q_min 平均 0.002・回収割れの決着を含む 44R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 26R、NO_PRE_RACE_ODDS_TRIFECTA 17R）
- PAPER 実着順の組の行き先（B1・証拠のみ、70R×3券種）：購入 15／予算で削除 0／予想で除外 66／未生成・券種なし 129／役割馬の行き先 {'PURCHASED': 210}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、70R×3券種）：購入 60／予算で削除 27／予想で除外 56／未生成・券種なし 67／役割馬の行き先 {'PURCHASED': 576, 'BUDGET_COMPRESSED': 209}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 53R、2着が P2 役割 5R）：STATIC 5/17（平均3.24位）／STYLE_COND 4/17（平均3.53位） 救済0・喪失1／MARKET_COND 3/16（平均3.56位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 43R／W外 27R、2着が P2 役割 38R）：STATIC 41/43（平均2.74位）／STYLE_COND 41/43（平均2.91位） 救済0・喪失0／MARKET_COND 39/42（平均3.31位） 救済2・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 31 | 115,200 | RECURRING |
| P1:ROLE_W_MISS | P1 | 27 | 146,580 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 29,570 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 70 | 295,200 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
