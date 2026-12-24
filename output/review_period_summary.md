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

- 反省済みRace 189／PAPER PFS 59.4%／正式推薦 PFS 41.0%
- 第一失敗：{'PREDICTION_ROLE_W': 76, 'NONE': 17, 'CAPITAL_EFFICIENCY': 65, 'PREDICTION_ROLE_P2': 28, 'TICKET_SELECTION': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：5R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 24 | 151.2 | 58.4 | {'PREDICTION_ROLE_W': 8, 'NONE': 3, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 4} |
| MIZ | 12 | 12.8 | 13.2 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| NGY | 47 | 40.6 | 39.8 | {'PREDICTION_ROLE_W': 22, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_P2': 6, 'NONE': 2} |
| OHI | 10 | 30.4 | 81.3 | {'PREDICTION_ROLE_W': 3, 'NONE': 3, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 3} |
| SAG | 12 | 40.9 | 98.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 3} |
| SON | 36 | 78.6 | 30.9 | {'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_P2': 3, 'NONE': 5, 'TICKET_SELECTION': 1} |
| URW | 48 | 34.6 | 24.2 | {'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 20, 'NONE': 2, 'PREDICTION_ROLE_P2': 11, 'TICKET_SELECTION': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 189 | 31.7% | 63.5% | 31.7% | 20.1% | 14.3% | 10.6% | 27.5% | 1.59 |
| 正式推薦 | 189 | 30.2% | 59.8% | 59.8% | 78.3% | 100.0% | 61.4% | 25.4% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.7%（無作為9.6%、差+22.2）／P2 平均1.0頭 的中20.1%（無作為9.6%、差+10.5）／P3 平均1.0頭 的中14.3%（無作為9.6%、差+4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.8%（無作為28.8%、差+31.0）／P2 平均6.0頭 的中78.3%（無作為57.6%、差+20.7）／P3 平均10.64頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.38/40（選択性補正込み）・能力順位 14.26/20（189R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.34/40（選択性補正込み）・能力順位 14.1/20（189R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 10,200円（6.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）47R・着順まで的中 6R／的中 78R のうち的中赤字 49R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 47.3%（同じ189Rの実績 58.2%）／券種別 EXACTA 79点 PFS 78.5%（返還 100円・1R、返還後の有効投資 7,800円で PFS 79.5%）／TRIFECTA 136点 PFS 78.8%／TRIO 986点 PFS 53.8%（返還 2,300円・7R、返還後の有効投資 96,300円で PFS 55.1%）／WIDE 316点 PFS 56.7%（返還 600円・4R、返還後の有効投資 31,000円で PFS 57.8%）／WIN 14点 PFS 86.4%／荒れ度（発走前・1番人気オッズ）MID 85R PFS 35.2% 的中赤字 17/27／OPEN 10R PFS 38.8% 的中赤字 0/1／SOLID 90R PFS 82.1% 的中赤字 30/48／UNKNOWN 4R PFS 16.8% 的中赤字 2/2／市場ミラーとの差 185R：実績 59.0% − ミラー 53.7% = Δ 5.3pt（95%区間 -25.6〜39.6、最高1R除き -4.8pt）／市場ミラー対象外 4/189R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY、2026-12-23:SON_01 NO_PREPOST_POPULARITY、2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）189R：PARTIAL 183R・UNKNOWN 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 31R、NO_PRE_RACE_ODDS_TRIFECTA 17R、NO_PRE_RACE_ODDS_TRIO 189R、NO_PRE_RACE_ODDS_WIDE 158R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 56,400円（6.6%）／保護層の資金比率 0.0（189R）／組だけ的中（三連単は外れ）36R・着順まで的中 40R／的中 87R のうち的中赤字 70R／損益分岐の倍率 平均 44.5倍／同じ点数を無作為に選んだ場合の期待PFS 46.9%（同じ189Rの実績 40.4%）／券種別 EXACTA 2618点 PFS 47.2%（返還 3,100円・7R、返還後の有効投資 258,700円で PFS 47.8%）／TRIFECTA 5584点 PFS 35.0%（返還 9,100円・6R、返還後の有効投資 549,300円で PFS 35.5%）／TRIO 348点 PFS 75.7%（返還 1,200円・2R、返還後の有効投資 33,600円で PFS 78.4%）／荒れ度（発走前・1番人気オッズ）MID 85R PFS 28.4% 的中赤字 24/30／OPEN 10R PFS 13.2% 的中赤字 3/3／SOLID 90R PFS 55.6% 的中赤字 41/52／UNKNOWN 4R PFS 13.4% 的中赤字 2/2／市場ミラーとの差 185R：実績 41.0% − ミラー 42.5% = Δ -1.6pt（95%区間 -22.2〜22.5、最高1R除き -7.4pt）／市場ミラー対象外 4/189R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY、2026-12-23:SON_01 NO_PREPOST_POPULARITY、2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）189R：PARTIAL 154R・UNKNOWN 35R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 189R、NO_PRE_RACE_ODDS_TRIFECTA 189R、NO_PRE_RACE_ODDS_TRIO 34R）
- PAPER 実着順の組の行き先（B1・証拠のみ、189R×3券種）：購入 71／予算で削除 0／予想で除外 166／未生成・券種なし 330／役割馬の行き先 {'PURCHASED': 567}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、189R×3券種）：購入 139／予算で削除 58／予想で除外 205／未生成・券種なし 165／役割馬の行き先 {'PURCHASED': 1286, 'BUDGET_COMPRESSED': 725}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 60R／W外 129R、2着が P2 役割 19R）：STATIC 19/60（平均3.7位）／STYLE_COND 15/60（平均3.62位） 救済2・喪失6／MARKET_COND 20/59（平均3.29位） 救済10・喪失9
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 113R／W外 76R、2着が P2 役割 85R）：STATIC 94/113（平均3.59位）／STYLE_COND 94/113（平均3.57位） 救済1・喪失1／MARKET_COND 92/111（平均3.05位） 救済10・喪失10

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 76 | 344,480 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 70 | 201,300 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 28 | 124,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 4 | 11,060 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 189 | 660,000 | RECURRING |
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

- 反省済みRace 901／PAPER PFS 64.1%／正式推薦 PFS 63.1%
- 第一失敗：{'PREDICTION_ROLE_P2': 114, 'NONE': 121, 'PREDICTION_ROLE_W': 350, 'CAPITAL_EFFICIENCY': 303, 'TICKET_SELECTION': 10, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：5R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 90 | 95.6 | 53.2 | {'CAPITAL_EFFICIENCY': 41, 'PREDICTION_ROLE_W': 27, 'PREDICTION_ROLE_P2': 9, 'NONE': 13} |
| KOC | 62 | 54.6 | 87.4 | {'NONE': 13, 'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_W': 29, 'PREDICTION_ROLE_P2': 5} |
| KSM | 80 | 47.3 | 59.4 | {'CAPITAL_EFFICIENCY': 34, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 26, 'NONE': 8, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 108 | 73.0 | 81.6 | {'CAPITAL_EFFICIENCY': 37, 'PREDICTION_ROLE_W': 42, 'PREDICTION_ROLE_P2': 15, 'NONE': 14} |
| NGY | 107 | 37.2 | 46.0 | {'PREDICTION_ROLE_W': 45, 'CAPITAL_EFFICIENCY': 38, 'PREDICTION_ROLE_P2': 13, 'NONE': 10, 'TICKET_SELECTION': 1} |
| OHI | 58 | 62.0 | 68.8 | {'PREDICTION_ROLE_W': 21, 'NONE': 9, 'CAPITAL_EFFICIENCY': 22, 'PREDICTION_ROLE_P2': 5, 'TICKET_SELECTION': 1} |
| SAG | 84 | 40.3 | 57.5 | {'NONE': 15, 'PREDICTION_ROLE_W': 29, 'PREDICTION_ROLE_P2': 15, 'CAPITAL_EFFICIENCY': 25} |
| SON | 144 | 66.1 | 85.3 | {'PREDICTION_ROLE_W': 63, 'PREDICTION_ROLE_P2': 15, 'CAPITAL_EFFICIENCY': 45, 'NONE': 18, 'TICKET_SELECTION': 2, 'W_WIDTH_OR_ROLE': 1} |
| URW | 48 | 34.6 | 24.2 | {'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 20, 'NONE': 2, 'PREDICTION_ROLE_P2': 11, 'TICKET_SELECTION': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 901 | 33.9% | 62.4% | 33.9% | 18.5% | 15.0% | 10.9% | 25.9% | 1.55 |
| 正式推薦 | 897 | 32.6% | 61.0% | 61.0% | 79.8% | 100.0% | 66.1% | 28.1% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.9%（無作為9.9%、差+24.0）／P2 平均1.0頭 的中18.5%（無作為9.9%、差+8.7）／P3 平均1.0頭 的中15.0%（無作為9.9%、差+5.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.0%（無作為29.6%、差+31.4）／P2 平均5.99頭 的中79.8%（無作為59.0%、差+20.8）／P3 平均10.47頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.25/40（選択性補正込み）・能力順位 14.0/20（901R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.17/40（選択性補正込み）・能力順位 13.86/20（897R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 54,300円（7.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）209R・着順まで的中 26R／的中 367R のうち的中赤字 228R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 46.4%（同じ901Rの実績 63.7%）／券種別 EXACTA 417点 PFS 73.8%（返還 100円・1R、返還後の有効投資 41,600円で PFS 74.0%）／TRIFECTA 728点 PFS 62.0%／TRIO 4655点 PFS 63.1%（返還 3,500円・11R、返還後の有効投資 462,000円で PFS 63.6%）／WIDE 1472点 PFS 62.4%（返還 800円・5R、返還後の有効投資 146,400円で PFS 62.8%）／WIN 72点 PFS 81.7%／荒れ度（発走前・1番人気オッズ）MID 416R PFS 62.4% 的中赤字 62/122／OPEN 45R PFS 76.2% 的中赤字 2/13／SOLID 409R PFS 65.9% 的中赤字 152/217／UNKNOWN 31R PFS 44.8% 的中赤字 12/15／市場ミラーとの差 866R：実績 64.2% − ミラー 62.2% = Δ 2.0pt（95%区間 -15.1〜20.5、最高1R除き -2.4pt）／市場ミラー対象外 35/901R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）325R：PARTIAL 315R・UNKNOWN 10R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 63R、NO_PRE_RACE_ODDS_TRIFECTA 34R、NO_PRE_RACE_ODDS_TRIO 325R、NO_PRE_RACE_ODDS_WIDE 262R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 56,400円（1.3%）／保護層の資金比率 0.0（897R）／組だけ的中（三連単は外れ）138R・着順まで的中 244R／的中 467R のうち的中赤字 340R／損益分岐の倍率 平均 46.7倍／同じ点数を無作為に選んだ場合の期待PFS 48.3%（同じ897Rの実績 62.8%）／券種別 EXACTA 13225点 PFS 69.4%（返還 3,900円・9R、返還後の有効投資 1,318,600円で PFS 69.6%）／TRIFECTA 28503点 PFS 59.6%（返還 11,500円・8R、返還後の有効投資 2,838,800円で PFS 59.8%）／TRIO 348点 PFS 75.7%（返還 1,200円・2R、返還後の有効投資 33,600円で PFS 78.4%）／荒れ度（発走前・1番人気オッズ）MID 414R PFS 51.0% 的中赤字 134/186／OPEN 45R PFS 139.6% 的中赤字 11/16／SOLID 409R PFS 71.6% 的中赤字 184/253／UNKNOWN 29R PFS 16.2% 的中赤字 11/12／市場ミラーとの差 863R：実績 64.7% − ミラー 59.0% = Δ 5.6pt（95%区間 -10.3〜22.7、最高1R除き 1.1pt）／市場ミラー対象外 34/897R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）321R：PARTIAL 283R・UNKNOWN 38R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 321R、NO_PRE_RACE_ODDS_TRIFECTA 321R、NO_PRE_RACE_ODDS_TRIO 34R）
- PAPER 実着順の組の行き先（B1・証拠のみ、901R×3券種）：購入 314／予算で削除 0／予想で除外 841／未生成・券種なし 1548／役割馬の行き先 {'PURCHASED': 2703}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、897R×3券種）：購入 713／予算で削除 260／予想で除外 879／未生成・券種なし 839／役割馬の行き先 {'BUDGET_COMPRESSED': 3213, 'PURCHASED': 6181}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 305R／W外 596R、2着が P2 役割 84R）：STATIC 84/305（平均3.41位）／STYLE_COND 78/305（平均3.42位） 救済9・喪失15／MARKET_COND 98/295（平均2.95位） 救済59・喪失42
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 547R／W外 350R、2着が P2 役割 433R）：STATIC 474/547（平均3.43位）／STYLE_COND 473/547（平均3.42位） 救済5・喪失6／MARKET_COND 473/529（平均2.95位） 救済47・喪失34

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 353 | 1,508,700 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 340 | 1,064,650 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 115 | 542,360 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 11 | 32,060 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 901 | 3,011,650 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 16 | 59,600 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
