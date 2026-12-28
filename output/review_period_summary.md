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

- 反省済みRace 3／PAPER PFS 22.4%／正式推薦 PFS 13.8%
- 第一失敗：{'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 3 | 22.4 | 13.8 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 3 | 33.3% | 66.7% | 33.3% | 33.3% | 33.3% | 0.0% | 0.0% | 1.67 |
| 正式推薦 | 3 | 33.3% | 33.3% | 33.3% | 100.0% | 100.0% | 33.3% | 33.3% | 1.33 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為12.5%、差+20.8）／P2 平均1.0頭 的中33.3%（無作為12.5%、差+20.8）／P3 平均1.0頭 的中33.3%（無作為12.5%、差+20.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中33.3%（無作為37.5%、差-4.2）／P2 平均6.0頭 的中100.0%（無作為75.0%、差+25.0）／P3 平均8.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.0/40（選択性補正込み）・能力順位 14.48/20（3R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.71/40（選択性補正込み）・能力順位 12.81/20（3R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 7.0倍／同じ点数を無作為に選んだ場合の期待PFS 16.2%（同じ3Rの実績 22.4%）／券種別 TRIO 15点 PFS 0.0%／WIDE 6点 PFS 78.3%／荒れ度（発走前・1番人気オッズ）SOLID 2R PFS 33.6% 的中赤字 2/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 2R：実績 33.6% − ミラー 125.0% = Δ -91.4pt（95%区間 -117.1〜-65.7、最高1R除き -65.7pt）／市場ミラー対象外 1/3R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）3R：PARTIAL 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_TRIO 3R、NO_PRE_RACE_ODDS_WIDE 3R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（3R）／組だけ的中（三連単は外れ）0R・着順まで的中 1R／的中 1R のうち的中赤字 1R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 19.4%（同じ3Rの実績 13.8%）／券種別 EXACTA 45点 PFS 13.6%／TRIFECTA 135点 PFS 13.9%／荒れ度（発走前・1番人気オッズ）SOLID 2R PFS 20.7% 的中赤字 1/1／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 2R：実績 20.7% − ミラー 20.7% = Δ 0.0pt（95%区間 0.0〜0.0、最高1R除き 0.0pt）／市場ミラー対象外 1/3R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）3R：PARTIAL 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 3R）
- PAPER 実着順の組の行き先（B1・証拠のみ、3R×3券種）：購入 0／予算で削除 0／予想で除外 3／未生成・券種なし 6／役割馬の行き先 {'PURCHASED': 9}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、3R×3券種）：購入 2／予算で削除 0／予想で除外 4／未生成・券種なし 3／役割馬の行き先 {'PURCHASED': 24}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 2R、2着が P2 役割 1R）：STATIC 1/1（平均1.0位）／STYLE_COND 1/1（平均1.0位） 救済0・喪失0／MARKET_COND 0/1（平均2.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 2R、2着が P2 役割 1R）：STATIC 1/1（平均2.0位）／STYLE_COND 1/1（平均2.0位） 救済0・喪失0／MARKET_COND 1/1（平均2.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 1 | 3,520 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 3 | 15,520 | RECURRING |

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

- 反省済みRace 1017／PAPER PFS 61.2%／正式推薦 PFS 65.6%
- 第一失敗：{'PREDICTION_ROLE_P2': 133, 'NONE': 132, 'PREDICTION_ROLE_W': 408, 'CAPITAL_EFFICIENCY': 330, 'TICKET_SELECTION': 11, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：10R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 60 | 59.2 | 40.8 | {'PREDICTION_ROLE_P2': 10, 'NONE': 9, 'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 16} |
| KAW | 60 | 133.9 | 49.7 | {'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 16, 'NONE': 10, 'PREDICTION_ROLE_P2': 8, 'TICKET_SELECTION': 2, 'WINNER_NOT_DISCOVERED': 1} |
| KNZ | 107 | 102.6 | 60.1 | {'CAPITAL_EFFICIENCY': 45, 'PREDICTION_ROLE_W': 34, 'PREDICTION_ROLE_P2': 12, 'NONE': 16} |
| KOC | 74 | 51.0 | 78.9 | {'NONE': 15, 'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 36, 'PREDICTION_ROLE_P2': 5} |
| KSM | 83 | 46.6 | 57.3 | {'CAPITAL_EFFICIENCY': 35, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 28, 'NONE': 8, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1} |
| MIZ | 132 | 64.0 | 71.9 | {'CAPITAL_EFFICIENCY': 44, 'PREDICTION_ROLE_W': 51, 'PREDICTION_ROLE_P2': 21, 'NONE': 16} |
| NGY | 120 | 33.7 | 43.2 | {'PREDICTION_ROLE_W': 53, 'CAPITAL_EFFICIENCY': 41, 'PREDICTION_ROLE_P2': 15, 'NONE': 10, 'TICKET_SELECTION': 1} |
| OHI | 70 | 55.0 | 80.3 | {'PREDICTION_ROLE_W': 28, 'NONE': 11, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 6, 'TICKET_SELECTION': 1} |
| SAG | 107 | 36.3 | 86.0 | {'NONE': 17, 'PREDICTION_ROLE_W': 41, 'PREDICTION_ROLE_P2': 21, 'CAPITAL_EFFICIENCY': 28} |
| SON | 144 | 66.1 | 85.3 | {'PREDICTION_ROLE_W': 63, 'PREDICTION_ROLE_P2': 15, 'CAPITAL_EFFICIENCY': 45, 'NONE': 18, 'TICKET_SELECTION': 2, 'W_WIDTH_OR_ROLE': 1} |
| URW | 60 | 31.1 | 21.6 | {'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 26, 'NONE': 2, 'PREDICTION_ROLE_P2': 12, 'TICKET_SELECTION': 2} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 1017 | 32.9% | 61.5% | 32.9% | 17.9% | 14.7% | 10.4% | 24.5% | 1.54 |
| 正式推薦 | 1013 | 32.4% | 59.7% | 59.7% | 79.0% | 100.0% | 64.5% | 27.3% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.9%（無作為9.8%、差+23.1）／P2 平均1.0頭 的中17.9%（無作為9.8%、差+8.0）／P3 平均1.0頭 的中14.7%（無作為9.8%、差+4.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.7%（無作為29.5%、差+30.2）／P2 平均6.0頭 的中79.0%（無作為59.0%、差+20.0）／P3 平均10.48頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.99/40（選択性補正込み）・能力順位 13.91/20（1017R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.0/40（選択性補正込み）・能力順位 13.77/20（1013R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 59,100円（7.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）223R・着順まで的中 28R／的中 397R のうち的中赤字 246R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 49.6%（同じ1017Rの実績 60.7%）／券種別 EXACTA 455点 PFS 72.6%（返還 100円・1R、返還後の有効投資 45,400円で PFS 72.7%）／TRIFECTA 792点 PFS 58.7%／TRIO 5255点 PFS 60.2%（返還 4,200円・14R、返還後の有効投資 521,300円で PFS 60.6%）／WIDE 1674点 PFS 59.3%（返還 1,200円・8R、返還後の有効投資 166,200円で PFS 59.7%）／WIN 79点 PFS 81.5%／荒れ度（発走前・1番人気オッズ）MID 467R PFS 60.9% 的中赤字 66/132／OPEN 54R PFS 63.9% 的中赤字 3/14／SOLID 462R PFS 62.3% 的中赤字 165/235／UNKNOWN 34R PFS 45.1% 的中赤字 12/16／市場ミラーとの差 979R：実績 61.1% − ミラー 61.7% = Δ -0.6pt（95%区間 -16.2〜15.2、最高1R除き -4.4pt）／市場ミラー対象外 38/1017R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED、2026-12-09:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）441R：PARTIAL 427R・UNKNOWN 14R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 78R、NO_PRE_RACE_ODDS_TRIFECTA 42R、NO_PRE_RACE_ODDS_TRIO 441R、NO_PRE_RACE_ODDS_WIDE 363R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 93,000円（2.0%）／保護層の資金比率 0.0（1013R）／組だけ的中（三連単は外れ）161R・着順まで的中 260R／的中 510R のうち的中赤字 372R／損益分岐の倍率 平均 46.7倍／同じ点数を無作為に選んだ場合の期待PFS 50.9%（同じ1013Rの実績 65.2%）／券種別 EXACTA 14861点 PFS 74.0%（返還 4,600円・10R、返還後の有効投資 1,481,500円で PFS 74.2%）／TRIFECTA 32023点 PFS 60.6%（返還 15,100円・9R、返還後の有効投資 3,187,200円で PFS 60.9%）／TRIO 682点 PFS 91.6%（返還 1,300円・3R、返還後の有効投資 66,900円で PFS 93.4%）／荒れ度（発走前・1番人気オッズ）MID 465R PFS 58.0% 的中赤字 145/203／OPEN 54R PFS 120.1% 的中赤字 11/17／SOLID 462R PFS 71.4% 的中赤字 203/276／UNKNOWN 32R PFS 17.9% 的中赤字 13/14／市場ミラーとの差 976R：実績 67.1% − ミラー 59.3% = Δ 7.9pt（95%区間 -10.2〜27.0、最高1R除き 2.9pt）／市場ミラー対象外 37/1013R（2026-12-02:KSM_01 NOT_RECORDED、2026-12-02:KSM_02 NOT_RECORDED、2026-12-02:SON_01 NOT_RECORDED、2026-12-03:KSM_01 NOT_RECORDED、2026-12-03:KSM_02 NOT_RECORDED、2026-12-03:SON_01 NOT_RECORDED、2026-12-03:SON_02 NOT_RECORDED、2026-12-04:KSM_01 NOT_RECORDED、2026-12-04:KSM_02 NOT_RECORDED、2026-12-04:SON_01 NOT_RECORDED、2026-12-07:MIZ_01 NOT_RECORDED、2026-12-08:MIZ_01 NOT_RECORDED…）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）437R：PARTIAL 373R・UNKNOWN 64R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 437R、NO_PRE_RACE_ODDS_TRIFECTA 437R、NO_PRE_RACE_ODDS_TRIO 63R）
- PAPER 実着順の組の行き先（B1・証拠のみ、1017R×3券種）：購入 337／予算で削除 0／予想で除外 957／未生成・券種なし 1757／役割馬の行き先 {'PURCHASED': 3051}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、1013R×3券種）：購入 779／予算で削除 295／予想で除外 1031／未生成・券種なし 934／役割馬の行き先 {'BUDGET_COMPRESSED': 3629, 'PURCHASED': 6986}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 335R／W外 682R、2着が P2 役割 92R）：STATIC 92/335（平均3.47位）／STYLE_COND 86/335（平均3.48位） 救済9・喪失15／MARKET_COND 106/325（平均2.96位） 救済65・喪失48
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 605R／W外 408R、2着が P2 役割 472R）：STATIC 516/605（平均3.52位）／STYLE_COND 515/605（平均3.51位） 救済6・喪失7／MARKET_COND 520/585（平均3.01位） 救済58・喪失38

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 411 | 1,764,560 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 372 | 1,159,450 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 134 | 641,360 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 14 | 37,480 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 1017 | 3,447,050 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 18 | 59,600 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
