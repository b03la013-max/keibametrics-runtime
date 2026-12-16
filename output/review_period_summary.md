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

- 反省済みRace 104／PAPER PFS 50.1%／正式推薦 PFS 70.6%
- 第一失敗：{'PREDICTION_ROLE_W': 43, 'CAPITAL_EFFICIENCY': 30, 'NONE': 17, 'PREDICTION_ROLE_P2': 13, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 24 | 21.5 | 73.4 | {'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 5, 'NONE': 6, 'PREDICTION_ROLE_P2': 4} |
| KNZ | 23 | 81.1 | 64.4 | {'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 4, 'NONE': 4, 'CAPITAL_EFFICIENCY': 7} |
| KSM | 18 | 24.0 | 33.0 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 8, 'NONE': 1, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 31 | 53.4 | 99.7 | {'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 8, 'NONE': 5} |
| SON | 8 | 91.1 | 49.2 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 104 | 36.5% | 61.5% | 36.5% | 19.2% | 15.4% | 8.7% | 20.2% | 1.5 |
| 正式推薦 | 104 | 30.8% | 58.7% | 58.7% | 78.8% | 100.0% | 58.7% | 17.3% | 1.55 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.5%（無作為10.3%、差+26.2）／P2 平均1.0頭 的中19.2%（無作為10.3%、差+8.9）／P3 平均1.0頭 的中15.4%（無作為10.3%、差+5.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.7%（無作為31.0%、差+27.7）／P2 平均6.0頭 的中78.8%（無作為61.9%、差+16.9）／P3 平均9.99頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.09/40（選択性補正込み）・能力順位 13.62/20（104R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.46/40（選択性補正込み）・能力順位 13.57/20（104R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,800円（5.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）19R・着順まで的中 2R／的中 39R のうち的中赤字 25R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 36.4%（同じ104Rの実績 50.0%）／券種別 EXACTA 38点 PFS 128.9%／TRIFECTA 64点 PFS 94.8%／TRIO 532点 PFS 40.4%（返還 300円・1R、返還後の有効投資 52,900円で PFS 40.6%）／WIDE 178点 PFS 43.1%／WIN 7点 PFS 112.9%／荒れ度（発走前・1番人気オッズ）MID 40R PFS 29.9% 的中赤字 4/8／OPEN 5R PFS 18.5% 的中赤字 0/1／SOLID 55R PFS 67.4% 的中赤字 20/29／UNKNOWN 4R PFS 22.1% 的中赤字 1/1／市場ミラーとの差 99R：実績 49.6% − ミラー 56.4% = Δ -6.9pt（95%区間 -32.9〜23.1、最高1R除き -15.6pt）／市場ミラー対象外 5/104R（2026-12-14:MIZ_01 NOT_RECORDED、2026-12-14:MIZ_02 NOT_RECORDED、2026-12-15:MIZ_01 NOT_RECORDED、2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（104R）／組だけ的中（三連単は外れ）6R・着順まで的中 18R／的中 47R のうち的中赤字 30R／損益分岐の倍率 平均 29.9倍／同じ点数を無作為に選んだ場合の期待PFS 32.4%（同じ104Rの実績 70.2%）／券種別 EXACTA 1332点 PFS 70.6%（返還 500円・1R、返還後の有効投資 132,700円で PFS 70.9%）／TRIFECTA 1788点 PFS 70.0%（返還 1,000円・1R、返還後の有効投資 177,800円で PFS 70.4%）／荒れ度（発走前・1番人気オッズ）MID 40R PFS 67.8% 的中赤字 9/15／OPEN 5R PFS 16.7% 的中赤字 1/1／SOLID 55R PFS 80.8% 的中赤字 18/29／UNKNOWN 4R PFS 25.2% 的中赤字 2/2／市場ミラーとの差 99R：実績 72.8% − ミラー 66.4% = Δ 6.4pt（95%区間 -42.9〜53.4、最高1R除き -7.1pt）／市場ミラー対象外 5/104R（2026-12-14:MIZ_01 NOT_RECORDED、2026-12-14:MIZ_02 NOT_RECORDED、2026-12-15:MIZ_01 NOT_RECORDED、2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、104R×3券種）：購入 28／予算で削除 0／予想で除外 99／未生成・券種なし 185／役割馬の行き先 {'PURCHASED': 312}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、104R×3券種）：購入 65／予算で削除 33／予想で除外 112／未生成・券種なし 102／役割馬の行き先 {'PURCHASED': 627, 'BUDGET_COMPRESSED': 412}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 38R／W外 66R、2着が P2 役割 9R）：STATIC 9/38（平均3.45位）／STYLE_COND 7/38（平均3.58位） 救済1・喪失3／MARKET_COND 12/36（平均2.92位） 救済7・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 61R／W外 43R、2着が P2 役割 48R）：STATIC 53/61（平均3.51位）／STYLE_COND 51/61（平均3.44位） 救済0・喪失2／MARKET_COND 53/58（平均2.9位） 救済7・喪失5

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 43 | 127,500 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 30 | 52,480 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 13 | 39,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 104 | 221,980 | RECURRING |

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

- 反省済みRace 560／PAPER PFS 55.4%／正式推薦 PFS 75.4%
- 第一失敗：{'PREDICTION_ROLE_P2': 73, 'NONE': 89, 'PREDICTION_ROLE_W': 215, 'CAPITAL_EFFICIENCY': 181, 'TICKET_SELECTION': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 24 | 21.5 | 73.4 | {'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 5, 'NONE': 6, 'PREDICTION_ROLE_P2': 4} |
| KNZ | 66 | 77.3 | 51.1 | {'CAPITAL_EFFICIENCY': 32, 'PREDICTION_ROLE_W': 19, 'PREDICTION_ROLE_P2': 5, 'NONE': 10} |
| KOC | 39 | 41.2 | 114.0 | {'NONE': 10, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 18, 'PREDICTION_ROLE_P2': 4} |
| KSM | 54 | 50.9 | 62.5 | {'CAPITAL_EFFICIENCY': 22, 'PREDICTION_ROLE_P2': 7, 'PREDICTION_ROLE_W': 18, 'NONE': 6, 'TICKET_SELECTION': 1} |
| MIZ | 79 | 71.2 | 101.0 | {'CAPITAL_EFFICIENCY': 25, 'PREDICTION_ROLE_W': 30, 'PREDICTION_ROLE_P2': 12, 'NONE': 12} |
| NGY | 60 | 34.5 | 50.8 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 21, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'TICKET_SELECTION': 1} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 50 | 29.4 | 56.3 | {'NONE': 11, 'PREDICTION_ROLE_W': 19, 'PREDICTION_ROLE_P2': 8, 'CAPITAL_EFFICIENCY': 12} |
| SON | 80 | 60.6 | 121.8 | {'PREDICTION_ROLE_W': 36, 'PREDICTION_ROLE_P2': 11, 'CAPITAL_EFFICIENCY': 22, 'NONE': 11} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 560 | 34.1% | 62.3% | 34.1% | 18.2% | 15.2% | 10.2% | 25.4% | 1.55 |
| 正式推薦 | 560 | 32.7% | 61.6% | 61.6% | 79.5% | 100.0% | 68.9% | 28.9% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.1%（無作為9.8%、差+24.3）／P2 平均1.0頭 的中18.2%（無作為9.8%、差+8.4）／P3 平均1.0頭 的中15.2%（無作為9.8%、差+5.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.6%（無作為29.5%、差+32.1）／P2 平均5.99頭 的中79.5%（無作為58.9%、差+20.5）／P3 平均10.5頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.2/40（選択性補正込み）・能力順位 13.95/20（560R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.19/40（選択性補正込み）・能力順位 13.83/20（560R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 34,100円（7.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）128R・着順まで的中 15R／的中 223R のうち的中赤字 141R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 47.0%（同じ560Rの実績 55.2%）／券種別 EXACTA 247点 PFS 77.5%／TRIFECTA 456点 PFS 53.7%／TRIO 2885点 PFS 54.3%（返還 900円・3R、返還後の有効投資 287,600円で PFS 54.5%）／WIDE 927点 PFS 51.7%（返還 200円・1R、返還後の有効投資 92,500円で PFS 51.8%）／WIN 38点 PFS 80.5%／荒れ度（発走前・1番人気オッズ）MID 261R PFS 56.7% 的中赤字 34/72／OPEN 21R PFS 56.7% 的中赤字 1/6／SOLID 262R PFS 56.4% 的中赤字 100/139／UNKNOWN 16R PFS 18.1% 的中赤字 6/6／市場ミラーとの差 540R：実績 55.9% − ミラー 64.3% = Δ -8.3pt（95%区間 -29.7〜11.4、最高1R除き -11.3pt）／市場ミラー対象外 20/560R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（560R）／組だけ的中（三連単は外れ）83R・着順まで的中 162R／的中 306R のうち的中赤字 211R／損益分岐の倍率 平均 46.9倍／同じ点数を無作為に選んだ場合の期待PFS 50.8%（同じ560Rの実績 75.2%）／券種別 EXACTA 8543点 PFS 81.1%（返還 500円・1R、返還後の有効投資 853,800円で PFS 81.1%）／TRIFECTA 17765点 PFS 72.4%（返還 1,000円・1R、返還後の有効投資 1,775,500円で PFS 72.4%）／荒れ度（発走前・1番人気オッズ）MID 261R PFS 59.5% 的中赤字 88/126／OPEN 21R PFS 289.6% 的中赤字 6/10／SOLID 262R PFS 80.0% 的中赤字 112/164／UNKNOWN 16R PFS 22.3% 的中赤字 5/6／市場ミラーとの差 539R：実績 77.3% − ミラー 59.6% = Δ 17.8pt（95%区間 -4.4〜42.0、最高1R除き 10.5pt）／市場ミラー対象外 21/560R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）
- PAPER 実着順の組の行き先（B1・証拠のみ、560R×3券種）：購入 189／予算で削除 0／予想で除外 523／未生成・券種なし 968／役割馬の行き先 {'PURCHASED': 1680}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、560R×3券種）：購入 460／予算で削除 157／予想で除外 532／未生成・券種なし 531／役割馬の行き先 {'BUDGET_COMPRESSED': 2002, 'PURCHASED': 3877}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 191R／W外 369R、2着が P2 役割 52R）：STATIC 52/191（平均3.34位）／STYLE_COND 52/191（平均3.36位） 救済7・喪失7／MARKET_COND 62/186（平均2.88位） 救済39・喪失28
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 345R／W外 215R、2着が P2 役割 272R）：STATIC 299/345（平均3.47位）／STYLE_COND 297/345（平均3.45位） 救済3・喪失5／MARKET_COND 302/333（平均2.95位） 救済31・喪失20

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 215 | 872,860 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 211 | 693,490 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 73 | 360,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 560 | 1,821,690 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 9 | 32,010 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
