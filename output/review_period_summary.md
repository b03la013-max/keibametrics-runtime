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
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 19,100円（8.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）62R・着順まで的中 9R／的中 100R のうち的中赤字 62R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 50.2%（同じ282Rの実績 44.6%）／券種別 EXACTA 130点 PFS 43.5%／TRIFECTA 256点 PFS 40.5%／TRIO 1457点 PFS 41.4%（返還 600円・2R、返還後の有効投資 145,100円で PFS 41.6%）／WIDE 466点 PFS 56.5%（返還 200円・1R、返還後の有効投資 46,400円で PFS 56.7%）／WIN 17点 PFS 55.9%／荒れ度（発走前・1番人気オッズ）MID 144R PFS 37.4% 的中赤字 13/31／OPEN 12R PFS 73.1% 的中赤字 1/4／SOLID 120R PFS 51.8% 的中赤字 47/64／UNKNOWN 6R PFS 5.9% 的中赤字 1/1／市場ミラーとの差 276R：実績 45.7% − ミラー 73.7% = Δ -28.0pt（95%区間 -64.0〜0.5、最高1R除き -31.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（282R）／組だけ的中（三連単は外れ）36R・着順まで的中 84R／的中 141R のうち的中赤字 92R／損益分岐の倍率 平均 45.0倍／同じ点数を無作為に選んだ場合の期待PFS 50.8%（同じ282Rの実績 69.5%）／券種別 EXACTA 4067点 PFS 75.2%／TRIFECTA 8683点 PFS 66.8%／荒れ度（発走前・1番人気オッズ）MID 144R PFS 54.0% 的中赤字 35/55／OPEN 12R PFS 129.4% 的中赤字 4/7／SOLID 120R PFS 88.3% 的中赤字 52/78／UNKNOWN 6R PFS 2.4% 的中赤字 1/1／市場ミラーとの差 276R：実績 71.1% − ミラー 69.9% = Δ 1.2pt（95%区間 -26.1〜30.1、最高1R除き -6.9pt）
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

- 反省済みRace 55／PAPER PFS 52.9%／正式推薦 PFS 92.7%
- 第一失敗：{'PREDICTION_ROLE_W': 26, 'CAPITAL_EFFICIENCY': 13, 'NONE': 11, 'PREDICTION_ROLE_P2': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 13 | 28.5 | 82.2 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 2, 'NONE': 4} |
| KNZ | 13 | 53.9 | 76.0 | {'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1, 'NONE': 3, 'CAPITAL_EFFICIENCY': 3} |
| KSM | 8 | 23.3 | 58.9 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| MIZ | 21 | 75.5 | 122.3 | {'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 5, 'NONE': 3} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 55 | 36.4% | 61.8% | 36.4% | 20.0% | 20.0% | 12.7% | 21.8% | 1.45 |
| 正式推薦 | 55 | 36.4% | 52.7% | 52.7% | 83.6% | 100.0% | 52.7% | 16.4% | 1.44 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.4%（無作為10.3%、差+26.0）／P2 平均1.0頭 的中20.0%（無作為10.3%、差+9.7）／P3 平均1.0頭 的中20.0%（無作為10.3%、差+9.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中52.7%（無作為31.0%、差+21.7）／P2 平均6.0頭 的中83.6%（無作為62.0%、差+21.6）／P3 平均9.89頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.16/40（選択性補正込み）・能力順位 13.42/20（55R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.92/40（選択性補正込み）・能力順位 13.23/20（55R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（8.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 2R／的中 19R のうち的中赤字 10R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 40.1%（同じ55Rの実績 52.9%）／券種別 EXACTA 24点 PFS 121.7%／TRIFECTA 48点 PFS 126.5%／TRIO 283点 PFS 42.9%／WIDE 92点 PFS 25.4%／WIN 3点 PFS 116.7%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 18.1% 的中赤字 3/4／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 29R PFS 80.9% 的中赤字 7/15／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 52R：実績 52.1% − ミラー 55.2% = Δ -3.1pt（95%区間 -36.7〜32.1、最高1R除き -13.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（55R）／組だけ的中（三連単は外れ）3R・着順まで的中 9R／的中 24R のうち的中赤字 13R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 32.7%（同じ55Rの実績 92.7%）／券種別 EXACTA 726点 PFS 78.3%／TRIFECTA 924点 PFS 104.0%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 92.4% 的中赤字 3/8／OPEN 2R PFS 41.7% 的中赤字 1/1／SOLID 29R PFS 102.7% 的中赤字 9/15／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 52R：実績 98.0% − ミラー 73.6% = Δ 24.5pt（95%区間 -55.2〜108.0、最高1R除き -1.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、55R×3券種）：購入 17／予算で削除 0／予想で除外 53／未生成・券種なし 95／役割馬の行き先 {'PURCHASED': 165}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、55R×3券種）：購入 33／予算で削除 16／予想で除外 62／未生成・券種なし 54／役割馬の行き先 {'PURCHASED': 332, 'BUDGET_COMPRESSED': 212}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 35R、2着が P2 役割 6R）：STATIC 6/20（平均3.6位）／STYLE_COND 4/20（平均3.75位） 救済0・喪失2／MARKET_COND 3/19（平均3.79位） 救済1・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 29R／W外 26R、2着が P2 役割 24R）：STATIC 25/29（平均3.55位）／STYLE_COND 25/29（平均3.52位） 救済0・喪失0／MARKET_COND 25/28（平均3.82位） 救済3・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 26 | 78,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 13 | 23,810 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 15,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 55 | 116,810 | RECURRING |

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
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 11,400円（5.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）70R・着順まで的中 2R／的中 107R のうち的中赤字 55R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 51.1%（同じ292Rの実績 58.9%）／券種別 EXACTA 87点 PFS 28.5%／TRIFECTA 152点 PFS 10.5%／TRIO 1508点 PFS 57.5%／WIDE 515点 PFS 82.8%／WIN 15点 PFS 34.0%／荒れ度（発走前・1番人気オッズ）MID 143R PFS 61.6% 的中赤字 20/48／OPEN 15R PFS 100.0% 的中赤字 1/5／SOLID 131R PFS 49.2% 的中赤字 33/52／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 289R：実績 57.6% − ミラー 54.9% = Δ 2.7pt（95%区間 -17.1〜21.5、最高1R除き -0.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（20.0%）／保護層の資金比率 0.0（292R）／組だけ的中（三連単は外れ）80R・着順まで的中 68R／的中 167R のうち的中赤字 130R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 56.1%（同じ292Rの実績 58.7%）／券種別 EXACTA 4782点 PFS 55.6%／TRIFECTA 9677点 PFS 60.5%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 143R PFS 64.8% 的中赤字 57/78／OPEN 15R PFS 68.7% 的中赤字 4/7／SOLID 131R PFS 51.7% 的中赤字 66/79／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 289R：実績 59.1% − ミラー 64.0% = Δ -5.0pt（95%区間 -29.7〜22.3、最高1R除き -11.9pt）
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

- 反省済みRace 511／PAPER PFS 56.2%／正式推薦 PFS 77.2%
- 第一失敗：{'PREDICTION_ROLE_P2': 65, 'NONE': 83, 'PREDICTION_ROLE_W': 198, 'CAPITAL_EFFICIENCY': 164, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 13 | 28.5 | 82.2 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 2, 'NONE': 4} |
| KNZ | 56 | 71.1 | 51.3 | {'CAPITAL_EFFICIENCY': 28, 'PREDICTION_ROLE_W': 17, 'PREDICTION_ROLE_P2': 2, 'NONE': 9} |
| KOC | 39 | 41.2 | 114.0 | {'NONE': 10, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 18, 'PREDICTION_ROLE_P2': 4} |
| KSM | 44 | 56.8 | 68.6 | {'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 14, 'NONE': 6} |
| MIZ | 69 | 80.7 | 105.1 | {'CAPITAL_EFFICIENCY': 22, 'PREDICTION_ROLE_W': 25, 'PREDICTION_ROLE_P2': 12, 'NONE': 10} |
| NGY | 60 | 34.5 | 50.8 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 21, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'TICKET_SELECTION': 1} |
| OHI | 48 | 67.7 | 67.5 | {'PREDICTION_ROLE_W': 18, 'NONE': 6, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_P2': 5} |
| SAG | 50 | 29.4 | 56.3 | {'NONE': 11, 'PREDICTION_ROLE_W': 19, 'PREDICTION_ROLE_P2': 8, 'CAPITAL_EFFICIENCY': 12} |
| SON | 72 | 57.7 | 126.6 | {'PREDICTION_ROLE_W': 32, 'PREDICTION_ROLE_P2': 11, 'CAPITAL_EFFICIENCY': 19, 'NONE': 10} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 511 | 33.9% | 62.4% | 33.9% | 18.2% | 15.7% | 10.8% | 26.0% | 1.55 |
| 正式推薦 | 511 | 33.5% | 61.3% | 61.3% | 80.0% | 100.0% | 69.3% | 29.9% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.9%（無作為9.8%、差+24.1）／P2 平均1.0頭 的中18.2%（無作為9.8%、差+8.4）／P3 平均1.0頭 的中15.7%（無作為9.8%、差+5.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.3%（無作為29.4%、差+31.9）／P2 平均5.99頭 的中80.0%（無作為58.6%、差+21.4）／P3 平均10.54頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.22/40（選択性補正込み）・能力順位 13.96/20（511R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.21/40（選択性補正込み）・能力順位 13.81/20（511R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 32,900円（7.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）119R・着順まで的中 15R／的中 203R のうち的中赤字 126R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 48.3%（同じ511Rの実績 55.9%）／券種別 EXACTA 233点 PFS 73.6%／TRIFECTA 440点 PFS 55.7%／TRIO 2636点 PFS 55.9%（返還 600円・2R、返還後の有効投資 263,000円で PFS 56.0%）／WIDE 841点 PFS 50.6%（返還 200円・1R、返還後の有効投資 83,900円で PFS 50.7%）／WIN 34点 PFS 77.1%／荒れ度（発走前・1番人気オッズ）MID 243R PFS 57.5% 的中赤字 33/68／OPEN 18R PFS 61.1% 的中赤字 1/5／SOLID 236R PFS 57.1% 的中赤字 87/125／UNKNOWN 14R PFS 15.4% 的中赤字 5/5／市場ミラーとの差 493R：実績 56.8% − ミラー 64.8% = Δ -8.1pt（95%区間 -30.5〜11.7、最高1R除き -11.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（511R）／組だけ的中（三連単は外れ）80R・着順まで的中 153R／的中 283R のうち的中赤字 194R／損益分岐の倍率 平均 48.5倍／同じ点数を無作為に選んだ場合の期待PFS 51.9%（同じ511Rの実績 77.0%）／券種別 EXACTA 7937点 PFS 82.6%／TRIFECTA 16901点 PFS 74.4%／荒れ度（発走前・1番人気オッズ）MID 243R PFS 60.5% 的中赤字 82/119／OPEN 18R PFS 323.5% 的中赤字 6/10／SOLID 236R PFS 81.7% 的中赤字 103/150／UNKNOWN 14R PFS 20.0% 的中赤字 3/4／市場ミラーとの差 492R：実績 79.3% − ミラー 59.6% = Δ 19.6pt（95%区間 -2.7〜44.5、最高1R除き 11.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、511R×3券種）：購入 178／予算で削除 0／予想で除外 477／未生成・券種なし 878／役割馬の行き先 {'PURCHASED': 1533}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、511R×3券種）：購入 428／予算で削除 140／予想で除外 482／未生成・券種なし 483／役割馬の行き先 {'BUDGET_COMPRESSED': 1802, 'PURCHASED': 3582}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 173R／W外 338R、2着が P2 役割 49R）：STATIC 49/173（平均3.34位）／STYLE_COND 49/173（平均3.35位） 救済6・喪失6／MARKET_COND 53/169（平均2.97位） 救済33・喪失28
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 313R／W外 198R、2着が P2 役割 248R）：STATIC 271/313（平均3.47位）／STYLE_COND 271/313（平均3.45位） 救済3・喪失3／MARKET_COND 274/303（平均3.04位） 救済27・喪失18

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 198 | 823,360 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 194 | 664,820 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 65 | 336,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 511 | 1,716,520 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 9 | 32,010 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
