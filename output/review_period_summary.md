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

- 反省済みRace 179／PAPER PFS 87.4%／正式推薦 PFS 53.0%
- 第一失敗：{'PREDICTION_ROLE_W': 70, 'CAPITAL_EFFICIENCY': 58, 'NONE': 24, 'PREDICTION_ROLE_P2': 18, 'TICKET_SELECTION': 6, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 48 | 148.1 | 70.0 | {'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 12, 'NONE': 10, 'PREDICTION_ROLE_P2': 7, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 23 | 81.1 | 64.4 | {'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 4, 'NONE': 4, 'CAPITAL_EFFICIENCY': 7} |
| KSM | 40 | 24.7 | 26.9 | {'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_W': 14, 'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 36 | 90.8 | 90.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 10, 'NONE': 6} |
| SON | 32 | 78.2 | 21.1 | {'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_W': 17, 'NONE': 2, 'TICKET_SELECTION': 1, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 179 | 38.5% | 63.1% | 38.5% | 17.9% | 15.1% | 11.2% | 24.0% | 1.53 |
| 正式推薦 | 175 | 33.1% | 60.0% | 60.0% | 80.0% | 100.0% | 60.0% | 18.9% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.5%（無作為10.5%、差+28.1）／P2 平均1.0頭 的中17.9%（無作為10.5%、差+7.4）／P3 平均1.0頭 的中15.1%（無作為10.5%、差+4.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為31.4%、差+28.6）／P2 平均5.99頭 的中80.0%（無作為62.8%、差+17.2）／P3 平均9.91頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.44/40（選択性補正込み）・能力順位 13.74/20（179R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.41/40（選択性補正込み）・能力順位 13.54/20（175R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 10,100円（7.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）38R・着順まで的中 5R／的中 76R のうち的中赤字 48R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 42.2%（同じ179Rの実績 87.1%）／券種別 EXACTA 83点 PFS 98.4%／TRIFECTA 136点 PFS 77.0%／TRIO 919点 PFS 84.9%（返還 600円・2R、返還後の有効投資 91,300円で PFS 85.4%）／WIDE 291点 PFS 94.6%／WIN 16点 PFS 103.1%／荒れ度（発走前・1番人気オッズ）MID 67R PFS 113.8% 的中赤字 8/18／OPEN 11R PFS 129.8% 的中赤字 1/4／SOLID 87R PFS 65.6% 的中赤字 34/46／UNKNOWN 14R PFS 84.7% 的中赤字 5/8／市場ミラーとの差 164R：実績 86.9% − ミラー 64.5% = Δ 22.4pt（95%区間 -27.4〜89.1、最高1R除き -0.8pt）／市場ミラー対象外 15/179R（2026-12-14:MIZ_01 NOT_RECORDED、2026-12-14:MIZ_02 NOT_RECORDED、2026-12-15:MIZ_01 NOT_RECORDED、2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY、2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）59R：PARTIAL 56R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 13R、NO_PRE_RACE_ODDS_TRIFECTA 9R、NO_PRE_RACE_ODDS_TRIO 59R、NO_PRE_RACE_ODDS_WIDE 46R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（175R）／組だけ的中（三連単は外れ）11R・着順まで的中 33R／的中 81R のうち的中赤字 58R／損益分岐の倍率 平均 32.6倍／同じ点数を無作為に選んだ場合の期待PFS 42.0%（同じ175Rの実績 52.9%）／券種別 EXACTA 2229点 PFS 61.8%（返還 500円・1R、返還後の有効投資 222,400円で PFS 61.9%）／TRIFECTA 3489点 PFS 47.2%（返還 1,000円・1R、返還後の有効投資 347,900円で PFS 47.3%）／荒れ度（発走前・1番人気オッズ）MID 65R PFS 56.0% 的中赤字 16/24／OPEN 11R PFS 30.7% 的中赤字 2/3／SOLID 87R PFS 62.0% 的中赤字 34/48／UNKNOWN 12R PFS 12.1% 的中赤字 6/6／市場ミラーとの差 162R：実績 57.6% − ミラー 59.0% = Δ -1.4pt（95%区間 -31.3〜29.8、最高1R除き -9.2pt）／市場ミラー対象外 13/175R（2026-12-14:MIZ_01 NOT_RECORDED、2026-12-14:MIZ_02 NOT_RECORDED、2026-12-15:MIZ_01 NOT_RECORDED、2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）55R：PARTIAL 55R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 55R、NO_PRE_RACE_ODDS_TRIFECTA 55R）
- PAPER 実着順の組の行き先（B1・証拠のみ、179R×3券種）：購入 58／予算で削除 0／予想で除外 171／未生成・券種なし 308／役割馬の行き先 {'PURCHASED': 537}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、175R×3券種）：購入 114／予算で削除 64／予想で除外 176／未生成・券種なし 171／役割馬の行き先 {'PURCHASED': 1072, 'BUDGET_COMPRESSED': 662}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 69R／W外 110R、2着が P2 役割 17R）：STATIC 17/69（平均3.28位）／STYLE_COND 13/69（平均3.41位） 救済1・喪失5／MARKET_COND 22/63（平均2.86位） 救済14・喪失6
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 105R／W外 70R、2着が P2 役割 87R）：STATIC 94/105（平均3.25位）／STYLE_COND 93/105（平均3.19位） 救済1・喪失2／MARKET_COND 91/98（平均2.81位） 救済10・喪失7

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 73 | 235,600 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 58 | 122,120 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 19 | 54,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 6 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 179 | 429,720 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,800 | SINGLE_OR_FEW (過大評価しない) |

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

- 反省済みRace 635／PAPER PFS 65.2%／正式推薦 PFS 71.5%
- 第一失敗：{'PREDICTION_ROLE_P2': 78, 'NONE': 96, 'PREDICTION_ROLE_W': 242, 'CAPITAL_EFFICIENCY': 209, 'TICKET_SELECTION': 7, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 48 | 148.1 | 70.0 | {'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 12, 'NONE': 10, 'PREDICTION_ROLE_P2': 7, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 66 | 77.3 | 51.1 | {'CAPITAL_EFFICIENCY': 32, 'PREDICTION_ROLE_W': 19, 'PREDICTION_ROLE_P2': 5, 'NONE': 10} |
| KOC | 39 | 41.2 | 114.0 | {'NONE': 10, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 18, 'PREDICTION_ROLE_P2': 4} |
| KSM | 76 | 42.7 | 52.9 | {'CAPITAL_EFFICIENCY': 34, 'PREDICTION_ROLE_P2': 7, 'PREDICTION_ROLE_W': 24, 'NONE': 7, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 84 | 86.5 | 98.4 | {'CAPITAL_EFFICIENCY': 27, 'PREDICTION_ROLE_W': 31, 'PREDICTION_ROLE_P2': 13, 'NONE': 13} |
| NGY | 60 | 34.5 | 50.8 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 21, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'TICKET_SELECTION': 1} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 50 | 29.4 | 56.3 | {'NONE': 11, 'PREDICTION_ROLE_W': 19, 'PREDICTION_ROLE_P2': 8, 'CAPITAL_EFFICIENCY': 12} |
| SON | 104 | 63.7 | 101.4 | {'PREDICTION_ROLE_W': 49, 'PREDICTION_ROLE_P2': 12, 'CAPITAL_EFFICIENCY': 29, 'NONE': 12, 'TICKET_SELECTION': 1, 'W_WIDTH_OR_ROLE': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 635 | 35.0% | 62.7% | 35.0% | 18.0% | 15.1% | 10.7% | 25.8% | 1.55 |
| 正式推薦 | 631 | 33.1% | 61.6% | 61.6% | 79.7% | 100.0% | 68.1% | 28.1% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.0%（無作為9.9%、差+25.0）／P2 平均1.0頭 的中18.0%（無作為9.9%、差+8.0）／P3 平均1.0頭 的中15.1%（無作為9.9%、差+5.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.6%（無作為29.8%、差+31.8）／P2 平均5.99頭 的中79.7%（無作為59.5%、差+20.2）／P3 平均10.42頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.28/40（選択性補正込み）・能力順位 13.95/20（635R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.1/40（選択性補正込み）・能力順位 13.79/20（631R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 39,400円（7.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）147R・着順まで的中 18R／的中 260R のうち的中赤字 164R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 47.3%（同じ635Rの実績 64.9%）／券種別 EXACTA 292点 PFS 76.7%／TRIFECTA 528点 PFS 54.7%／TRIO 3272点 PFS 65.1%（返還 1,200円・4R、返還後の有効投資 326,000円で PFS 65.4%）／WIDE 1040点 PFS 65.1%（返還 200円・1R、返還後の有効投資 103,800円で PFS 65.3%）／WIN 47点 PFS 83.4%／荒れ度（発走前・1番人気オッズ）MID 288R PFS 73.6% 的中赤字 38/82／OPEN 27R PFS 94.5% 的中赤字 2/9／SOLID 294R PFS 57.1% 的中赤字 114/156／UNKNOWN 26R PFS 51.1% 的中赤字 10/13／市場ミラーとの差 605R：実績 65.2% − ミラー 65.6% = Δ -0.4pt（95%区間 -23.0〜23.0、最高1R除き -6.6pt）／市場ミラー対象外 30/635R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）59R：PARTIAL 56R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 13R、NO_PRE_RACE_ODDS_TRIFECTA 9R、NO_PRE_RACE_ODDS_TRIO 59R、NO_PRE_RACE_ODDS_WIDE 46R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（631R）／組だけ的中（三連単は外れ）88R・着順まで的中 177R／的中 340R のうち的中赤字 239R／損益分岐の倍率 平均 45.7倍／同じ点数を無作為に選んだ場合の期待PFS 51.0%（同じ631Rの実績 71.3%）／券種別 EXACTA 9440点 PFS 78.0%（返還 500円・1R、返還後の有効投資 943,500円で PFS 78.0%）／TRIFECTA 19466点 PFS 68.1%（返還 1,000円・1R、返還後の有効投資 1,945,600円で PFS 68.1%）／荒れ度（発走前・1番人気オッズ）MID 286R PFS 58.2% 的中赤字 95/135／OPEN 27R PFS 240.8% 的中赤字 7/12／SOLID 294R PFS 76.2% 的中赤字 128/183／UNKNOWN 24R PFS 17.4% 的中赤字 9/10／市場ミラーとの差 602R：実績 74.2% − ミラー 58.7% = Δ 15.4pt（95%区間 -5.8〜38.4、最高1R除き 8.7pt）／市場ミラー対象外 29/631R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）55R：PARTIAL 55R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 55R、NO_PRE_RACE_ODDS_TRIFECTA 55R）
- PAPER 実着順の組の行き先（B1・証拠のみ、635R×3券種）：購入 219／予算で削除 0／予想で除外 595／未生成・券種なし 1091／役割馬の行き先 {'PURCHASED': 1905}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、631R×3券種）：購入 509／予算で削除 188／予想で除外 596／未生成・券種なし 600／役割馬の行き先 {'BUDGET_COMPRESSED': 2252, 'PURCHASED': 4322}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 222R／W外 413R、2着が P2 役割 60R）：STATIC 60/222（平均3.3位）／STYLE_COND 58/222（平均3.33位） 救済7・喪失9／MARKET_COND 72/213（平均2.86位） 救済46・喪失31
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 389R／W外 242R、2着が P2 役割 311R）：STATIC 340/389（平均3.4位）／STYLE_COND 339/389（平均3.38位） 救済4・喪失5／MARKET_COND 340/373（平均2.92位） 救済34・喪失22

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 245 | 980,960 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 239 | 763,130 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 79 | 375,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 7 | 21,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 635 | 2,029,430 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 10 | 36,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
