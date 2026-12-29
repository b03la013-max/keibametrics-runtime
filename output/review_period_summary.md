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

- 反省済みRace 78／PAPER PFS 61.1%／正式推薦 PFS 67.8%
- 第一失敗：{'PREDICTION_ROLE_W': 31, 'CAPITAL_EFFICIENCY': 25, 'PREDICTION_ROLE_P2': 9, 'W_WIDTH_OR_ROLE': 1, 'NONE': 11, 'WINNER_NOT_DISCOVERED': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：8R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 9 | 48.3 | 20.7 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1} |
| KSM | 23 | 24.9 | 41.8 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 11, 'NONE': 2, 'PREDICTION_ROLE_P2': 3} |
| MIZ | 12 | 114.2 | 146.9 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3, 'NONE': 4, 'PREDICTION_ROLE_P2': 2} |
| OHI | 22 | 102.0 | 70.3 | {'NONE': 3, 'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'WINNER_NOT_DISCOVERED': 1} |
| SON | 12 | 17.0 | 65.5 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 78 | 38.5% | 62.8% | 38.5% | 23.1% | 20.5% | 14.1% | 20.5% | 1.55 |
| 正式推薦 | 76 | 34.2% | 59.2% | 59.2% | 80.3% | 100.0% | 73.7% | 40.8% | 1.71 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.5%（無作為10.0%、差+28.4）／P2 平均1.0頭 的中23.1%（無作為10.0%、差+13.1）／P3 平均1.0頭 的中20.5%（無作為10.0%、差+10.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.2%（無作為30.2%、差+29.0）／P2 平均6.0頭 的中80.3%（無作為60.4%、差+19.9）／P3 平均10.49頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.51/40（選択性補正込み）・能力順位 14.02/20（78R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.11/40（選択性補正込み）・能力順位 14.13/20（76R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 6,000円（9.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）16R・着順まで的中 3R／的中 30R のうち的中赤字 18R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 31.5%（同じ78Rの実績 61.1%）／券種別 EXACTA 38点 PFS 50.8%／TRIFECTA 80点 PFS 35.1%／TRIO 398点 PFS 64.9%／WIDE 128点 PFS 65.3%／WIN 4点 PFS 167.5%／荒れ度（発走前・1番人気オッズ）MID 37R PFS 47.2% 的中赤字 8/12／OPEN 3R PFS 0.0% 的中赤字 0/0／SOLID 33R PFS 83.9% 的中赤字 10/18／UNKNOWN 5R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 73R：実績 64.6% − ミラー 113.0% = Δ -48.4pt（95%区間 -128.4〜13.1、最高1R除き -49.0pt）／市場ミラー対象外 5/78R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:OHI_12 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）78R：PARTIAL 74R・UNKNOWN 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 14R、NO_PRE_RACE_ODDS_TRIFECTA 9R、NO_PRE_RACE_ODDS_TRIO 65R、NO_PRE_RACE_ODDS_WIDE 64R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 45,000円（9.9%）／保護層の資金比率 0.0（76R）／組だけ的中（三連単は外れ）12R・着順まで的中 29R／的中 44R のうち的中赤字 31R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 30.7%（同じ76Rの実績 67.8%）／券種別 EXACTA 1293点 PFS 91.5%／TRIFECTA 3101点 PFS 59.3%／TRIO 166点 PFS 42.5%／荒れ度（発走前・1番人気オッズ）MID 36R PFS 36.2% 的中赤字 15/19／OPEN 3R PFS 0.0% 的中赤字 0/0／SOLID 33R PFS 110.6% 的中赤字 15/23／UNKNOWN 4R PFS 49.9% 的中赤字 1/2／市場ミラーとの差 72R：実績 68.8% − ミラー 44.1% = Δ 24.7pt（95%区間 -9.8〜64.3、最高1R除き 13.5pt）／市場ミラー対象外 4/76R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）76R：COMPUTED 7R・PARTIAL 46R・UNKNOWN 23R、Q_min 平均 0.459・回収割れの決着を含む 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 69R、NO_PRE_RACE_ODDS_TRIFECTA 62R、NO_PRE_RACE_ODDS_TRIO 18R）
- PAPER 実着順の組の行き先（B1・証拠のみ、78R×3券種）：購入 25／予算で削除 0／予想で除外 77／未生成・券種なし 132／役割馬の行き先 {'PURCHASED': 234}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、76R×3券種）：購入 76／予算で削除 12／予想で除外 72／未生成・券種なし 68／役割馬の行き先 {'PURCHASED': 587, 'BUDGET_COMPRESSED': 210}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 30R／W外 48R、2着が P2 役割 12R）：STATIC 12/30（平均3.27位）／STYLE_COND 13/30（平均3.23位） 救済1・喪失0／MARKET_COND 6/29（平均3.14位） 救済1・喪失7
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 45R／W外 31R、2着が P2 役割 36R）：STATIC 38/45（平均3.04位）／STYLE_COND 39/45（平均2.89位） 救済1・喪失0／MARKET_COND 39/43（平均3.16位） 救済5・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 33 | 168,050 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 31 | 125,210 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 9 | 53,650 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 78 | 318,610 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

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

- 反省済みRace 1092／PAPER PFS 61.3%／正式推薦 PFS 66.0%
- 第一失敗：{'PREDICTION_ROLE_P2': 142, 'NONE': 143, 'PREDICTION_ROLE_W': 437, 'CAPITAL_EFFICIENCY': 354, 'TICKET_SELECTION': 11, 'WINNER_NOT_DISCOVERED': 2, 'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：18R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 107 | 102.6 | 60.1 | {'CAPITAL_EFFICIENCY': 45, 'PREDICTION_ROLE_W': 34, 'PREDICTION_ROLE_P2': 12, 'NONE': 16} |
| KOC | 83 | 50.6 | 72.2 | {'NONE': 16, 'CAPITAL_EFFICIENCY': 20, 'PREDICTION_ROLE_W': 40, 'PREDICTION_ROLE_P2': 6, 'W_WIDTH_OR_ROLE': 1} |
| KSM | 103 | 42.0 | 54.7 | {'CAPITAL_EFFICIENCY': 45, 'PREDICTION_ROLE_P2': 11, 'PREDICTION_ROLE_W': 33, 'NONE': 10, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 144 | 68.5 | 79.1 | {'CAPITAL_EFFICIENCY': 47, 'PREDICTION_ROLE_W': 54, 'PREDICTION_ROLE_P2': 23, 'NONE': 20} |
| NGY | 120 | 33.7 | 43.2 | {'PREDICTION_ROLE_W': 53, 'CAPITAL_EFFICIENCY': 41, 'PREDICTION_ROLE_P2': 15, 'NONE': 10, 'TICKET_SELECTION': 1} |
| OHI | 92 | 66.1 | 77.6 | {'PREDICTION_ROLE_W': 39, 'NONE': 14, 'CAPITAL_EFFICIENCY': 28, 'PREDICTION_ROLE_P2': 9, 'TICKET_SELECTION': 1, 'WINNER_NOT_DISCOVERED': 1} |
| SAG | 107 | 36.3 | 86.0 | {'NONE': 17, 'PREDICTION_ROLE_W': 41, 'PREDICTION_ROLE_P2': 21, 'CAPITAL_EFFICIENCY': 28} |
| SON | 156 | 62.8 | 83.3 | {'PREDICTION_ROLE_W': 69, 'PREDICTION_ROLE_P2': 15, 'CAPITAL_EFFICIENCY': 50, 'NONE': 19, 'TICKET_SELECTION': 2, 'W_WIDTH_OR_ROLE': 1} |
| URW | 60 | 31.1 | 21.6 | {'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 26, 'NONE': 2, 'PREDICTION_ROLE_P2': 12, 'TICKET_SELECTION': 2} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 1092 | 33.3% | 61.5% | 33.3% | 18.2% | 15.0% | 10.7% | 24.3% | 1.54 |
| 正式推薦 | 1086 | 32.5% | 59.8% | 59.8% | 79.0% | 100.0% | 65.2% | 28.3% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.9%、差+23.5）／P2 平均1.0頭 的中18.2%（無作為9.9%、差+8.4）／P3 平均1.0頭 的中15.0%（無作為9.9%、差+5.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.8%（無作為29.6%、差+30.2）／P2 平均6.0頭 的中79.0%（無作為59.0%、差+20.0）／P3 平均10.49頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.09/40（選択性補正込み）・能力順位 13.92/20（1092R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.02/40（選択性補正込み）・能力順位 13.8/20（1086R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 65,100円（7.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）239R・着順まで的中 31R／的中 425R のうち的中赤字 262R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 48.4%（同じ1092Rの実績 60.8%）／券種別 EXACTA 493点 PFS 70.9%（返還 100円・1R、返還後の有効投資 49,200円で PFS 71.0%）／TRIFECTA 872点 PFS 56.5%／TRIO 5638点 PFS 60.6%（返還 4,200円・14R、返還後の有効投資 559,600円で PFS 61.1%）／WIDE 1796点 PFS 59.6%（返還 1,200円・8R、返還後の有効投資 178,400円で PFS 60.0%）／WIN 83点 PFS 85.7%／荒れ度（発走前・1番人気オッズ）MID 504R PFS 59.9% 的中赤字 74/144／OPEN 57R PFS 60.1% 的中赤字 3/14／SOLID 493R PFS 64.0% 的中赤字 173/251／UNKNOWN 38R PFS 41.3% 的中赤字 12/16／市場ミラーとの差 1050R：実績 61.4% − ミラー 65.3% = Δ -3.9pt（95%区間 -19.2〜11.6、最高1R除き -7.5pt）／市場ミラー対象外 42/1092R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）516R：PARTIAL 498R・UNKNOWN 18R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 92R、NO_PRE_RACE_ODDS_TRIFECTA 51R、NO_PRE_RACE_ODDS_TRIO 503R、NO_PRE_RACE_ODDS_WIDE 424R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 138,000円（2.7%）／保護層の資金比率 0.0（1086R）／組だけ的中（三連単は外れ）173R・着順まで的中 288R／的中 553R のうち的中赤字 402R／損益分岐の倍率 平均 47.6倍／同じ点数を無作為に選んだ場合の期待PFS 49.3%（同じ1086Rの実績 65.6%）／券種別 EXACTA 16109点 PFS 75.6%（返還 4,600円・10R、返還後の有効投資 1,606,300円で PFS 75.8%）／TRIFECTA 34989点 PFS 60.6%（返還 15,100円・9R、返還後の有効投資 3,483,800円で PFS 60.9%）／TRIO 848点 PFS 82.0%（返還 1,300円・3R、返還後の有効投資 83,500円で PFS 83.3%）／荒れ度（発走前・1番人気オッズ）MID 501R PFS 56.0% 的中赤字 160/222／OPEN 57R PFS 111.3% 的中赤字 11/17／SOLID 493R PFS 75.1% 的中赤字 217/298／UNKNOWN 35R PFS 22.7% 的中赤字 14/16／市場ミラーとの差 1046R：実績 67.4% − ミラー 58.1% = Δ 9.3pt（95%区間 -7.2〜27.7、最高1R除き 4.8pt）／市場ミラー対象外 40/1086R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）510R：COMPUTED 7R・PARTIAL 416R・UNKNOWN 87R、Q_min 平均 0.459・回収割れの決着を含む 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 503R、NO_PRE_RACE_ODDS_TRIFECTA 496R、NO_PRE_RACE_ODDS_TRIO 81R）
- PAPER 実着順の組の行き先（B1・証拠のみ、1092R×3券種）：購入 362／予算で削除 0／予想で除外 1031／未生成・券種なし 1883／役割馬の行き先 {'PURCHASED': 3276}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、1086R×3券種）：購入 853／予算で削除 307／予想で除外 1099／未生成・券種なし 999／役割馬の行き先 {'BUDGET_COMPRESSED': 3839, 'PURCHASED': 7549}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 364R／W外 728R、2着が P2 役割 103R）：STATIC 103/364（平均3.46位）／STYLE_COND 98/364（平均3.46位） 救済10・喪失15／MARKET_COND 112/353（平均2.97位） 救済66・喪失54
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 649R／W外 437R、2着が P2 役割 507R）：STATIC 553/649（平均3.49位）／STYLE_COND 553/649（平均3.47位） 救済7・喪失7／MARKET_COND 558/627（平均3.02位） 救済63・喪失40

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 442 | 1,920,610 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 402 | 1,281,140 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 143 | 695,010 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 14 | 37,480 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 1092 | 3,750,140 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 20 | 65,600 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
