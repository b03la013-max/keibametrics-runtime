# 地方版 週次 2026-W47（自動・推薦試算・実購入なし）

- 反省済みRace 237／PAPER PFS 60.2%／正式推薦 PFS 94.8%
- 第一失敗：{'NONE': 34, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 54, 'PREDICTION_ROLE_W': 75, 'PREDICTION_ROLE_P2': 37, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 24 | 104.2 | 44.2 | {'NONE': 4, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'EXACT_ORIENTATION': 1} |
| KOC | 23 | 60.4 | 32.5 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 8} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 36 | 56.2 | 36.0 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 5, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 7, 'EXACT_ORIENTATION': 1} |
| OHI | 60 | 73.8 | 55.4 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 22, 'CAPITAL_EFFICIENCY': 11, 'EXACT_ORIENTATION': 2} |
| SAG | 22 | 63.0 | 36.9 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 6, 'NONE': 2} |
| SON | 36 | 23.6 | 56.9 | {'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_P2': 6, 'NONE': 4} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 237 | 33.8% | 69.2% | 33.8% | 16.5% | 13.9% | 11.0% | 23.6% | 1.56 |
| 正式推薦 | 199 | 33.2% | 62.3% | 62.3% | 71.9% | 100.0% | 62.3% | 30.2% | 1.4 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.7%（無作為9.7%、差+26.0）／P2 平均1.0頭 的中17.1%（無作為9.7%、差+7.4）／P3 平均1.0頭 的中14.0%（無作為9.7%、差+4.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.2%（無作為28.9%、差+38.3）／P2 平均6.0頭 的中71.3%（無作為57.9%、差+13.5）／P3 平均10.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.63/40（選択性補正込み）・能力順位 14.04/20（57R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.01/40（選択性補正込み）・能力順位 13.74/20（50R平均）

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 99 | 473,930 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 67 | 250,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 46 | 234,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 237 | 932,560 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 4 | 22,410 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 週次 2026-W48（自動・推薦試算・実購入なし）

- 反省済みRace 230／PAPER PFS 57.3%／正式推薦 PFS 53.5%
- 第一失敗：{'PREDICTION_ROLE_P2': 40, 'CAPITAL_EFFICIENCY': 76, 'PREDICTION_ROLE_W': 94, 'NONE': 20}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 27 | 51.4 | 61.0 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 7, 'NONE': 2} |
| KOC | 14 | 20.7 | 240.3 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 4, 'PREDICTION_ROLE_W': 4} |
| MIZ | 32 | 36.4 | 45.0 | {'PREDICTION_ROLE_W': 13, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 11, 'NONE': 2} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| SAG | 25 | 35.3 | 23.2 | {'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 5, 'NONE': 1} |
| SON | 36 | 102.8 | 37.8 | {'PREDICTION_ROLE_W': 18, 'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 14} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 230 | 30.9% | 65.2% | 30.9% | 11.7% | 14.3% | 6.1% | 23.5% | 1.53 |
| 正式推薦 | 230 | 31.7% | 59.1% | 59.1% | 74.8% | 100.0% | 69.6% | 39.6% | 1.47 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.9%（無作為9.5%、差+21.4）／P2 平均1.0頭 的中11.7%（無作為9.5%、差+2.2）／P3 平均1.0頭 的中14.3%（無作為9.5%、差+4.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.1%（無作為28.5%、差+30.7）／P2 平均6.0頭 的中74.8%（無作為56.9%、差+17.9）／P3 平均10.8頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.29/40（選択性補正込み）・能力順位 13.93/20（230R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.97/40（選択性補正込み）・能力順位 13.46/20（230R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）55R・着順まで的中 2R／的中 83R のうち的中赤字 42R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 49.1%（同じ230Rの実績 57.3%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1188点 PFS 51.8%／WIDE 399点 PFS 93.4%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 116R PFS 66.9% 的中赤字 15/40／OPEN 10R PFS 57.0% 的中赤字 1/4／SOLID 101R PFS 44.0% 的中赤字 25/37／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 227R：実績 55.7% − ミラー 54.5% = Δ 1.1pt（95%区間 -19.4〜24.0、最高1R除き -3.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（25.5%）／保護層の資金比率 0.0（230R）／組だけ的中（三連単は外れ）65R・着順まで的中 50R／的中 125R のうち的中赤字 100R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 44.9%（同じ230Rの実績 53.5%）／券種別 EXACTA 3657点 PFS 47.9%／TRIFECTA 7082点 PFS 54.6%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 116R PFS 53.2% 的中赤字 47/61／OPEN 10R PFS 31.5% 的中赤字 2/3／SOLID 101R PFS 57.1% 的中赤字 48/58／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 227R：実績 53.9% − ミラー 65.0% = Δ -11.0pt（95%区間 -37.4〜16.2、最高1R除き -19.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、125R×3券種）：購入 35／予算で削除 0／予想で除外 112／未生成・券種なし 228／役割馬の行き先 {'PURCHASED': 375}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、125R×3券種）：購入 123／予算で削除 36／予想で除外 124／未生成・券種なし 92／役割馬の行き先 {'PURCHASED': 942, 'BUDGET_COMPRESSED': 409}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 42R／W外 83R、2着が P2 役割 6R）：STATIC 6/42（平均3.74位）／STYLE_COND 10/42（平均3.6位） 救済4・喪失0／MARKET_COND 9/40（平均3.08位） 救済7・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 75R／W外 50R、2着が P2 役割 54R）：STATIC 59/75（平均4.16位）／STYLE_COND 59/75（平均4.08位） 救済1・喪失1／MARKET_COND 68/73（平均3.04位） 救済12・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 100 | 372,400 | RECURRING |
| P1:ROLE_W_MISS | P1 | 94 | 487,230 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 40 | 240,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 230 | 1,002,300 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 10,040 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 467／PAPER PFS 58.8%／正式推薦 PFS 73.0%
- 第一失敗：{'NONE': 54, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 130, 'PREDICTION_ROLE_W': 169, 'PREDICTION_ROLE_P2': 77, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 51 | 76.0 | 55.6 | {'NONE': 6, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 7, 'EXACT_ORIENTATION': 1} |
| KOC | 37 | 44.5 | 120.6 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 7, 'NONE': 6, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 12} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 68 | 47.0 | 41.2 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 7, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 18, 'PREDICTION_ROLE_P2': 13, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 60 | 73.8 | 55.4 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 22, 'CAPITAL_EFFICIENCY': 11, 'EXACT_ORIENTATION': 2} |
| SAG | 47 | 48.2 | 29.1 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 11, 'PREDICTION_ROLE_W': 17, 'CAPITAL_EFFICIENCY': 13, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 467 | 32.3% | 67.2% | 32.3% | 14.1% | 14.1% | 8.6% | 23.6% | 1.54 |
| 正式推薦 | 429 | 32.4% | 60.6% | 60.6% | 73.4% | 100.0% | 66.2% | 35.2% | 1.44 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.6%（無作為9.6%、差+23.0）／P2 平均1.0頭 的中13.6%（無作為9.6%、差+4.1）／P3 平均1.0頭 的中14.2%（無作為9.6%、差+4.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.9%（無作為28.6%、差+33.3）／P2 平均6.0頭 的中73.6%（無作為57.2%、差+16.4）／P3 平均10.76頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.55/40（選択性補正込み）・能力順位 13.95/20（287R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.15/40（選択性補正込み）・能力順位 13.51/20（280R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）55R・着順まで的中 2R／的中 83R のうち的中赤字 42R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 49.1%（同じ230Rの実績 57.3%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1188点 PFS 51.8%／WIDE 399点 PFS 93.4%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 116R PFS 66.9% 的中赤字 15/40／OPEN 10R PFS 57.0% 的中赤字 1/4／SOLID 101R PFS 44.0% 的中赤字 25/37／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 227R：実績 55.7% − ミラー 54.5% = Δ 1.1pt（95%区間 -19.4〜24.0、最高1R除き -3.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（25.5%）／保護層の資金比率 0.0（230R）／組だけ的中（三連単は外れ）65R・着順まで的中 50R／的中 125R のうち的中赤字 100R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 44.9%（同じ230Rの実績 53.5%）／券種別 EXACTA 3657点 PFS 47.9%／TRIFECTA 7082点 PFS 54.6%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 116R PFS 53.2% 的中赤字 47/61／OPEN 10R PFS 31.5% 的中赤字 2/3／SOLID 101R PFS 57.1% 的中赤字 48/58／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 227R：実績 53.9% − ミラー 65.0% = Δ -11.0pt（95%区間 -37.4〜16.2、最高1R除き -19.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、125R×3券種）：購入 35／予算で削除 0／予想で除外 112／未生成・券種なし 228／役割馬の行き先 {'PURCHASED': 375}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、125R×3券種）：購入 123／予算で削除 36／予想で除外 124／未生成・券種なし 92／役割馬の行き先 {'PURCHASED': 942, 'BUDGET_COMPRESSED': 409}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 42R／W外 83R、2着が P2 役割 6R）：STATIC 6/42（平均3.74位）／STYLE_COND 10/42（平均3.6位） 救済4・喪失0／MARKET_COND 9/40（平均3.08位） 救済7・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 75R／W外 50R、2着が P2 役割 54R）：STATIC 59/75（平均4.16位）／STYLE_COND 59/75（平均4.08位） 救済1・喪失1／MARKET_COND 68/73（平均3.04位） 救済12・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 193 | 961,160 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 167 | 622,660 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 86 | 474,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 467 | 1,934,860 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 7 | 32,450 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
