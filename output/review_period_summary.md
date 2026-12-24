# 地方版 週次 2026-W51（自動・推薦試算・実購入なし）

- 反省済みRace 256／PAPER PFS 81.1%／正式推薦 PFS 52.1%
- 第一失敗：{'PREDICTION_ROLE_W': 102, 'CAPITAL_EFFICIENCY': 87, 'NONE': 32, 'PREDICTION_ROLE_P2': 26, 'TICKET_SELECTION': 6, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 23 | 81.1 | 64.4 | {'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 4, 'NONE': 4, 'CAPITAL_EFFICIENCY': 7} |
| KOC | 23 | 78.8 | 56.1 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 11, 'NONE': 3, 'PREDICTION_ROLE_P2': 1} |
| KSM | 44 | 34.8 | 45.9 | {'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_W': 16, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 48 | 75.8 | 77.4 | {'PREDICTION_ROLE_W': 20, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 15, 'NONE': 7} |
| SAG | 22 | 66.7 | 37.1 | {'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 9, 'NONE': 2} |
| SON | 36 | 69.8 | 33.9 | {'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 17, 'NONE': 3, 'TICKET_SELECTION': 1, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 256 | 35.9% | 61.3% | 35.9% | 18.4% | 15.2% | 11.7% | 23.4% | 1.52 |
| 正式推薦 | 252 | 33.3% | 59.5% | 59.5% | 81.3% | 100.0% | 60.3% | 23.8% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.9%（無作為10.3%、差+25.7）／P2 平均1.0頭 的中18.4%（無作為10.3%、差+8.1）／P3 平均1.0頭 的中15.2%（無作為10.3%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.5%（無作為30.8%、差+28.7）／P2 平均6.0頭 的中81.3%（無作為61.5%、差+19.8）／P3 平均10.09頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.19/40（選択性補正込み）・能力順位 13.74/20（256R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.7/40（選択性補正込み）・能力順位 13.65/20（252R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 14,800円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）53R・着順まで的中 7R／的中 105R のうち的中赤字 63R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 40.4%（同じ256Rの実績 80.8%）／券種別 EXACTA 129点 PFS 80.2%／TRIFECTA 200点 PFS 80.0%／TRIO 1316点 PFS 80.2%（返還 600円・2R、返還後の有効投資 131,000円で PFS 80.6%）／WIDE 407点 PFS 82.9%／WIN 27点 PFS 88.9%／荒れ度（発走前・1番人気オッズ）MID 110R PFS 85.0% 的中赤字 15/31／OPEN 19R PFS 99.4% 的中赤字 1/7／SOLID 112R PFS 75.9% 的中赤字 42/59／UNKNOWN 15R PFS 74.8% 的中赤字 5/8／市場ミラーとの差 240R：実績 80.9% − ミラー 61.8% = Δ 19.1pt（95%区間 -17.2〜63.7、最高1R除き 3.4pt）／市場ミラー対象外 16/256R（2026-12-14:MIZ_01 NOT_RECORDED、2026-12-14:MIZ_02 NOT_RECORDED、2026-12-15:MIZ_01 NOT_RECORDED、2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY、2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）136R：PARTIAL 132R・UNKNOWN 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 32R、NO_PRE_RACE_ODDS_TRIFECTA 17R、NO_PRE_RACE_ODDS_TRIO 136R、NO_PRE_RACE_ODDS_WIDE 104R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（252R）／組だけ的中（三連単は外れ）25R・着順まで的中 60R／的中 121R のうち的中赤字 89R／損益分岐の倍率 平均 40.9倍／同じ点数を無作為に選んだ場合の期待PFS 38.3%（同じ252Rの実績 51.9%）／券種別 EXACTA 3396点 PFS 57.6%（返還 800円・2R、返還後の有効投資 338,800円で PFS 57.7%）／TRIFECTA 6942点 PFS 49.2%（返還 2,400円・2R、返還後の有効投資 691,800円で PFS 49.3%）／荒れ度（発走前・1番人気オッズ）MID 108R PFS 50.3% 的中赤字 31/45／OPEN 19R PFS 16.4% 的中赤字 3/4／SOLID 112R PFS 67.0% 的中赤字 49/66／UNKNOWN 13R PFS 11.0% 的中赤字 6/6／市場ミラーとの差 238R：実績 54.7% − ミラー 74.2% = Δ -19.5pt（95%区間 -51.4〜8.0、最高1R除き -23.7pt）／市場ミラー対象外 14/252R（2026-12-14:MIZ_01 NOT_RECORDED、2026-12-14:MIZ_02 NOT_RECORDED、2026-12-15:MIZ_01 NOT_RECORDED、2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）132R：PARTIAL 129R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 132R、NO_PRE_RACE_ODDS_TRIFECTA 132R）
- PAPER 実着順の組の行き先（B1・証拠のみ、256R×3券種）：購入 82／予算で削除 0／予想で除外 251／未生成・券種なし 435／役割馬の行き先 {'PURCHASED': 768}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、252R×3券種）：購入 179／予算で削除 78／予想で除外 254／未生成・券種なし 245／役割馬の行き先 {'PURCHASED': 1645, 'BUDGET_COMPRESSED': 898}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 92R／W外 164R、2着が P2 役割 22R）：STATIC 22/92（平均3.38位）／STYLE_COND 18/92（平均3.5位） 救済1・喪失5／MARKET_COND 28/86（平均2.86位） 救済17・喪失8
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 150R／W外 102R、2着が P2 役割 124R）：STATIC 134/150（平均3.25位）／STYLE_COND 133/150（平均3.25位） 救済1・喪失2／MARKET_COND 132/143（平均2.85位） 救済13・喪失9

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 105 | 418,860 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 89 | 222,340 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 27 | 96,460 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 6 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 256 | 751,940 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 15,800 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 週次 2026-W52（自動・推薦試算・実購入なし）

- 反省済みRace 172／PAPER PFS 59.2%／正式推薦 PFS 38.2%
- 第一失敗：{'PREDICTION_ROLE_W': 70, 'NONE': 14, 'CAPITAL_EFFICIENCY': 58, 'PREDICTION_ROLE_P2': 27, 'TICKET_SELECTION': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：4R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 24 | 151.2 | 58.4 | {'PREDICTION_ROLE_W': 8, 'NONE': 3, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 4} |
| MIZ | 12 | 12.8 | 13.2 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| NGY | 41 | 27.9 | 29.4 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_P2': 6, 'NONE': 1} |
| OHI | 3 | 30.0 | 115.8 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'TICKET_SELECTION': 1} |
| SAG | 12 | 40.9 | 98.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 3} |
| SON | 35 | 78.0 | 30.5 | {'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_P2': 3, 'NONE': 5, 'TICKET_SELECTION': 1} |
| URW | 45 | 37.9 | 25.3 | {'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 18, 'NONE': 2, 'PREDICTION_ROLE_P2': 10, 'TICKET_SELECTION': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 172 | 32.0% | 62.2% | 32.0% | 20.3% | 14.5% | 11.0% | 26.7% | 1.57 |
| 正式推薦 | 172 | 29.1% | 59.3% | 59.3% | 77.3% | 100.0% | 61.0% | 23.3% | 1.53 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.0%（無作為9.6%、差+22.4）／P2 平均1.0頭 的中20.3%（無作為9.6%、差+10.8）／P3 平均1.0頭 的中14.5%（無作為9.6%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.3%（無作為28.7%、差+30.6）／P2 平均6.0頭 的中77.3%（無作為57.4%、差+19.9）／P3 平均10.65頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.28/40（選択性補正込み）・能力順位 14.17/20（172R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.22/40（選択性補正込み）・能力順位 13.94/20（172R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（6.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）41R・着順まで的中 6R／的中 68R のうち的中赤字 42R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 49.6%（同じ172Rの実績 58.0%）／券種別 EXACTA 76点 PFS 81.6%（返還 100円・1R、返還後の有効投資 7,500円で PFS 82.7%）／TRIFECTA 128点 PFS 83.8%／TRIO 899点 PFS 52.4%（返還 2,300円・7R、返還後の有効投資 87,600円で PFS 53.8%）／WIDE 284点 PFS 56.2%（返還 600円・4R、返還後の有効投資 27,800円で PFS 57.4%）／WIN 14点 PFS 86.4%／荒れ度（発走前・1番人気オッズ）MID 77R PFS 28.9% 的中赤字 14/23／OPEN 9R PFS 43.3% 的中赤字 0/1／SOLID 82R PFS 86.3% 的中赤字 26/42／UNKNOWN 4R PFS 16.8% 的中赤字 2/2／市場ミラーとの差 168R：実績 58.8% − ミラー 53.4% = Δ 5.4pt（95%区間 -26.5〜42.3、最高1R除き -5.6pt）／市場ミラー対象外 4/172R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY、2026-12-23:SON_01 NO_PREPOST_POPULARITY、2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）172R：PARTIAL 166R・UNKNOWN 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 30R、NO_PRE_RACE_ODDS_TRIFECTA 16R、NO_PRE_RACE_ODDS_TRIO 172R、NO_PRE_RACE_ODDS_WIDE 142R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 48,000円（6.0%）／保護層の資金比率 0.0（172R）／組だけ的中（三連単は外れ）32R・着順まで的中 34R／的中 76R のうち的中赤字 62R／損益分岐の倍率 平均 46.0倍／同じ点数を無作為に選んだ場合の期待PFS 48.5%（同じ172Rの実績 37.6%）／券種別 EXACTA 2405点 PFS 48.0%（返還 3,100円・7R、返還後の有効投資 237,400円で PFS 48.6%）／TRIFECTA 5329点 PFS 30.7%（返還 9,100円・6R、返還後の有効投資 523,800円で PFS 31.3%）／TRIO 306点 PFS 75.4%（返還 1,200円・2R、返還後の有効投資 29,400円で PFS 78.5%）／荒れ度（発走前・1番人気オッズ）MID 77R PFS 22.3% 的中赤字 20/25／OPEN 9R PFS 14.4% 的中赤字 3/3／SOLID 82R PFS 55.1% 的中赤字 37/46／UNKNOWN 4R PFS 13.4% 的中赤字 2/2／市場ミラーとの差 168R：実績 38.2% − ミラー 40.8% = Δ -2.6pt（95%区間 -25.3〜20.7、最高1R除き -8.9pt）／市場ミラー対象外 4/172R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY、2026-12-23:SON_01 NO_PREPOST_POPULARITY、2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）172R：PARTIAL 143R・UNKNOWN 29R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 172R、NO_PRE_RACE_ODDS_TRIFECTA 172R、NO_PRE_RACE_ODDS_TRIO 27R）
- PAPER 実着順の組の行き先（B1・証拠のみ、172R×3券種）：購入 65／予算で削除 0／予想で除外 153／未生成・券種なし 298／役割馬の行き先 {'PURCHASED': 516}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、172R×3券種）：購入 120／予算で削除 53／予想で除外 191／未生成・券種なし 152／役割馬の行き先 {'PURCHASED': 1183, 'BUDGET_COMPRESSED': 648}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 55R／W外 117R、2着が P2 役割 16R）：STATIC 16/55（平均3.78位）／STYLE_COND 13/55（平均3.69位） 救済2・喪失5／MARKET_COND 18/54（平均3.33位） 救済9・喪失7
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 102R／W外 70R、2着が P2 役割 75R）：STATIC 84/102（平均3.71位）／STYLE_COND 84/102（平均3.67位） 救済1・喪失1／MARKET_COND 83/100（平均3.12位） 救済10・喪失9

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 70 | 327,390 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 62 | 185,950 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 27 | 121,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 172 | 626,650 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 4 | 11,790 | RECURRING |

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

- 反省済みRace 884／PAPER PFS 64.2%／正式推薦 PFS 62.9%
- 第一失敗：{'PREDICTION_ROLE_P2': 113, 'NONE': 118, 'PREDICTION_ROLE_W': 344, 'CAPITAL_EFFICIENCY': 296, 'TICKET_SELECTION': 10, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：4R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 90 | 95.6 | 53.2 | {'CAPITAL_EFFICIENCY': 41, 'PREDICTION_ROLE_W': 27, 'PREDICTION_ROLE_P2': 9, 'NONE': 13} |
| KOC | 62 | 54.6 | 87.4 | {'NONE': 13, 'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_W': 29, 'PREDICTION_ROLE_P2': 5} |
| KSM | 80 | 47.3 | 59.4 | {'CAPITAL_EFFICIENCY': 34, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 26, 'NONE': 8, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 108 | 73.0 | 81.6 | {'CAPITAL_EFFICIENCY': 37, 'PREDICTION_ROLE_W': 42, 'PREDICTION_ROLE_P2': 15, 'NONE': 14} |
| NGY | 101 | 31.8 | 42.0 | {'PREDICTION_ROLE_W': 43, 'CAPITAL_EFFICIENCY': 35, 'PREDICTION_ROLE_P2': 13, 'NONE': 9, 'TICKET_SELECTION': 1} |
| OHI | 51 | 65.8 | 68.9 | {'PREDICTION_ROLE_W': 19, 'NONE': 7, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5, 'TICKET_SELECTION': 1} |
| SAG | 84 | 40.3 | 57.5 | {'NONE': 15, 'PREDICTION_ROLE_W': 29, 'PREDICTION_ROLE_P2': 15, 'CAPITAL_EFFICIENCY': 25} |
| SON | 143 | 65.9 | 85.5 | {'PREDICTION_ROLE_W': 63, 'PREDICTION_ROLE_P2': 15, 'CAPITAL_EFFICIENCY': 44, 'NONE': 18, 'TICKET_SELECTION': 2, 'W_WIDTH_OR_ROLE': 1} |
| URW | 45 | 37.9 | 25.3 | {'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 18, 'NONE': 2, 'PREDICTION_ROLE_P2': 10, 'TICKET_SELECTION': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 884 | 33.9% | 62.1% | 33.9% | 18.6% | 15.0% | 11.0% | 25.7% | 1.55 |
| 正式推薦 | 880 | 32.4% | 60.9% | 60.9% | 79.7% | 100.0% | 66.1% | 27.7% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.9%（無作為9.9%、差+24.1）／P2 平均1.0頭 的中18.6%（無作為9.9%、差+8.7）／P3 平均1.0頭 的中15.0%（無作為9.9%、差+5.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.9%（無作為29.6%、差+31.3）／P2 平均5.99頭 的中79.7%（無作為59.0%、差+20.6）／P3 平均10.47頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.22/40（選択性補正込み）・能力順位 13.97/20（884R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.14/40（選択性補正込み）・能力順位 13.83/20（880R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 53,700円（7.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）203R・着順まで的中 26R／的中 357R のうち的中赤字 221R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 46.8%（同じ884Rの実績 63.7%）／券種別 EXACTA 414点 PFS 74.4%（返還 100円・1R、返還後の有効投資 41,300円で PFS 74.6%）／TRIFECTA 720点 PFS 62.7%／TRIO 4568点 PFS 63.0%（返還 3,500円・11R、返還後の有効投資 453,300円で PFS 63.5%）／WIDE 1440点 PFS 62.4%（返還 800円・5R、返還後の有効投資 143,200円で PFS 62.8%）／WIN 72点 PFS 81.7%／荒れ度（発走前・1番人気オッズ）MID 408R PFS 61.7% 的中赤字 59/118／OPEN 44R PFS 77.9% 的中赤字 2/13／SOLID 401R PFS 66.4% 的中赤字 148/211／UNKNOWN 31R PFS 44.8% 的中赤字 12/15／市場ミラーとの差 849R：実績 64.2% − ミラー 62.3% = Δ 1.9pt（95%区間 -15.3〜20.4、最高1R除き -2.5pt）／市場ミラー対象外 35/884R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）308R：PARTIAL 298R・UNKNOWN 10R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 62R、NO_PRE_RACE_ODDS_TRIFECTA 33R、NO_PRE_RACE_ODDS_TRIO 308R、NO_PRE_RACE_ODDS_WIDE 246R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 48,000円（1.2%）／保護層の資金比率 0.0（880R）／組だけ的中（三連単は外れ）134R・着順まで的中 238R／的中 456R のうち的中赤字 332R／損益分岐の倍率 平均 47.0倍／同じ点数を無作為に選んだ場合の期待PFS 48.6%（同じ880Rの実績 62.5%）／券種別 EXACTA 13012点 PFS 69.9%（返還 3,900円・9R、返還後の有効投資 1,297,300円で PFS 70.1%）／TRIFECTA 28248点 PFS 59.0%（返還 11,500円・8R、返還後の有効投資 2,813,300円で PFS 59.2%）／TRIO 306点 PFS 75.4%（返還 1,200円・2R、返還後の有効投資 29,400円で PFS 78.5%）／荒れ度（発走前・1番人気オッズ）MID 406R PFS 50.2% 的中赤字 130/181／OPEN 44R PFS 141.9% 的中赤字 11/16／SOLID 401R PFS 71.7% 的中赤字 180/247／UNKNOWN 29R PFS 16.2% 的中赤字 11/12／市場ミラーとの差 846R：実績 64.4% − ミラー 58.9% = Δ 5.5pt（95%区間 -10.7〜22.9、最高1R除き 0.9pt）／市場ミラー対象外 34/880R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）304R：PARTIAL 272R・UNKNOWN 32R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 304R、NO_PRE_RACE_ODDS_TRIFECTA 304R、NO_PRE_RACE_ODDS_TRIO 27R）
- PAPER 実着順の組の行き先（B1・証拠のみ、884R×3券種）：購入 308／予算で削除 0／予想で除外 828／未生成・券種なし 1516／役割馬の行き先 {'PURCHASED': 2652}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、880R×3券種）：購入 694／予算で削除 255／予想で除外 865／未生成・券種なし 826／役割馬の行き先 {'BUDGET_COMPRESSED': 3136, 'PURCHASED': 6078}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 300R／W外 584R、2着が P2 役割 81R）：STATIC 81/300（平均3.42位）／STYLE_COND 76/300（平均3.43位） 救済9・喪失14／MARKET_COND 96/290（平均2.95位） 救済58・喪失40
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 536R／W外 344R、2着が P2 役割 423R）：STATIC 464/536（平均3.45位）／STYLE_COND 463/536（平均3.43位） 救済5・喪失6／MARKET_COND 464/518（平均2.96位） 救済47・喪失33

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 347 | 1,491,610 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 332 | 1,049,300 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 114 | 539,360 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 10 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 884 | 2,978,300 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 16 | 59,600 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
