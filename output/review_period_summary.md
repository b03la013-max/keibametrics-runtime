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

- 反省済みRace 255／PAPER PFS 80.9%／正式推薦 PFS 52.4%
- 第一失敗：{'PREDICTION_ROLE_W': 101, 'CAPITAL_EFFICIENCY': 87, 'NONE': 32, 'PREDICTION_ROLE_P2': 26, 'TICKET_SELECTION': 6, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 23 | 81.1 | 64.4 | {'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 4, 'NONE': 4, 'CAPITAL_EFFICIENCY': 7} |
| KOC | 22 | 77.5 | 58.7 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 10, 'NONE': 3, 'PREDICTION_ROLE_P2': 1} |
| KSM | 44 | 34.8 | 45.9 | {'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_W': 16, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 48 | 75.8 | 77.4 | {'PREDICTION_ROLE_W': 20, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 15, 'NONE': 7} |
| SAG | 22 | 66.7 | 37.1 | {'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 9, 'NONE': 2} |
| SON | 36 | 69.8 | 33.9 | {'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 17, 'NONE': 3, 'TICKET_SELECTION': 1, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 255 | 36.1% | 61.6% | 36.1% | 18.0% | 15.3% | 11.8% | 23.5% | 1.52 |
| 正式推薦 | 251 | 33.5% | 59.8% | 59.8% | 81.3% | 100.0% | 60.6% | 23.9% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.1%（無作為10.3%、差+25.8）／P2 平均1.0頭 的中18.0%（無作為10.3%、差+7.8）／P3 平均1.0頭 的中15.3%（無作為10.3%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.8%（無作為30.8%、差+28.9）／P2 平均6.0頭 的中81.3%（無作為61.6%、差+19.7）／P3 平均10.08頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.18/40（選択性補正込み）・能力順位 13.74/20（255R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.72/40（選択性補正込み）・能力順位 13.66/20（251R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 14,800円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）53R・着順まで的中 7R／的中 104R のうち的中赤字 63R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 40.4%（同じ255Rの実績 80.7%）／券種別 EXACTA 129点 PFS 80.2%／TRIFECTA 200点 PFS 80.0%／TRIO 1311点 PFS 80.5%（返還 600円・2R、返還後の有効投資 130,500円で PFS 80.9%）／WIDE 405点 PFS 81.4%／WIN 27点 PFS 88.9%／荒れ度（発走前・1番人気オッズ）MID 110R PFS 85.0% 的中赤字 15/31／OPEN 18R PFS 98.8% 的中赤字 1/6／SOLID 112R PFS 75.9% 的中赤字 42/59／UNKNOWN 15R PFS 74.8% 的中赤字 5/8／市場ミラーとの差 239R：実績 80.8% − ミラー 62.0% = Δ 18.8pt（95%区間 -17.1〜65.2、最高1R除き 3.0pt）／市場ミラー対象外 16/255R（2026-12-14:MIZ_01 NOT_RECORDED、2026-12-14:MIZ_02 NOT_RECORDED、2026-12-15:MIZ_01 NOT_RECORDED、2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY、2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）135R：PARTIAL 131R・UNKNOWN 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 32R、NO_PRE_RACE_ODDS_TRIFECTA 17R、NO_PRE_RACE_ODDS_TRIO 135R、NO_PRE_RACE_ODDS_WIDE 103R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（251R）／組だけ的中（三連単は外れ）25R・着順まで的中 60R／的中 121R のうち的中赤字 89R／損益分岐の倍率 平均 40.8倍／同じ点数を無作為に選んだ場合の期待PFS 38.2%（同じ251Rの実績 52.2%）／券種別 EXACTA 3381点 PFS 57.8%（返還 800円・2R、返還後の有効投資 337,300円で PFS 58.0%）／TRIFECTA 6897点 PFS 49.5%（返還 2,400円・2R、返還後の有効投資 687,300円で PFS 49.6%）／荒れ度（発走前・1番人気オッズ）MID 108R PFS 50.3% 的中赤字 31/45／OPEN 18R PFS 17.7% 的中赤字 3/4／SOLID 112R PFS 67.0% 的中赤字 49/66／UNKNOWN 13R PFS 11.0% 的中赤字 6/6／市場ミラーとの差 237R：実績 55.0% − ミラー 74.7% = Δ -19.6pt（95%区間 -52.9〜8.1、最高1R除き -23.8pt）／市場ミラー対象外 14/251R（2026-12-14:MIZ_01 NOT_RECORDED、2026-12-14:MIZ_02 NOT_RECORDED、2026-12-15:MIZ_01 NOT_RECORDED、2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）131R：PARTIAL 128R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 131R、NO_PRE_RACE_ODDS_TRIFECTA 131R）
- PAPER 実着順の組の行き先（B1・証拠のみ、255R×3券種）：購入 82／予算で削除 0／予想で除外 250／未生成・券種なし 433／役割馬の行き先 {'PURCHASED': 765}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、251R×3券種）：購入 179／予算で削除 77／予想で除外 252／未生成・券種なし 245／役割馬の行き先 {'PURCHASED': 1638, 'BUDGET_COMPRESSED': 893}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 92R／W外 163R、2着が P2 役割 22R）：STATIC 22/92（平均3.38位）／STYLE_COND 18/92（平均3.5位） 救済1・喪失5／MARKET_COND 28/86（平均2.86位） 救済17・喪失8
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 150R／W外 101R、2着が P2 役割 124R）：STATIC 134/150（平均3.25位）／STYLE_COND 133/150（平均3.25位） 救済1・喪失2／MARKET_COND 132/143（平均2.85位） 救済13・喪失9

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 104 | 412,860 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 89 | 222,340 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 27 | 96,460 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 6 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 255 | 745,940 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 15,800 | RECURRING |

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

- 反省済みRace 711／PAPER PFS 65.3%／正式推薦 PFS 68.8%
- 第一失敗：{'PREDICTION_ROLE_P2': 86, 'NONE': 104, 'PREDICTION_ROLE_W': 273, 'CAPITAL_EFFICIENCY': 238, 'TICKET_SELECTION': 7, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 66 | 77.3 | 51.1 | {'CAPITAL_EFFICIENCY': 32, 'PREDICTION_ROLE_W': 19, 'PREDICTION_ROLE_P2': 5, 'NONE': 10} |
| KOC | 61 | 53.9 | 89.1 | {'NONE': 13, 'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_W': 28, 'PREDICTION_ROLE_P2': 5} |
| KSM | 80 | 47.3 | 59.4 | {'CAPITAL_EFFICIENCY': 34, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 26, 'NONE': 8, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 96 | 79.4 | 92.1 | {'CAPITAL_EFFICIENCY': 32, 'PREDICTION_ROLE_W': 36, 'PREDICTION_ROLE_P2': 14, 'NONE': 14} |
| NGY | 60 | 34.5 | 50.8 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 21, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'TICKET_SELECTION': 1} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 72 | 40.2 | 49.3 | {'NONE': 13, 'PREDICTION_ROLE_W': 26, 'PREDICTION_ROLE_P2': 12, 'CAPITAL_EFFICIENCY': 21} |
| SON | 108 | 61.6 | 101.1 | {'PREDICTION_ROLE_W': 49, 'PREDICTION_ROLE_P2': 12, 'CAPITAL_EFFICIENCY': 32, 'NONE': 13, 'TICKET_SELECTION': 1, 'W_WIDTH_OR_ROLE': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 711 | 34.5% | 62.2% | 34.5% | 18.0% | 15.2% | 11.0% | 25.5% | 1.54 |
| 正式推薦 | 707 | 33.2% | 61.4% | 61.4% | 80.2% | 100.0% | 67.5% | 28.9% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.5%（無作為9.9%、差+24.5）／P2 平均1.0頭 的中18.0%（無作為9.9%、差+8.1）／P3 平均1.0頭 的中15.2%（無作為9.9%、差+5.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.4%（無作為29.8%、差+31.6）／P2 平均5.99頭 的中80.2%（無作為59.4%、差+20.8）／P3 平均10.43頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.21/40（選択性補正込み）・能力順位 13.93/20（711R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.13/40（選択性補正込み）・能力順位 13.81/20（707R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 44,100円（7.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）162R・着順まで的中 20R／的中 288R のうち的中赤字 179R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 46.2%（同じ711Rの実績 65.0%）／券種別 EXACTA 338点 PFS 72.8%／TRIFECTA 592点 PFS 58.1%／TRIO 3664点 PFS 65.7%（返還 1,200円・4R、返還後の有効投資 365,200円で PFS 65.9%）／WIDE 1154点 PFS 63.4%（返還 200円・1R、返還後の有効投資 115,200円で PFS 63.5%）／WIN 58点 PFS 80.5%／荒れ度（発走前・1番人気オッズ）MID 331R PFS 69.3% 的中赤字 45/95／OPEN 34R PFS 85.2% 的中赤字 2/11／SOLID 319R PFS 61.4% 的中赤字 122/169／UNKNOWN 27R PFS 47.9% 的中赤字 10/13／市場ミラーとの差 680R：実績 65.5% − ミラー 64.6% = Δ 0.9pt（95%区間 -18.9〜21.8、最高1R除き -4.6pt）／市場ミラー対象外 31/711R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）135R：PARTIAL 131R・UNKNOWN 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 32R、NO_PRE_RACE_ODDS_TRIFECTA 17R、NO_PRE_RACE_ODDS_TRIO 135R、NO_PRE_RACE_ODDS_WIDE 103R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（707R）／組だけ的中（三連単は外れ）102R・着順まで的中 204R／的中 380R のうち的中赤字 270R／損益分岐の倍率 平均 47.2倍／同じ点数を無作為に選んだ場合の期待PFS 48.6%（同じ707Rの実績 68.6%）／券種別 EXACTA 10592点 PFS 75.0%（返還 800円・2R、返還後の有効投資 1,058,400円で PFS 75.0%）／TRIFECTA 22874点 PFS 65.7%（返還 2,400円・2R、返還後の有効投資 2,285,000円で PFS 65.7%）／荒れ度（発走前・1番人気オッズ）MID 329R PFS 56.2% 的中赤字 110/156／OPEN 34R PFS 174.8% 的中赤字 8/13／SOLID 319R PFS 76.2% 的中赤字 143/201／UNKNOWN 25R PFS 16.6% 的中赤字 9/10／市場ミラーとの差 677R：実績 71.0% − ミラー 63.5% = Δ 7.6pt（95%区間 -11.4〜28.8、最高1R除き 1.7pt）／市場ミラー対象外 30/707R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）131R：PARTIAL 128R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 131R、NO_PRE_RACE_ODDS_TRIFECTA 131R）
- PAPER 実着順の組の行き先（B1・証拠のみ、711R×3券種）：購入 243／予算で削除 0／予想で除外 674／未生成・券種なし 1216／役割馬の行き先 {'PURCHASED': 2133}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、707R×3券種）：購入 574／予算で削除 201／予想で除外 672／未生成・券種なし 674／役割馬の行き先 {'BUDGET_COMPRESSED': 2483, 'PURCHASED': 4888}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 245R／W外 466R、2着が P2 役割 65R）：STATIC 65/245（平均3.33位）／STYLE_COND 63/245（平均3.38位） 救済7・喪失9／MARKET_COND 78/236（平均2.86位） 救済49・喪失33
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 434R／W外 273R、2着が P2 役割 348R）：STATIC 380/434（平均3.38位）／STYLE_COND 379/434（平均3.38位） 救済4・喪失5／MARKET_COND 381/418（平均2.92位） 救済37・喪失24

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 276 | 1,158,220 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 270 | 863,350 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 87 | 417,460 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 7 | 21,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 711 | 2,345,650 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 12 | 47,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
