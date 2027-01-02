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

- 反省済みRace 255／PAPER PFS 95.6%／正式推薦 PFS 60.1%
- 第一失敗：{'PREDICTION_ROLE_P2': 25, 'PREDICTION_ROLE_W': 97, 'CAPITAL_EFFICIENCY': 90, 'NONE': 37, 'W_WIDTH_OR_ROLE': 1, 'TICKET_SELECTION': 4, 'WINNER_NOT_DISCOVERED': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：24R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 23 | 49.0 | 73.1 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 5, 'NONE': 4} |
| KOC | 36 | 47.6 | 28.7 | {'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_P2': 5, 'W_WIDTH_OR_ROLE': 1, 'NONE': 4} |
| KSM | 45 | 29.5 | 35.1 | {'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 22, 'NONE': 3, 'PREDICTION_ROLE_P2': 4} |
| MIZ | 36 | 89.5 | 124.4 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 9, 'NONE': 15, 'PREDICTION_ROLE_P2': 4} |
| NGY | 21 | 32.1 | 41.1 | {'TICKET_SELECTION': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 8, 'NONE': 1} |
| OHI | 46 | 336.2 | 90.4 | {'NONE': 9, 'PREDICTION_ROLE_W': 19, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_P2': 6, 'WINNER_NOT_DISCOVERED': 1} |
| SON | 48 | 28.0 | 32.5 | {'PREDICTION_ROLE_W': 18, 'CAPITAL_EFFICIENCY': 26, 'NONE': 1, 'PREDICTION_ROLE_P2': 3} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 255 | 32.9% | 62.4% | 32.9% | 18.8% | 18.0% | 7.5% | 23.5% | 1.54 |
| 正式推薦 | 253 | 30.4% | 61.7% | 61.7% | 81.4% | 100.0% | 73.9% | 37.2% | 1.64 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.9%（無作為9.7%、差+23.2）／P2 平均1.0頭 的中18.8%（無作為9.7%、差+9.1）／P3 平均1.0頭 的中18.0%（無作為9.7%、差+8.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.7%（無作為29.2%、差+32.4）／P2 平均6.0頭 的中81.4%（無作為58.4%、差+23.0）／P3 平均10.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.41/40（選択性補正込み）・能力順位 13.89/20（255R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.45/40（選択性補正込み）・能力順位 14.07/20（253R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 11,400円（5.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）57R・着順まで的中 6R／的中 89R のうち的中赤字 47R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 53.7%（同じ255Rの実績 95.5%）／券種別 EXACTA 89点 PFS 37.3%／TRIFECTA 152点 PFS 53.6%／TRIO 1323点 PFS 108.8%（返還 200円・2R、返還後の有効投資 132,100円で PFS 108.9%）／WIDE 439点 PFS 82.8%／WIN 16点 PFS 66.9%／荒れ度（発走前・1番人気オッズ）MID 129R PFS 41.2% 的中赤字 17/36／OPEN 12R PFS 1077.2% 的中赤字 1/2／SOLID 102R PFS 64.0% 的中赤字 26/47／UNKNOWN 12R PFS 18.3% 的中赤字 3/4／市場ミラーとの差 241R：実績 98.5% − ミラー 73.6% = Δ 24.9pt（95%区間 -46.9〜148.1、最高1R除き -24.3pt）／市場ミラー対象外 14/255R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:OHI_12 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY、2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）255R：COMPUTED 12R・PARTIAL 235R・UNKNOWN 8R、Q_min 平均 0.0・回収割れの決着を含む 12R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 23R、NO_PRE_RACE_ODDS_TRIFECTA 13R、NO_PRE_RACE_ODDS_TRIO 154R、NO_PRE_RACE_ODDS_WIDE 220R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 164,500円（10.8%）／保護層の資金比率 0.0（253R）／組だけ的中（三連単は外れ）54R・着順まで的中 87R／的中 151R のうち的中赤字 111R／損益分岐の倍率 平均 59.9倍／同じ点数を無作為に選んだ場合の期待PFS 47.8%（同じ253Rの実績 60.1%）／券種別 EXACTA 4402点 PFS 70.1%（返還 300円・1R、返還後の有効投資 439,900円で PFS 70.1%）／TRIFECTA 10076点 PFS 55.3%（返還 900円・1R、返還後の有効投資 1,006,700円で PFS 55.4%）／TRIO 702点 PFS 65.6%（返還 500円・1R、返還後の有効投資 69,700円で PFS 66.1%）／荒れ度（発走前・1番人気オッズ）MID 128R PFS 47.6% 的中赤字 54/69／OPEN 12R PFS 29.7% 的中赤字 3/5／SOLID 102R PFS 79.5% 的中赤字 51/71／UNKNOWN 11R PFS 59.7% 的中赤字 3/6／市場ミラーとの差 240R：実績 59.7% − ミラー 48.8% = Δ 10.9pt（95%区間 -11.2〜35.0、最高1R除き 4.7pt）／市場ミラー対象外 13/253R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY、2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）253R：COMPUTED 77R・PARTIAL 106R・UNKNOWN 70R、Q_min 平均 0.089・回収割れの決着を含む 75R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 176R、NO_PRE_RACE_ODDS_TRIFECTA 129R、NO_PRE_RACE_ODDS_TRIO 53R）
- PAPER 実着順の組の行き先（B1・証拠のみ、255R×3券種）：購入 76／予算で削除 0／予想で除外 233／未生成・券種なし 456／役割馬の行き先 {'PURCHASED': 765}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、253R×3券種）：購入 263／予算で削除 64／予想で除外 216／未生成・券種なし 216／役割馬の行き先 {'PURCHASED': 1985, 'BUDGET_COMPRESSED': 715}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 84R／W外 171R、2着が P2 役割 28R）：STATIC 28/84（平均3.35位）／STYLE_COND 28/84（平均3.45位） 救済1・喪失1／MARKET_COND 18/80（平均3.23位） 救済8・喪失17
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 156R／W外 97R、2着が P2 役割 131R）：STATIC 140/156（平均2.97位）／STYLE_COND 142/156（平均2.94位） 救済2・喪失0／MARKET_COND 140/149（平均3.11位） 救済12・喪失5

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 111 | 431,120 | RECURRING |
| P1:ROLE_W_MISS | P1 | 99 | 532,920 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 25 | 146,040 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 255 | 1,044,520 | RECURRING |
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

- 反省済みRace 68／PAPER PFS 36.2%／正式推薦 PFS 49.6%
- 第一失敗：{'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 27, 'CAPITAL_EFFICIENCY': 25, 'NONE': 7, 'TICKET_SELECTION': 4}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：6R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 23 | 49.0 | 73.1 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 5, 'NONE': 4} |
| KOC | 12 | 31.5 | 44.6 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 5, 'NONE': 2} |
| NGY | 21 | 32.1 | 41.1 | {'TICKET_SELECTION': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 8, 'NONE': 1} |
| SON | 12 | 19.9 | 24.2 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 68 | 23.5% | 60.3% | 23.5% | 14.7% | 16.2% | 2.9% | 22.1% | 1.49 |
| 正式推薦 | 68 | 26.5% | 60.3% | 60.3% | 79.4% | 100.0% | 76.5% | 29.4% | 1.53 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中23.5%（無作為9.1%、差+14.4）／P2 平均1.0頭 的中14.7%（無作為9.1%、差+5.6）／P3 平均1.0頭 的中16.2%（無作為9.1%、差+7.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.3%（無作為27.3%、差+33.0）／P2 平均6.0頭 的中79.4%（無作為54.7%、差+24.7）／P3 平均11.18頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.6/40（選択性補正込み）・能力順位 13.92/20（68R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.66/40（選択性補正込み）・能力順位 13.99/20（68R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（4.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）15R・着順まで的中 0R／的中 20R のうち的中赤字 9R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 100.4%（同じ68Rの実績 36.2%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 360点 PFS 37.9%／WIDE 122点 PFS 45.0%／WIN 3点 PFS 90.0%／荒れ度（発走前・1番人気オッズ）MID 40R PFS 39.4% 的中赤字 3/10／OPEN 3R PFS 19.0% 的中赤字 1/1／SOLID 24R PFS 33.5% 的中赤字 4/8／UNKNOWN 1R PFS 35.7% 的中赤字 1/1／市場ミラーとの差 67R：実績 36.2% − ミラー 52.9% = Δ -16.6pt（95%区間 -50.9〜15.8、最高1R除き -22.6pt）／市場ミラー対象外 1/68R（2027-01-02:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）68R：COMPUTED 5R・PARTIAL 62R・UNKNOWN 1R、Q_min 平均 0.0・回収割れの決着を含む 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 23R、NO_PRE_RACE_ODDS_WIDE 61R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（68R）／組だけ的中（三連単は外れ）13R・着順まで的中 20R／的中 38R のうち的中赤字 30R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 77.5%（同じ68Rの実績 49.6%）／券種別 EXACTA 1175点 PFS 61.6%／TRIFECTA 2873点 PFS 45.2%／TRIO 32点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 40R PFS 62.8% 的中赤字 15/21／OPEN 3R PFS 16.3% 的中赤字 2/2／SOLID 24R PFS 33.2% 的中赤字 12/14／UNKNOWN 1R PFS 9.8% 的中赤字 1/1／市場ミラーとの差 67R：実績 50.1% − ミラー 48.1% = Δ 2.0pt（95%区間 -37.7〜47.3、最高1R除き -12.2pt）／市場ミラー対象外 1/68R（2027-01-02:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）68R：COMPUTED 42R・PARTIAL 19R・UNKNOWN 7R、Q_min 平均 0.002・回収割れの決着を含む 42R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 26R、NO_PRE_RACE_ODDS_TRIFECTA 17R）
- PAPER 実着順の組の行き先（B1・証拠のみ、68R×3券種）：購入 15／予算で削除 0／予想で除外 64／未生成・券種なし 125／役割馬の行き先 {'PURCHASED': 204}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、68R×3券種）：購入 58／予算で削除 25／予想で除外 56／未生成・券種なし 65／役割馬の行き先 {'PURCHASED': 558, 'BUDGET_COMPRESSED': 202}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 52R、2着が P2 役割 5R）：STATIC 5/16（平均3.12位）／STYLE_COND 4/16（平均3.44位） 救済0・喪失1／MARKET_COND 3/15（平均3.53位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 41R／W外 27R、2着が P2 役割 36R）：STATIC 39/41（平均2.68位）／STYLE_COND 39/41（平均2.83位） 救済0・喪失0／MARKET_COND 37/40（平均3.25位） 救済2・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 30 | 111,060 | RECURRING |
| P1:ROLE_W_MISS | P1 | 27 | 146,580 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 29,570 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 68 | 291,060 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
