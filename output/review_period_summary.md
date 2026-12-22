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

- 反省済みRace 90／PAPER PFS 69.5%／正式推薦 PFS 41.6%
- 第一失敗：{'PREDICTION_ROLE_W': 40, 'NONE': 8, 'CAPITAL_EFFICIENCY': 28, 'PREDICTION_ROLE_P2': 14}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：3R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 11 | 252.6 | 79.6 | {'PREDICTION_ROLE_W': 3, 'NONE': 3, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 12.8 | 13.2 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| NGY | 19 | 25.6 | 38.8 | {'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 4, 'NONE': 1} |
| SAG | 12 | 40.9 | 98.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 3} |
| SON | 12 | 95.0 | 14.0 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2, 'NONE': 1} |
| URW | 24 | 40.3 | 25.1 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 13, 'NONE': 1, 'PREDICTION_ROLE_P2': 3} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 90 | 35.6% | 67.8% | 35.6% | 21.1% | 15.6% | 12.2% | 25.6% | 1.61 |
| 正式推薦 | 90 | 34.4% | 55.6% | 55.6% | 77.8% | 100.0% | 58.9% | 28.9% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.6%（無作為9.5%、差+26.0）／P2 平均1.0頭 的中21.1%（無作為9.5%、差+11.6）／P3 平均1.0頭 的中15.6%（無作為9.5%、差+6.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.6%（無作為28.6%、差+26.9）／P2 平均6.0頭 的中77.8%（無作為57.3%、差+20.5）／P3 平均10.64頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.91/40（選択性補正込み）・能力順位 14.14/20（90R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.06/40（選択性補正込み）・能力順位 14.01/20（90R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,800円（6.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）21R・着順まで的中 3R／的中 36R のうち的中赤字 24R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 41.1%（同じ90Rの実績 68.6%）／券種別 EXACTA 44点 PFS 105.9%／TRIFECTA 64点 PFS 102.5%／TRIO 463点 PFS 65.6%（返還 800円・2R、返還後の有効投資 45,500円で PFS 66.8%）／WIDE 144点 PFS 48.8%（返還 200円・2R、返還後の有効投資 14,200円で PFS 49.5%）／WIN 10点 PFS 108.0%／荒れ度（発走前・1番人気オッズ）MID 36R PFS 32.8% 的中赤字 8/12／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 51R PFS 95.4% 的中赤字 15/23／UNKNOWN 2R PFS 7.9% 的中赤字 1/1／市場ミラーとの差 88R：実績 69.8% − ミラー 34.8% = Δ 35.0pt（95%区間 -2.6〜90.2、最高1R除き 13.9pt）／市場ミラー対象外 2/90R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）90R：PARTIAL 86R・UNKNOWN 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 18R、NO_PRE_RACE_ODDS_TRIFECTA 8R、NO_PRE_RACE_ODDS_TRIO 90R、NO_PRE_RACE_ODDS_WIDE 72R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 32,600円（6.0%）／保護層の資金比率 0.0（90R）／組だけ的中（三連単は外れ）22R・着順まで的中 24R／的中 39R のうち的中赤字 31R／損益分岐の倍率 平均 59.1倍／同じ点数を無作為に選んだ場合の期待PFS 40.2%（同じ90Rの実績 41.0%）／券種別 EXACTA 1397点 PFS 43.7%（返還 1,400円・2R、返還後の有効投資 138,300円で PFS 44.1%）／TRIFECTA 3871点 PFS 36.7%（返還 6,300円・2R、返還後の有効投資 380,800円で PFS 37.3%）／TRIO 132点 PFS 141.7%／荒れ度（発走前・1番人気オッズ）MID 36R PFS 15.2% 的中赤字 9/10／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 51R PFS 63.1% 的中赤字 21/28／UNKNOWN 2R PFS 4.8% 的中赤字 1/1／市場ミラーとの差 88R：実績 41.9% − ミラー 43.0% = Δ -1.1pt（95%区間 -31.7〜30.9、最高1R除き -10.5pt）／市場ミラー対象外 2/90R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）90R：PARTIAL 76R・UNKNOWN 14R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 90R、NO_PRE_RACE_ODDS_TRIFECTA 90R、NO_PRE_RACE_ODDS_TRIO 11R）
- PAPER 実着順の組の行き先（B1・証拠のみ、90R×3券種）：購入 35／予算で削除 0／予想で除外 81／未生成・券種なし 154／役割馬の行き先 {'PURCHASED': 270}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、90R×3券種）：購入 69／予算で削除 17／予想で除外 105／未生成・券種なし 79／役割馬の行き先 {'PURCHASED': 680, 'BUDGET_COMPRESSED': 278}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 32R／W外 58R、2着が P2 役割 9R）：STATIC 9/32（平均4.16位）／STYLE_COND 5/32（平均4.06位） 救済0・喪失4／MARKET_COND 10/31（平均3.48位） 救済6・喪失5
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 50R／W外 40R、2着が P2 役割 36R）：STATIC 40/50（平均3.74位）／STYLE_COND 39/50（平均3.82位） 救済0・喪失1／MARKET_COND 39/49（平均3.24位） 救済5・喪失5

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 40 | 234,010 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 31 | 124,270 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 14 | 84,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 90 | 426,670 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 8,790 | SINGLE_OR_FEW (過大評価しない) |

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

- 反省済みRace 802／PAPER PFS 65.8%／正式推薦 PFS 65.0%
- 第一失敗：{'PREDICTION_ROLE_P2': 100, 'NONE': 112, 'PREDICTION_ROLE_W': 314, 'CAPITAL_EFFICIENCY': 266, 'TICKET_SELECTION': 7, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：3R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 77 | 100.0 | 56.7 | {'CAPITAL_EFFICIENCY': 36, 'PREDICTION_ROLE_W': 22, 'PREDICTION_ROLE_P2': 6, 'NONE': 13} |
| KOC | 62 | 54.6 | 87.4 | {'NONE': 13, 'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_W': 29, 'PREDICTION_ROLE_P2': 5} |
| KSM | 80 | 47.3 | 59.4 | {'CAPITAL_EFFICIENCY': 34, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 26, 'NONE': 8, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 108 | 73.0 | 81.6 | {'CAPITAL_EFFICIENCY': 37, 'PREDICTION_ROLE_W': 42, 'PREDICTION_ROLE_P2': 15, 'NONE': 14} |
| NGY | 79 | 32.5 | 47.3 | {'PREDICTION_ROLE_W': 33, 'CAPITAL_EFFICIENCY': 25, 'PREDICTION_ROLE_P2': 11, 'NONE': 9, 'TICKET_SELECTION': 1} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 84 | 40.3 | 57.5 | {'NONE': 15, 'PREDICTION_ROLE_W': 29, 'PREDICTION_ROLE_P2': 15, 'CAPITAL_EFFICIENCY': 25} |
| SON | 120 | 65.6 | 90.1 | {'PREDICTION_ROLE_W': 54, 'PREDICTION_ROLE_P2': 14, 'CAPITAL_EFFICIENCY': 36, 'NONE': 14, 'TICKET_SELECTION': 1, 'W_WIDTH_OR_ROLE': 1} |
| URW | 24 | 40.3 | 25.1 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 13, 'NONE': 1, 'PREDICTION_ROLE_P2': 3} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 802 | 34.5% | 62.7% | 34.5% | 18.5% | 15.2% | 11.1% | 25.4% | 1.55 |
| 正式推薦 | 798 | 33.3% | 60.7% | 60.7% | 79.9% | 100.0% | 66.4% | 28.8% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.5%（無作為9.9%、差+24.7）／P2 平均1.0頭 的中18.5%（無作為9.9%、差+8.6）／P3 平均1.0頭 的中15.2%（無作為9.9%、差+5.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.7%（無作為29.6%、差+31.0）／P2 平均5.99頭 的中79.9%（無作為59.2%、差+20.8）／P3 平均10.45頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.29/40（選択性補正込み）・能力順位 13.95/20（802R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.12/40（選択性補正込み）・能力順位 13.82/20（798R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 48,900円（7.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）183R・着順まで的中 23R／的中 325R のうち的中赤字 203R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 45.6%（同じ802Rの実績 65.5%）／券種別 EXACTA 382点 PFS 76.6%／TRIFECTA 656点 PFS 62.5%／TRIO 4132点 PFS 65.6%（返還 2,000円・6R、返還後の有効投資 411,200円で PFS 65.9%）／WIDE 1300点 PFS 62.3%（返還 400円・3R、返還後の有効投資 129,600円で PFS 62.5%）／WIN 68点 PFS 84.6%／荒れ度（発走前・1番人気オッズ）MID 367R PFS 65.7% 的中赤字 53/107／OPEN 36R PFS 83.7% 的中赤字 2/12／SOLID 370R PFS 65.9% 的中赤字 137/192／UNKNOWN 29R PFS 45.8% 的中赤字 11/14／市場ミラーとの差 769R：実績 66.1% − ミラー 61.1% = Δ 4.9pt（95%区間 -13.9〜24.9、最高1R除き 0.0pt）／市場ミラー対象外 33/802R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）226R：PARTIAL 218R・UNKNOWN 8R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 50R、NO_PRE_RACE_ODDS_TRIFECTA 25R、NO_PRE_RACE_ODDS_TRIO 226R、NO_PRE_RACE_ODDS_WIDE 176R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 32,600円（0.8%）／保護層の資金比率 0.0（798R）／組だけ的中（三連単は外れ）124R・着順まで的中 228R／的中 419R のうち的中赤字 301R／損益分岐の倍率 平均 48.6倍／同じ点数を無作為に選んだ場合の期待PFS 47.5%（同じ798Rの実績 64.7%）／券種別 EXACTA 12004点 PFS 71.2%（返還 2,200円・4R、返還後の有効投資 1,198,200円で PFS 71.4%）／TRIFECTA 26790点 PFS 61.4%（返還 8,700円・4R、返還後の有効投資 2,670,300円で PFS 61.6%）／TRIO 132点 PFS 141.7%／荒れ度（発走前・1番人気オッズ）MID 365R PFS 51.3% 的中赤字 119/166／OPEN 36R PFS 161.8% 的中赤字 8/13／SOLID 370R PFS 74.0% 的中赤字 164/229／UNKNOWN 27R PFS 15.6% 的中赤字 10/11／市場ミラーとの差 766R：実績 66.8% − ミラー 60.5% = Δ 6.3pt（95%区間 -11.2〜24.4、最高1R除き 1.3pt）／市場ミラー対象外 32/798R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）222R：PARTIAL 205R・UNKNOWN 17R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 222R、NO_PRE_RACE_ODDS_TRIFECTA 222R、NO_PRE_RACE_ODDS_TRIO 11R）
- PAPER 実着順の組の行き先（B1・証拠のみ、802R×3券種）：購入 278／予算で削除 0／予想で除外 756／未生成・券種なし 1372／役割馬の行き先 {'PURCHASED': 2406}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、798R×3券種）：購入 643／予算で削除 219／予想で除外 779／未生成・券種なし 753／役割馬の行き先 {'BUDGET_COMPRESSED': 2766, 'PURCHASED': 5575}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 277R／W外 525R、2着が P2 役割 74R）：STATIC 74/277（平均3.43位）／STYLE_COND 68/277（平均3.45位） 救済7・喪失13／MARKET_COND 88/267（平均2.94位） 救済55・喪失38
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 484R／W外 314R、2着が P2 役割 384R）：STATIC 420/484（平均3.42位）／STYLE_COND 418/484（平均3.42位） 救済4・喪失6／MARKET_COND 420/467（平均2.95位） 救済42・喪失29

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 317 | 1,398,230 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 301 | 987,620 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 101 | 501,460 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 7 | 21,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 802 | 2,778,320 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 14 | 56,600 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
