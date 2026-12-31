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

- 反省済みRace 168／PAPER PFS 125.3%／正式推薦 PFS 67.1%
- 第一失敗：{'PREDICTION_ROLE_W': 61, 'CAPITAL_EFFICIENCY': 59, 'PREDICTION_ROLE_P2': 19, 'W_WIDTH_OR_ROLE': 1, 'NONE': 27, 'WINNER_NOT_DISCOVERED': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：18R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 16 | 70.6 | 20.7 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 3, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1} |
| KSM | 44 | 26.8 | 34.8 | {'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 21, 'NONE': 3, 'PREDICTION_ROLE_P2': 4} |
| MIZ | 33 | 93.6 | 128.1 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 9, 'NONE': 14, 'PREDICTION_ROLE_P2': 3} |
| OHI | 42 | 360.1 | 94.8 | {'NONE': 8, 'PREDICTION_ROLE_W': 17, 'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_P2': 6, 'WINNER_NOT_DISCOVERED': 1} |
| SON | 33 | 33.4 | 36.3 | {'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 16, 'NONE': 1, 'PREDICTION_ROLE_P2': 3} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 168 | 38.1% | 64.9% | 38.1% | 19.0% | 16.1% | 10.1% | 23.2% | 1.55 |
| 正式推薦 | 166 | 32.5% | 63.3% | 63.3% | 81.9% | 100.0% | 75.3% | 40.4% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.1%（無作為10.0%、差+28.1）／P2 平均1.0頭 的中19.0%（無作為10.0%、差+9.0）／P3 平均1.0頭 的中16.1%（無作為10.0%、差+6.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.3%（無作為30.1%、差+33.1）／P2 平均5.99頭 的中81.9%（無作為60.1%、差+21.8）／P3 平均10.43頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.88/40（選択性補正込み）・能力順位 13.86/20（168R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.38/40（選択性補正込み）・能力順位 14.06/20（166R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,000円（6.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）36R・着順まで的中 6R／的中 62R のうち的中赤字 35R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 38.5%（同じ168Rの実績 125.2%）／券種別 EXACTA 65点 PFS 51.1%／TRIFECTA 120点 PFS 67.8%／TRIO 864点 PFS 145.7%（返還 100円・1R、返還後の有効投資 86,300円で PFS 145.9%）／WIDE 285点 PFS 105.8%／WIN 10点 PFS 80.0%／荒れ度（発走前・1番人気オッズ）MID 80R PFS 44.1% 的中赤字 14/24／OPEN 6R PFS 2052.0% 的中赤字 0/1／SOLID 71R PFS 73.6% 的中赤字 19/34／UNKNOWN 11R PFS 16.8% 的中赤字 2/3／市場ミラーとの差 155R：実績 131.6% − ミラー 84.5% = Δ 47.2pt（95%区間 -58.4〜223.7、最高1R除き -28.3pt）／市場ミラー対象外 13/168R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:OHI_12 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY、2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）168R：COMPUTED 6R・PARTIAL 155R・UNKNOWN 7R、Q_min 平均 0.0・回収割れの決着を含む 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 19R、NO_PRE_RACE_ODDS_TRIFECTA 12R、NO_PRE_RACE_ODDS_TRIO 119R、NO_PRE_RACE_ODDS_WIDE 143R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 145,600円（14.6%）／保護層の資金比率 0.0（166R）／組だけ的中（三連単は外れ）34R・着順まで的中 60R／的中 104R のうち的中赤字 75R／損益分岐の倍率 平均 59.9倍／同じ点数を無作為に選んだ場合の期待PFS 38.1%（同じ166Rの実績 67.0%）／券種別 EXACTA 2913点 PFS 76.6%（返還 300円・1R、返還後の有効投資 291,000円で PFS 76.6%）／TRIFECTA 6464点 PFS 62.0%（返還 900円・1R、返還後の有効投資 645,500円で PFS 62.1%）／TRIO 583点 PFS 73.7%（返還 500円・1R、返還後の有効投資 57,800円で PFS 74.3%）／荒れ度（発走前・1番人気オッズ）MID 79R PFS 43.0% 的中赤字 36/45／OPEN 6R PFS 25.5% 的中赤字 1/2／SOLID 71R PFS 97.6% 的中赤字 36/52／UNKNOWN 10R PFS 64.6% 的中赤字 2/5／市場ミラーとの差 154R：実績 66.6% − ミラー 48.5% = Δ 18.1pt（95%区間 -9.5〜51.3、最高1R除き 8.5pt）／市場ミラー対象外 12/166R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY、2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）166R：COMPUTED 31R・PARTIAL 79R・UNKNOWN 56R、Q_min 平均 0.206・回収割れの決着を含む 29R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 135R、NO_PRE_RACE_ODDS_TRIFECTA 103R、NO_PRE_RACE_ODDS_TRIO 47R）
- PAPER 実着順の組の行き先（B1・証拠のみ、168R×3券種）：購入 55／予算で削除 0／予想で除外 153／未生成・券種なし 296／役割馬の行き先 {'PURCHASED': 504}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、166R×3券種）：購入 186／予算で削除 37／予想で除外 140／未生成・券種なし 135／役割馬の行き先 {'PURCHASED': 1277, 'BUDGET_COMPRESSED': 454}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 64R／W外 104R、2着が P2 役割 21R）：STATIC 21/64（平均3.48位）／STYLE_COND 22/64（平均3.53位） 救済1・喪失0／MARKET_COND 14/61（平均3.1位） 救済6・喪失13
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 105R／W外 61R、2着が P2 役割 86R）：STATIC 92/105（平均3.12位）／STYLE_COND 94/105（平均3.02位） 救済2・喪失0／MARKET_COND 93/99（平均3.09位） 救済9・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 75 | 301,180 | RECURRING |
| P1:ROLE_W_MISS | P1 | 63 | 332,340 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 19 | 110,470 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 168 | 674,580 | RECURRING |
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

- 反省済みRace 1182／PAPER PFS 70.3%／正式推薦 PFS 66.0%
- 第一失敗：{'PREDICTION_ROLE_P2': 152, 'NONE': 159, 'PREDICTION_ROLE_W': 467, 'CAPITAL_EFFICIENCY': 388, 'TICKET_SELECTION': 11, 'WINNER_NOT_DISCOVERED': 2, 'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：28R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 107 | 102.6 | 60.1 | {'CAPITAL_EFFICIENCY': 45, 'PREDICTION_ROLE_W': 34, 'PREDICTION_ROLE_P2': 12, 'NONE': 16} |
| KOC | 90 | 54.7 | 67.5 | {'NONE': 16, 'CAPITAL_EFFICIENCY': 23, 'PREDICTION_ROLE_W': 42, 'PREDICTION_ROLE_P2': 8, 'W_WIDTH_OR_ROLE': 1} |
| KSM | 124 | 40.0 | 49.3 | {'CAPITAL_EFFICIENCY': 55, 'PREDICTION_ROLE_P2': 12, 'PREDICTION_ROLE_W': 42, 'NONE': 11, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 165 | 69.8 | 84.4 | {'CAPITAL_EFFICIENCY': 51, 'PREDICTION_ROLE_W': 60, 'PREDICTION_ROLE_P2': 24, 'NONE': 30} |
| NGY | 120 | 33.7 | 43.2 | {'PREDICTION_ROLE_W': 53, 'CAPITAL_EFFICIENCY': 41, 'PREDICTION_ROLE_P2': 15, 'NONE': 10, 'TICKET_SELECTION': 1} |
| OHI | 112 | 169.0 | 86.2 | {'PREDICTION_ROLE_W': 45, 'NONE': 19, 'CAPITAL_EFFICIENCY': 34, 'PREDICTION_ROLE_P2': 12, 'TICKET_SELECTION': 1, 'WINNER_NOT_DISCOVERED': 1} |
| SAG | 107 | 36.3 | 86.0 | {'NONE': 17, 'PREDICTION_ROLE_W': 41, 'PREDICTION_ROLE_P2': 21, 'CAPITAL_EFFICIENCY': 28} |
| SON | 177 | 60.4 | 73.7 | {'PREDICTION_ROLE_W': 76, 'PREDICTION_ROLE_P2': 18, 'CAPITAL_EFFICIENCY': 61, 'NONE': 19, 'TICKET_SELECTION': 2, 'W_WIDTH_OR_ROLE': 1} |
| URW | 60 | 31.1 | 21.6 | {'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 26, 'NONE': 2, 'PREDICTION_ROLE_P2': 12, 'TICKET_SELECTION': 2} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 1182 | 33.7% | 61.9% | 33.7% | 18.0% | 14.8% | 10.4% | 24.4% | 1.54 |
| 正式推薦 | 1176 | 32.4% | 60.3% | 60.3% | 79.3% | 100.0% | 66.1% | 29.2% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.7%（無作為9.9%、差+23.8）／P2 平均1.0頭 的中18.0%（無作為9.9%、差+8.2）／P3 平均1.0頭 的中14.8%（無作為9.9%、差+4.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.3%（無作為29.6%、差+30.7）／P2 平均5.99頭 的中79.3%（無作為59.1%、差+20.2）／P3 平均10.48頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.11/40（選択性補正込み）・能力順位 13.91/20（1182R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.06/40（選択性補正込み）・能力順位 13.81/20（1176R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 68,100円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）259R・着順まで的中 34R／的中 457R のうち的中赤字 279R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 48.1%（同じ1182Rの実績 69.9%）／券種別 EXACTA 520点 PFS 69.9%（返還 100円・1R、返還後の有効投資 51,900円で PFS 70.0%）／TRIFECTA 912点 PFS 59.9%／TRIO 6104点 PFS 72.4%（返還 4,300円・15R、返還後の有効投資 606,100円で PFS 72.9%）／WIDE 1953点 PFS 66.0%（返還 1,200円・8R、返還後の有効投資 194,100円で PFS 66.4%）／WIN 89点 PFS 81.3%／荒れ度（発走前・1番人気オッズ）MID 547R PFS 58.5% 的中赤字 80/156／OPEN 60R PFS 270.8% 的中赤字 3/15／SOLID 531R PFS 63.9% 的中赤字 182/267／UNKNOWN 44R PFS 40.2% 的中赤字 14/19／市場ミラーとの差 1132R：実績 70.8% − ミラー 64.7% = Δ 6.1pt（95%区間 -14.5〜33.1、最高1R除き -4.2pt）／市場ミラー対象外 50/1182R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）606R：COMPUTED 6R・PARTIAL 579R・UNKNOWN 21R、Q_min 平均 0.0・回収割れの決着を含む 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 97R、NO_PRE_RACE_ODDS_TRIFECTA 54R、NO_PRE_RACE_ODDS_TRIO 557R、NO_PRE_RACE_ODDS_WIDE 503R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 238,600円（4.2%）／保護層の資金比率 0.0（1176R）／組だけ的中（三連単は外れ）195R・着順まで的中 319R／的中 613R のうち的中赤字 446R／損益分岐の倍率 平均 48.5倍／同じ点数を無作為に選んだ場合の期待PFS 48.8%（同じ1176Rの実績 65.7%）／券種別 EXACTA 17729点 PFS 74.6%（返還 4,900円・11R、返還後の有効投資 1,768,000円で PFS 74.8%）／TRIFECTA 38352点 PFS 61.0%（返還 16,000円・10R、返還後の有効投資 3,819,200円で PFS 61.2%）／TRIO 1265点 PFS 83.4%（返還 1,800円・4R、返還後の有効投資 124,700円で PFS 84.6%）／荒れ度（発走前・1番人気オッズ）MID 544R PFS 55.3% 的中赤字 181/248／OPEN 60R PFS 107.1% 的中赤字 12/19／SOLID 531R PFS 76.1% 的中赤字 238/327／UNKNOWN 41R PFS 31.3% 的中赤字 15/19／市場ミラーとの差 1128R：実績 67.1% − ミラー 57.6% = Δ 9.6pt（95%区間 -6.6〜26.4、最高1R除き 5.5pt）／市場ミラー対象外 48/1176R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）600R：COMPUTED 31R・PARTIAL 449R・UNKNOWN 120R、Q_min 平均 0.206・回収割れの決着を含む 29R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 569R、NO_PRE_RACE_ODDS_TRIFECTA 537R、NO_PRE_RACE_ODDS_TRIO 110R）
- PAPER 実着順の組の行き先（B1・証拠のみ、1182R×3券種）：購入 392／予算で削除 0／予想で除外 1107／未生成・券種なし 2047／役割馬の行き先 {'PURCHASED': 3546}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、1176R×3券種）：購入 963／予算で削除 332／予想で除外 1167／未生成・券種なし 1066／役割馬の行き先 {'BUDGET_COMPRESSED': 4083, 'PURCHASED': 8239}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 398R／W外 784R、2着が P2 役割 112R）：STATIC 112/398（平均3.48位）／STYLE_COND 107/398（平均3.49位） 救済10・喪失15／MARKET_COND 120/385（平均2.98位） 救済71・喪失60
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 709R／W外 467R、2着が P2 役割 557R）：STATIC 607/709（平均3.46位）／STYLE_COND 608/709（平均3.44位） 救済8・喪失7／MARKET_COND 612/683（平均3.02位） 救済67・喪失40

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 472 | 2,084,900 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 446 | 1,457,110 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 153 | 751,830 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 14 | 37,480 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 1182 | 4,106,110 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 27 | 89,520 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
