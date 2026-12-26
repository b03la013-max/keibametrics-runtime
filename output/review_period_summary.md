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

- 反省済みRace 269／PAPER PFS 54.2%／正式推薦 PFS 59.9%
- 第一失敗：{'PREDICTION_ROLE_W': 118, 'NONE': 24, 'CAPITAL_EFFICIENCY': 85, 'PREDICTION_ROLE_P2': 38, 'TICKET_SELECTION': 4}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：9R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 36 | 161.2 | 55.9 | {'PREDICTION_ROLE_W': 14, 'NONE': 4, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_P2': 5} |
| KOC | 9 | 14.0 | 52.1 | {'PREDICTION_ROLE_W': 5, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2} |
| MIZ | 24 | 26.2 | 12.0 | {'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 4} |
| NGY | 60 | 33.0 | 34.8 | {'PREDICTION_ROLE_W': 30, 'CAPITAL_EFFICIENCY': 20, 'PREDICTION_ROLE_P2': 8, 'NONE': 2} |
| OHI | 22 | 23.7 | 136.0 | {'PREDICTION_ROLE_W': 10, 'NONE': 5, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 1} |
| SAG | 22 | 25.3 | 231.1 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 8} |
| SON | 36 | 78.6 | 30.9 | {'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_P2': 3, 'NONE': 5, 'TICKET_SELECTION': 1} |
| URW | 60 | 31.1 | 21.6 | {'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 26, 'NONE': 2, 'PREDICTION_ROLE_P2': 12, 'TICKET_SELECTION': 2} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 269 | 30.1% | 60.2% | 30.1% | 17.8% | 13.0% | 9.7% | 24.2% | 1.55 |
| 正式推薦 | 269 | 29.4% | 56.1% | 56.1% | 77.7% | 100.0% | 57.6% | 23.8% | 1.51 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.1%（無作為9.7%、差+20.4）／P2 平均1.0頭 的中17.8%（無作為9.7%、差+8.2）／P3 平均1.0頭 的中13.0%（無作為9.7%、差+3.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中56.1%（無作為29.0%、差+27.1）／P2 平均6.0頭 的中77.7%（無作為58.0%、差+19.7）／P3 平均10.59頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.67/40（選択性補正込み）・能力順位 13.97/20（269R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.77/40（選択性補正込み）・能力順位 13.74/20（269R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 14,400円（6.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）58R・着順まで的中 8R／的中 98R のうち的中赤字 61R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 59.2%（同じ269Rの実績 53.2%）／券種別 EXACTA 108点 PFS 63.7%（返還 100円・1R、返還後の有効投資 10,700円で PFS 64.3%）／TRIFECTA 192点 PFS 62.8%／TRIO 1400点 PFS 51.5%（返還 3,000円・10R、返還後の有効投資 137,000円で PFS 52.7%）／WIDE 454点 PFS 50.7%（返還 1,000円・7R、返還後の有効投資 44,400円で PFS 51.8%）／WIN 18点 PFS 77.8%／荒れ度（発走前・1番人気オッズ）MID 118R PFS 40.1% 的中赤字 20/33／OPEN 16R PFS 23.6% 的中赤字 0/1／SOLID 130R PFS 68.4% 的中赤字 39/61／UNKNOWN 5R PFS 42.9% 的中赤字 2/3／市場ミラーとの差 264R：実績 53.3% − ミラー 55.4% = Δ -2.1pt（95%区間 -24.7〜24.5、最高1R除き -9.2pt）／市場ミラー対象外 5/269R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY、2026-12-23:SON_01 NO_PREPOST_POPULARITY、2026-12-24:SON_01 NO_PREPOST_POPULARITY、2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）269R：PARTIAL 260R・UNKNOWN 9R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 42R、NO_PRE_RACE_ODDS_TRIFECTA 24R、NO_PRE_RACE_ODDS_TRIO 269R、NO_PRE_RACE_ODDS_WIDE 227R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 78,800円（6.6%）／保護層の資金比率 0.0（269R）／組だけ的中（三連単は外れ）52R・着順まで的中 48R／的中 118R のうち的中赤字 94R／損益分岐の倍率 平均 43.5倍／同じ点数を無作為に選んだ場合の期待PFS 60.0%（同じ269Rの実績 59.0%）／券種別 EXACTA 3688点 PFS 76.8%（返還 3,800円・8R、返還後の有効投資 365,000円で PFS 77.6%）／TRIFECTA 7605点 PFS 48.3%（返還 12,700円・7R、返還後の有効投資 747,800円で PFS 49.2%）／TRIO 587点 PFS 85.6%（返還 1,300円・3R、返還後の有効投資 57,400円で PFS 87.5%）／荒れ度（発走前・1番人気オッズ）MID 118R PFS 71.1% 的中赤字 31/42／OPEN 16R PFS 8.7% 的中赤字 3/3／SOLID 130R PFS 55.6% 的中赤字 57/70／UNKNOWN 5R PFS 30.4% 的中赤字 3/3／市場ミラーとの差 264R：実績 59.6% − ミラー 40.4% = Δ 19.2pt（95%区間 -14.2〜72.0、最高1R除き -0.2pt）／市場ミラー対象外 5/269R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY、2026-12-22:SON_01 NO_PREPOST_POPULARITY、2026-12-23:SON_01 NO_PREPOST_POPULARITY、2026-12-24:SON_01 NO_PREPOST_POPULARITY、2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）269R：PARTIAL 214R・UNKNOWN 55R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 269R、NO_PRE_RACE_ODDS_TRIFECTA 269R、NO_PRE_RACE_ODDS_TRIO 58R）
- PAPER 実着順の組の行き先（B1・証拠のみ、269R×3券種）：購入 89／予算で削除 0／予想で除外 246／未生成・券種なし 472／役割馬の行き先 {'PURCHASED': 807}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、269R×3券種）：購入 182／予算で削除 85／予想で除外 308／未生成・券種なし 232／役割馬の行き先 {'PURCHASED': 1820, 'BUDGET_COMPRESSED': 1028}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 81R／W外 188R、2着が P2 役割 24R）：STATIC 24/81（平均3.77位）／STYLE_COND 20/81（平均3.69位） 救済2・喪失6／MARKET_COND 25/80（平均3.3位） 救済14・喪失13
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 151R／W外 118R、2着が P2 役割 113R）：STATIC 125/151（平均3.69位）／STYLE_COND 124/151（平均3.68位） 救済1・喪失2／MARKET_COND 123/148（平均3.21位） 救済14・喪失13

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 118 | 506,180 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 94 | 272,080 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 38 | 169,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 7 | 16,480 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 269 | 927,380 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 6 | 11,790 | RECURRING |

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

- 反省済みRace 981／PAPER PFS 62.3%／正式推薦 PFS 66.4%
- 第一失敗：{'PREDICTION_ROLE_P2': 124, 'NONE': 128, 'PREDICTION_ROLE_W': 392, 'CAPITAL_EFFICIENCY': 323, 'TICKET_SELECTION': 11, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：9R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 102 | 104.7 | 52.8 | {'CAPITAL_EFFICIENCY': 45, 'PREDICTION_ROLE_W': 33, 'PREDICTION_ROLE_P2': 10, 'NONE': 14} |
| KOC | 71 | 50.4 | 82.4 | {'NONE': 15, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 34, 'PREDICTION_ROLE_P2': 5} |
| KSM | 80 | 47.3 | 59.4 | {'CAPITAL_EFFICIENCY': 34, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 26, 'NONE': 8, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 120 | 69.5 | 73.3 | {'CAPITAL_EFFICIENCY': 41, 'PREDICTION_ROLE_W': 47, 'PREDICTION_ROLE_P2': 18, 'NONE': 14} |
| NGY | 120 | 33.7 | 43.2 | {'PREDICTION_ROLE_W': 53, 'CAPITAL_EFFICIENCY': 41, 'PREDICTION_ROLE_P2': 15, 'NONE': 10, 'TICKET_SELECTION': 1} |
| OHI | 70 | 55.0 | 80.3 | {'PREDICTION_ROLE_W': 28, 'NONE': 11, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 6, 'TICKET_SELECTION': 1} |
| SAG | 94 | 36.8 | 98.0 | {'NONE': 17, 'PREDICTION_ROLE_W': 34, 'PREDICTION_ROLE_P2': 17, 'CAPITAL_EFFICIENCY': 26} |
| SON | 144 | 66.1 | 85.3 | {'PREDICTION_ROLE_W': 63, 'PREDICTION_ROLE_P2': 15, 'CAPITAL_EFFICIENCY': 45, 'NONE': 18, 'TICKET_SELECTION': 2, 'W_WIDTH_OR_ROLE': 1} |
| URW | 60 | 31.1 | 21.6 | {'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 26, 'NONE': 2, 'PREDICTION_ROLE_P2': 12, 'TICKET_SELECTION': 2} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 981 | 33.2% | 61.6% | 33.2% | 18.0% | 14.6% | 10.6% | 25.1% | 1.55 |
| 正式推薦 | 977 | 32.1% | 59.9% | 59.9% | 79.5% | 100.0% | 64.7% | 27.4% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.2%（無作為9.9%、差+23.4）／P2 平均1.0頭 的中18.0%（無作為9.9%、差+8.2）／P3 平均1.0頭 的中14.6%（無作為9.9%、差+4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.9%（無作為29.6%、差+30.3）／P2 平均5.99頭 的中79.5%（無作為59.0%、差+20.5）／P3 平均10.47頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.06/40（選択性補正込み）・能力順位 13.94/20（981R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.03/40（選択性補正込み）・能力順位 13.78/20（977R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 58,500円（7.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）220R・着順まで的中 28R／的中 387R のうち的中赤字 240R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 49.7%（同じ981Rの実績 61.8%）／券種別 EXACTA 446点 PFS 70.6%（返還 100円・1R、返還後の有効投資 44,500円で PFS 70.7%）／TRIFECTA 784点 PFS 59.3%／TRIO 5069点 PFS 61.7%（返還 4,200円・14R、返還後の有効投資 502,700円で PFS 62.2%）／WIDE 1610点 PFS 60.2%（返還 1,200円・8R、返還後の有効投資 159,800円で PFS 60.7%）／WIN 76点 PFS 79.9%／荒れ度（発走前・1番人気オッズ）MID 449R PFS 61.7% 的中赤字 65/128／OPEN 51R PFS 67.2% 的中赤字 2/13／SOLID 449R PFS 63.4% 的中赤字 161/230／UNKNOWN 32R PFS 47.3% 的中赤字 12/16／市場ミラーとの差 945R：実績 62.2% − ミラー 62.0% = Δ 0.2pt（95%区間 -16.2〜17.3、最高1R除き -3.8pt）／市場ミラー対象外 36/981R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）405R：PARTIAL 392R・UNKNOWN 13R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 74R、NO_PRE_RACE_ODDS_TRIFECTA 41R、NO_PRE_RACE_ODDS_TRIO 405R、NO_PRE_RACE_ODDS_WIDE 331R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 78,800円（1.7%）／保護層の資金比率 0.0（977R）／組だけ的中（三連単は外れ）154R・着順まで的中 252R／的中 498R のうち的中赤字 364R／損益分岐の倍率 平均 46.2倍／同じ点数を無作為に選んだ場合の期待PFS 51.6%（同じ977Rの実績 66.0%）／券種別 EXACTA 14295点 PFS 75.4%（返還 4,600円・10R、返還後の有効投資 1,424,900円で PFS 75.6%）／TRIFECTA 30524点 PFS 61.3%（返還 15,100円・9R、返還後の有効投資 3,037,300円で PFS 61.6%）／TRIO 587点 PFS 85.6%（返還 1,300円・3R、返還後の有効投資 57,400円で PFS 87.5%）／荒れ度（発走前・1番人気オッズ）MID 447R PFS 59.9% 的中赤字 141/198／OPEN 51R PFS 127.5% 的中赤字 11/16／SOLID 449R PFS 70.5% 的中赤字 200/271／UNKNOWN 30R PFS 18.8% 的中赤字 12/13／市場ミラーとの差 942R：実績 67.9% − ミラー 57.2% = Δ 10.7pt（95%区間 -7.1〜30.0、最高1R除き 5.5pt）／市場ミラー対象外 35/977R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）401R：PARTIAL 343R・UNKNOWN 58R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 401R、NO_PRE_RACE_ODDS_TRIFECTA 401R、NO_PRE_RACE_ODDS_TRIO 58R）
- PAPER 実着順の組の行き先（B1・証拠のみ、981R×3券種）：購入 332／予算で削除 0／予想で除外 921／未生成・券種なし 1690／役割馬の行き先 {'PURCHASED': 2943}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、977R×3券種）：購入 756／予算で削除 287／予想で除外 982／未生成・券種なし 906／役割馬の行き先 {'BUDGET_COMPRESSED': 3516, 'PURCHASED': 6715}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 326R／W外 655R、2着が P2 役割 89R）：STATIC 89/326（平均3.44位）／STYLE_COND 83/326（平均3.45位） 救済9・喪失15／MARKET_COND 103/316（平均2.97位） 救済63・喪失46
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 585R／W外 392R、2着が P2 役割 461R）：STATIC 505/585（平均3.46位）／STYLE_COND 503/585（平均3.46位） 救済5・喪失7／MARKET_COND 504/566（平均2.99位） 救済51・喪失37

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 395 | 1,670,400 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 364 | 1,135,430 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 125 | 587,360 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 14 | 37,480 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 981 | 3,279,030 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 18 | 59,600 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
