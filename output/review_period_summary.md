# 地方版 週次 2026-W50（自動・推薦試算・実購入なし）

- 反省済みRace 282／PAPER PFS 44.9%／正式推薦 PFS 69.8%
- 第一失敗：{'PREDICTION_ROLE_P2': 41, 'NONE': 48, 'PREDICTION_ROLE_W': 109, 'CAPITAL_EFFICIENCY': 83, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KNZ | 31 | 62.1 | 60.9 | {'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 6, 'NONE': 6} |
| KOC | 24 | 49.4 | 80.8 | {'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 3, 'NONE': 6, 'PREDICTION_ROLE_P2': 2} |
| MIZ | 36 | 48.9 | 112.5 | {'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 9, 'NONE': 7} |
| NGY | 60 | 34.5 | 50.8 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 21, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'TICKET_SELECTION': 1} |
| SAG | 35 | 28.6 | 38.3 | {'PREDICTION_ROLE_P2': 7, 'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_W': 12, 'NONE': 6} |
| SON | 36 | 31.1 | 134.0 | {'PREDICTION_ROLE_P2': 6, 'NONE': 6, 'PREDICTION_ROLE_W': 18, 'CAPITAL_EFFICIENCY': 6} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 282 | 33.0% | 59.6% | 33.0% | 17.0% | 16.0% | 10.3% | 24.8% | 1.52 |
| 正式推薦 | 282 | 29.8% | 61.3% | 61.3% | 78.0% | 100.0% | 65.2% | 29.8% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.0%（無作為9.6%、差+23.3）／P2 平均1.0頭 的中17.0%（無作為9.6%、差+7.4）／P3 平均1.0頭 的中16.0%（無作為9.6%、差+6.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.3%（無作為28.9%、差+32.4）／P2 平均6.0頭 的中78.0%（無作為57.9%、差+20.2）／P3 平均10.65頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.99/40（選択性補正込み）・能力順位 13.97/20（282R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.25/40（選択性補正込み）・能力順位 13.94/20（282R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 19,100円（8.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）62R・着順まで的中 9R／的中 100R のうち的中赤字 62R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 50.2%（同じ282Rの実績 44.6%）／券種別 EXACTA 130点 PFS 43.5%／TRIFECTA 256点 PFS 40.5%／TRIO 1457点 PFS 41.4%（返還 600円・2R、返還後の有効投資 145,100円で PFS 41.6%）／WIDE 466点 PFS 56.5%（返還 200円・1R、返還後の有効投資 46,400円で PFS 56.7%）／WIN 17点 PFS 55.9%／荒れ度（発走前・1番人気オッズ）MID 144R PFS 37.4% 的中赤字 13/31／OPEN 12R PFS 73.1% 的中赤字 1/4／SOLID 120R PFS 51.8% 的中赤字 47/64／UNKNOWN 6R PFS 5.9% 的中赤字 1/1／市場ミラーとの差 276R：実績 45.7% − ミラー 73.7% = Δ -28.0pt（95%区間 -64.0〜0.5、最高1R除き -31.4pt）／市場ミラー対象外 6/282R（2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED、2026-12-09:SON_01 NOT_RECORDED、2026-12-10:SON_01 NOT_RECORDED、2026-12-11:SON_01 NOT_RECORDED）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（282R）／組だけ的中（三連単は外れ）36R・着順まで的中 84R／的中 141R のうち的中赤字 92R／損益分岐の倍率 平均 45.0倍／同じ点数を無作為に選んだ場合の期待PFS 50.8%（同じ282Rの実績 69.5%）／券種別 EXACTA 4067点 PFS 75.2%／TRIFECTA 8683点 PFS 66.8%／荒れ度（発走前・1番人気オッズ）MID 144R PFS 54.0% 的中赤字 35/55／OPEN 12R PFS 129.4% 的中赤字 4/7／SOLID 120R PFS 88.3% 的中赤字 52/78／UNKNOWN 6R PFS 2.4% 的中赤字 1/1／市場ミラーとの差 276R：実績 71.1% − ミラー 69.9% = Δ 1.2pt（95%区間 -26.1〜30.1、最高1R除き -6.9pt）／市場ミラー対象外 6/282R（2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED、2026-12-09:SON_01 NOT_RECORDED、2026-12-10:SON_01 NOT_RECORDED、2026-12-11:SON_01 NOT_RECORDED）
- PAPER 実着順の組の行き先（B1・証拠のみ、282R×3券種）：購入 93／予算で削除 0／予想で除外 270／未生成・券種なし 483／役割馬の行き先 {'PURCHASED': 846}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、282R×3券種）：購入 222／予算で削除 70／予想で除外 288／未生成・券種なし 266／役割馬の行き先 {'PURCHASED': 1922, 'BUDGET_COMPRESSED': 1080}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 93R／W外 189R、2着が P2 役割 20R）：STATIC 20/93（平均3.54位）／STYLE_COND 21/93（平均3.53位） 救済3・喪失2／MARKET_COND 30/92（平均2.87位） 救済20・喪失10
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 173R／W外 109R、2着が P2 役割 132R）：STATIC 147/173（平均3.5位）／STYLE_COND 146/173（平均3.53位） 救済2・喪失3／MARKET_COND 154/170（平均2.9位） 救済18・喪失9

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 109 | 441,090 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 92 | 281,370 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 41 | 207,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 282 | 904,070 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 4 | 11,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 週次 2026-W51（自動・推薦試算・実購入なし）

- 反省済みRace 127／PAPER PFS 104.8%／正式推薦 PFS 64.6%
- 第一失敗：{'PREDICTION_ROLE_W': 49, 'CAPITAL_EFFICIENCY': 40, 'NONE': 20, 'PREDICTION_ROLE_P2': 15, 'TICKET_SELECTION': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 35 | 186.3 | 65.1 | {'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 9, 'NONE': 8, 'PREDICTION_ROLE_P2': 5, 'TICKET_SELECTION': 1} |
| KNZ | 23 | 81.1 | 64.4 | {'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 4, 'NONE': 4, 'CAPITAL_EFFICIENCY': 7} |
| KSM | 21 | 22.8 | 32.2 | {'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_W': 9, 'NONE': 1, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 36 | 90.8 | 90.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 10, 'NONE': 6} |
| SON | 12 | 90.5 | 41.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 1, 'TICKET_SELECTION': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 127 | 36.2% | 61.4% | 36.2% | 18.1% | 15.0% | 9.4% | 22.8% | 1.5 |
| 正式推薦 | 127 | 32.3% | 61.4% | 61.4% | 79.5% | 100.0% | 61.4% | 16.5% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.2%（無作為10.2%、差+26.0）／P2 平均1.0頭 的中18.1%（無作為10.2%、差+7.9）／P3 平均1.0頭 的中15.0%（無作為10.2%、差+4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.4%（無作為30.6%、差+30.8）／P2 平均6.0頭 的中79.5%（無作為61.3%、差+18.2）／P3 平均10.11頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.06/40（選択性補正込み）・能力順位 13.81/20（127R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.84/40（選択性補正込み）・能力順位 13.65/20（127R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 5,400円（5.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）27R・着順まで的中 2R／的中 53R のうち的中赤字 32R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 39.5%（同じ127Rの実績 104.5%）／券種別 EXACTA 51点 PFS 96.1%／TRIFECTA 72点 PFS 84.3%／TRIO 653点 PFS 103.6%（返還 300円・1R、返還後の有効投資 65,000円で PFS 104.1%）／WIDE 212点 PFS 115.9%／WIN 12点 PFS 105.8%／荒れ度（発走前・1番人気オッズ）MID 50R PFS 145.8% 的中赤字 7/15／OPEN 7R PFS 131.9% 的中赤字 0/2／SOLID 66R PFS 78.8% 的中赤字 24/35／UNKNOWN 4R PFS 22.1% 的中赤字 1/1／市場ミラーとの差 122R：実績 106.1% − ミラー 61.4% = Δ 44.7pt（95%区間 -20.1〜126.1、最高1R除き 13.3pt）／市場ミラー対象外 5/127R（2026-12-14:MIZ_01 NOT_RECORDED、2026-12-14:MIZ_02 NOT_RECORDED、2026-12-15:MIZ_01 NOT_RECORDED、2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 7R、NO_PRE_RACE_ODDS_WIDE 6R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（127R）／組だけ的中（三連単は外れ）6R・着順まで的中 21R／的中 60R のうち的中赤字 40R／損益分岐の倍率 平均 29.9倍／同じ点数を無作為に選んだ場合の期待PFS 36.4%（同じ127Rの実績 64.4%）／券種別 EXACTA 1608点 PFS 72.7%（返還 500円・1R、返還後の有効投資 160,300円で PFS 73.0%）／TRIFECTA 2202点 PFS 58.3%（返還 1,000円・1R、返還後の有効投資 219,200円で PFS 58.6%）／荒れ度（発走前・1番人気オッズ）MID 50R PFS 58.9% 的中赤字 13/20／OPEN 7R PFS 45.4% 的中赤字 1/2／SOLID 66R PFS 73.4% 的中赤字 24/36／UNKNOWN 4R PFS 25.2% 的中赤字 2/2／市場ミラーとの差 122R：実績 66.2% − ミラー 68.4% = Δ -2.2pt（95%区間 -42.4〜38.3、最高1R除き -13.2pt）／市場ミラー対象外 5/127R（2026-12-14:MIZ_01 NOT_RECORDED、2026-12-14:MIZ_02 NOT_RECORDED、2026-12-15:MIZ_01 NOT_RECORDED、2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 7R）
- PAPER 実着順の組の行き先（B1・証拠のみ、127R×3券種）：購入 36／予算で削除 0／予想で除外 121／未生成・券種なし 224／役割馬の行き先 {'PURCHASED': 381}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、127R×3券種）：購入 81／予算で削除 49／予想で除外 128／未生成・券種なし 123／役割馬の行き先 {'PURCHASED': 765, 'BUDGET_COMPRESSED': 519}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 46R／W外 81R、2着が P2 役割 12R）：STATIC 12/46（平均3.39位）／STYLE_COND 10/46（平均3.48位） 救済1・喪失3／MARKET_COND 13/44（平均2.93位） 救済7・喪失5
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 78R／W外 49R、2着が P2 役割 63R）：STATIC 68/78（平均3.44位）／STYLE_COND 66/78（平均3.37位） 救済0・喪失2／MARKET_COND 70/75（平均2.79位） 救済9・喪失5

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 49 | 145,500 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 40 | 71,360 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 15 | 45,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 127 | 270,860 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 529／PAPER PFS 59.5%／正式推薦 PFS 73.6%
- 第一失敗：{'NONE': 62, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 154, 'PREDICTION_ROLE_W': 190, 'PREDICTION_ROLE_P2': 86, 'EXACT_ORIENTATION': 4}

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

- 反省済みRace 583／PAPER PFS 66.8%／正式推薦 PFS 74.5%
- 第一失敗：{'PREDICTION_ROLE_P2': 75, 'NONE': 92, 'PREDICTION_ROLE_W': 221, 'CAPITAL_EFFICIENCY': 191, 'TICKET_SELECTION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 35 | 186.3 | 65.1 | {'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 9, 'NONE': 8, 'PREDICTION_ROLE_P2': 5, 'TICKET_SELECTION': 1} |
| KNZ | 66 | 77.3 | 51.1 | {'CAPITAL_EFFICIENCY': 32, 'PREDICTION_ROLE_W': 19, 'PREDICTION_ROLE_P2': 5, 'NONE': 10} |
| KOC | 39 | 41.2 | 114.0 | {'NONE': 10, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 18, 'PREDICTION_ROLE_P2': 4} |
| KSM | 57 | 49.1 | 61.3 | {'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 7, 'PREDICTION_ROLE_W': 19, 'NONE': 6, 'TICKET_SELECTION': 1} |
| MIZ | 84 | 86.5 | 98.4 | {'CAPITAL_EFFICIENCY': 27, 'PREDICTION_ROLE_W': 31, 'PREDICTION_ROLE_P2': 13, 'NONE': 13} |
| NGY | 60 | 34.5 | 50.8 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 21, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'TICKET_SELECTION': 1} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 50 | 29.4 | 56.3 | {'NONE': 11, 'PREDICTION_ROLE_W': 19, 'PREDICTION_ROLE_P2': 8, 'CAPITAL_EFFICIENCY': 12} |
| SON | 84 | 61.9 | 118.8 | {'PREDICTION_ROLE_W': 37, 'PREDICTION_ROLE_P2': 11, 'CAPITAL_EFFICIENCY': 24, 'NONE': 11, 'TICKET_SELECTION': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 583 | 34.1% | 62.3% | 34.1% | 18.0% | 15.1% | 10.3% | 25.7% | 1.54 |
| 正式推薦 | 583 | 32.9% | 62.1% | 62.1% | 79.6% | 100.0% | 69.1% | 28.3% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.1%（無作為9.8%、差+24.3）／P2 平均1.0頭 的中18.0%（無作為9.8%、差+8.2）／P3 平均1.0頭 的中15.1%（無作為9.8%、差+5.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.1%（無作為29.5%、差+32.6）／P2 平均5.99頭 的中79.6%（無作為58.9%、差+20.7）／P3 平均10.5頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.19/40（選択性補正込み）・能力順位 13.98/20（583R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.25/40（選択性補正込み）・能力順位 13.83/20（583R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 34,700円（7.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）136R・着順まで的中 15R／的中 237R のうち的中赤字 148R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 47.2%（同じ583Rの実績 66.5%）／券種別 EXACTA 260点 PFS 73.6%／TRIFECTA 464点 PFS 52.8%／TRIO 3006点 PFS 67.5%（返還 900円・3R、返還後の有効投資 299,700円で PFS 67.7%）／WIDE 961点 PFS 67.4%（返還 200円・1R、返還後の有効投資 95,900円で PFS 67.5%）／WIN 43点 PFS 82.3%／荒れ度（発走前・1番人気オッズ）MID 271R PFS 76.9% 的中赤字 37/79／OPEN 23R PFS 88.9% 的中赤字 1/7／SOLID 273R PFS 59.5% 的中赤字 104/145／UNKNOWN 16R PFS 18.1% 的中赤字 6/6／市場ミラーとの差 563R：実績 67.7% − ミラー 65.0% = Δ 2.6pt（95%区間 -22.0〜28.1、最高1R除き -4.1pt）／市場ミラー対象外 20/583R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 7R、NO_PRE_RACE_ODDS_WIDE 6R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（583R）／組だけ的中（三連単は外れ）83R・着順まで的中 165R／的中 319R のうち的中赤字 221R／損益分岐の倍率 平均 46.2倍／同じ点数を無作為に選んだ場合の期待PFS 50.9%（同じ583Rの実績 74.3%）／券種別 EXACTA 8819点 PFS 81.1%（返還 500円・1R、返還後の有効投資 881,400円で PFS 81.2%）／TRIFECTA 18179点 PFS 70.9%（返還 1,000円・1R、返還後の有効投資 1,816,900円で PFS 71.0%）／荒れ度（発走前・1番人気オッズ）MID 271R PFS 58.6% 的中赤字 92/131／OPEN 23R PFS 278.4% 的中赤字 6/11／SOLID 273R PFS 78.9% 的中赤字 118/171／UNKNOWN 16R PFS 22.3% 的中赤字 5/6／市場ミラーとの差 562R：実績 76.3% − ミラー 60.0% = Δ 16.3pt（95%区間 -5.9〜40.9、最高1R除き 9.1pt）／市場ミラー対象外 21/583R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 7R）
- PAPER 実着順の組の行き先（B1・証拠のみ、583R×3券種）：購入 197／予算で削除 0／予想で除外 545／未生成・券種なし 1007／役割馬の行き先 {'PURCHASED': 1749}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、583R×3券種）：購入 476／予算で削除 173／予想で除外 548／未生成・券種なし 552／役割馬の行き先 {'BUDGET_COMPRESSED': 2109, 'PURCHASED': 4015}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 199R／W外 384R、2着が P2 役割 55R）：STATIC 55/199（平均3.33位）／STYLE_COND 55/199（平均3.34位） 救済7・喪失7／MARKET_COND 63/194（平均2.88位） 救済39・喪失30
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 362R／W外 221R、2着が P2 役割 287R）：STATIC 314/362（平均3.45位）／STYLE_COND 312/362（平均3.43位） 救済3・喪失5／MARKET_COND 319/350（平均2.92位） 救済33・喪失20

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 221 | 890,860 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 221 | 712,370 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 75 | 366,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 4 | 12,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 583 | 1,870,570 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 9 | 32,010 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
