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

- 反省済みRace 53／PAPER PFS 37.9%／正式推薦 PFS 37.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 24, 'PREDICTION_ROLE_P2': 8, 'NONE': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 12 | 12.8 | 13.2 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| NGY | 12 | 35.4 | 2.9 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |
| SAG | 12 | 40.9 | 98.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 3} |
| SON | 4 | 57.4 | 4.2 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |
| URW | 13 | 50.2 | 43.9 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 53 | 30.2% | 64.2% | 30.2% | 22.6% | 7.5% | 5.7% | 20.8% | 1.53 |
| 正式推薦 | 53 | 32.1% | 54.7% | 54.7% | 75.5% | 100.0% | 56.6% | 26.4% | 1.47 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.2%（無作為9.6%、差+20.5）／P2 平均1.0頭 的中22.6%（無作為9.6%、差+13.0）／P3 平均1.0頭 的中7.5%（無作為9.6%、差-2.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中54.7%（無作為28.9%、差+25.8）／P2 平均6.0頭 的中75.5%（無作為57.9%、差+17.6）／P3 平均10.57頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.34/40（選択性補正込み）・能力順位 13.78/20（53R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.55/40（選択性補正込み）・能力順位 13.67/20（53R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（5.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 2R／的中 18R のうち的中赤字 13R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 44.8%（同じ53Rの実績 37.5%）／券種別 EXACTA 18点 PFS 58.9%／TRIFECTA 32点 PFS 68.8%／TRIO 270点 PFS 29.9%（返還 300円・1R、返還後の有効投資 26,700円で PFS 30.2%）／WIDE 92点 PFS 46.1%（返還 100円・1R、返還後の有効投資 9,100円で PFS 46.6%）／WIN 3点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 29.3% 的中赤字 4/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 29R PFS 46.1% 的中赤字 8/11／UNKNOWN 2R PFS 7.9% 的中赤字 1/1／市場ミラーとの差 51R：実績 38.6% − ミラー 31.5% = Δ 7.0pt（95%区間 -10.9〜26.2、最高1R除き 7.3pt）／市場ミラー対象外 2/53R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）53R：PARTIAL 51R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 53R、NO_PRE_RACE_ODDS_WIDE 46R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（53R）／組だけ的中（三連単は外れ）14R・着順まで的中 14R／的中 22R のうち的中赤字 19R／損益分岐の倍率 平均 59.2倍／同じ点数を無作為に選んだ場合の期待PFS 41.8%（同じ53Rの実績 36.5%）／券種別 EXACTA 828点 PFS 39.1%（返還 700円・1R、返還後の有効投資 82,100円で PFS 39.5%）／TRIFECTA 2352点 PFS 35.6%（返還 3,400円・1R、返還後の有効投資 231,800円で PFS 36.1%）／荒れ度（発走前・1番人気オッズ）MID 21R PFS 19.4% 的中赤字 3/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 29R PFS 53.6% 的中赤字 15/17／UNKNOWN 2R PFS 4.8% 的中赤字 1/1／市場ミラーとの差 51R：実績 37.8% − ミラー 53.1% = Δ -15.4pt（95%区間 -60.0〜32.9、最高1R除き -31.9pt）／市場ミラー対象外 2/53R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）53R：PARTIAL 50R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 53R、NO_PRE_RACE_ODDS_TRIFECTA 53R）
- PAPER 実着順の組の行き先（B1・証拠のみ、53R×3券種）：購入 16／予算で削除 0／予想で除外 48／未生成・券種なし 95／役割馬の行き先 {'PURCHASED': 159}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、53R×3券種）：購入 36／予算で削除 8／予想で除外 63／未生成・券種なし 52／役割馬の行き先 {'PURCHASED': 398, 'BUDGET_COMPRESSED': 162}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 37R、2着が P2 役割 3R）：STATIC 3/16（平均4.88位）／STYLE_COND 1/16（平均4.75位） 救済0・喪失2／MARKET_COND 6/15（平均3.4位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 29R／W外 24R、2着が P2 役割 21R）：STATIC 23/29（平均3.79位）／STYLE_COND 22/29（平均3.86位） 救済0・喪失1／MARKET_COND 22/28（平均3.14位） 救済3・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 24 | 143,370 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 19 | 67,920 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 8 | 48,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 53 | 253,920 | RECURRING |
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

- 反省済みRace 765／PAPER PFS 63.5%／正式推薦 PFS 66.0%
- 第一失敗：{'PREDICTION_ROLE_P2': 94, 'NONE': 107, 'PREDICTION_ROLE_W': 298, 'CAPITAL_EFFICIENCY': 256, 'TICKET_SELECTION': 7, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 66 | 77.3 | 51.1 | {'CAPITAL_EFFICIENCY': 32, 'PREDICTION_ROLE_W': 19, 'PREDICTION_ROLE_P2': 5, 'NONE': 10} |
| KOC | 62 | 54.6 | 87.4 | {'NONE': 13, 'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_W': 29, 'PREDICTION_ROLE_P2': 5} |
| KSM | 80 | 47.3 | 59.4 | {'CAPITAL_EFFICIENCY': 34, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 26, 'NONE': 8, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 108 | 73.0 | 81.6 | {'CAPITAL_EFFICIENCY': 37, 'PREDICTION_ROLE_W': 42, 'PREDICTION_ROLE_P2': 15, 'NONE': 14} |
| NGY | 72 | 34.6 | 41.0 | {'PREDICTION_ROLE_W': 30, 'CAPITAL_EFFICIENCY': 23, 'PREDICTION_ROLE_P2': 10, 'NONE': 8, 'TICKET_SELECTION': 1} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 84 | 40.3 | 57.5 | {'NONE': 15, 'PREDICTION_ROLE_W': 29, 'PREDICTION_ROLE_P2': 15, 'CAPITAL_EFFICIENCY': 25} |
| SON | 112 | 61.4 | 96.6 | {'PREDICTION_ROLE_W': 51, 'PREDICTION_ROLE_P2': 13, 'CAPITAL_EFFICIENCY': 33, 'NONE': 13, 'TICKET_SELECTION': 1, 'W_WIDTH_OR_ROLE': 1} |
| URW | 13 | 50.2 | 43.9 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 765 | 34.1% | 62.2% | 34.1% | 18.4% | 14.6% | 10.6% | 25.1% | 1.54 |
| 正式推薦 | 761 | 33.1% | 60.8% | 60.8% | 79.9% | 100.0% | 66.6% | 28.6% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.1%（無作為9.9%、差+24.2）／P2 平均1.0頭 的中18.4%（無作為9.9%、差+8.5）／P3 平均1.0頭 的中14.6%（無作為9.9%、差+4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.8%（無作為29.7%、差+31.1）／P2 平均5.99頭 的中79.9%（無作為59.3%、差+20.6）／P3 平均10.44頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.15/40（選択性補正込み）・能力順位 13.92/20（765R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.09/40（選択性補正込み）・能力順位 13.79/20（761R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 46,500円（7.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）172R・着順まで的中 22R／的中 307R のうち的中赤字 192R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 46.1%（同じ765Rの実績 63.2%）／券種別 EXACTA 356点 PFS 72.1%／TRIFECTA 624点 PFS 58.7%／TRIO 3939点 PFS 63.2%（返還 1,500円・5R、返還後の有効投資 392,400円で PFS 63.4%）／WIDE 1248点 PFS 62.6%（返還 300円・2R、返還後の有効投資 124,500円で PFS 62.8%）／WIN 61点 PFS 76.6%／荒れ度（発走前・1番人気オッズ）MID 352R PFS 67.0% 的中赤字 49/101／OPEN 36R PFS 83.7% 的中赤字 2/12／SOLID 348R PFS 60.2% 的中赤字 130/180／UNKNOWN 29R PFS 45.8% 的中赤字 11/14／市場ミラーとの差 732R：実績 63.7% − ミラー 62.3% = Δ 1.5pt（95%区間 -17.9〜20.1、最高1R除き -3.7pt）／市場ミラー対象外 33/765R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）189R：PARTIAL 183R・UNKNOWN 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 39R、NO_PRE_RACE_ODDS_TRIFECTA 21R、NO_PRE_RACE_ODDS_TRIO 189R、NO_PRE_RACE_ODDS_WIDE 150R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（761R）／組だけ的中（三連単は外れ）116R・着順まで的中 218R／的中 402R のうち的中赤字 289R／損益分岐の倍率 平均 48.1倍／同じ点数を無作為に選んだ場合の期待PFS 48.0%（同じ761Rの実績 65.7%）／券種別 EXACTA 11435点 PFS 72.3%（返還 1,500円・3R、返還後の有効投資 1,142,000円で PFS 72.4%）／TRIFECTA 25271点 PFS 62.8%（返還 5,800円・3R、返還後の有効投資 2,521,300円で PFS 62.9%）／荒れ度（発走前・1番人気オッズ）MID 350R PFS 53.5% 的中赤字 113/160／OPEN 36R PFS 161.8% 的中赤字 8/13／SOLID 348R PFS 73.9% 的中赤字 158/218／UNKNOWN 27R PFS 15.6% 的中赤字 10/11／市場ミラーとの差 729R：実績 68.0% − ミラー 62.5% = Δ 5.5pt（95%区間 -12.8〜24.7、最高1R除き 0.2pt）／市場ミラー対象外 32/761R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）185R：PARTIAL 179R・UNKNOWN 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 185R、NO_PRE_RACE_ODDS_TRIFECTA 185R）
- PAPER 実着順の組の行き先（B1・証拠のみ、765R×3券種）：購入 259／予算で削除 0／予想で除外 723／未生成・券種なし 1313／役割馬の行き先 {'PURCHASED': 2295}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、761R×3券種）：購入 610／予算で削除 210／予想で除外 737／未生成・券種なし 726／役割馬の行き先 {'BUDGET_COMPRESSED': 2650, 'PURCHASED': 5293}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 261R／W外 504R、2着が P2 役割 68R）：STATIC 68/261（平均3.43位）／STYLE_COND 64/261（平均3.46位） 救済7・喪失11／MARKET_COND 84/251（平均2.9位） 救済54・喪失35
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 463R／W外 298R、2着が P2 役割 369R）：STATIC 403/463（平均3.41位）／STYLE_COND 401/463（平均3.41位） 救済4・喪失6／MARKET_COND 403/446（平均2.93位） 救済40・喪失27

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 301 | 1,307,590 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 289 | 931,270 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 95 | 465,460 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 7 | 21,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 765 | 2,605,570 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 14 | 56,600 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
