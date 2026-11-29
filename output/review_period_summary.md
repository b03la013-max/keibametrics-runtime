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

- 反省済みRace 248／PAPER PFS 57.1%／正式推薦 PFS 53.0%
- 第一失敗：{'PREDICTION_ROLE_P2': 44, 'CAPITAL_EFFICIENCY': 84, 'PREDICTION_ROLE_W': 97, 'NONE': 23}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 31 | 58.0 | 60.5 | {'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 7, 'NONE': 4} |
| KOC | 19 | 30.5 | 182.4 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 4, 'PREDICTION_ROLE_W': 6} |
| MIZ | 36 | 33.4 | 50.8 | {'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 13, 'NONE': 3} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| SAG | 30 | 36.3 | 23.3 | {'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 8, 'NONE': 1} |
| SON | 36 | 102.8 | 37.8 | {'PREDICTION_ROLE_W': 18, 'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 14} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 248 | 31.5% | 65.3% | 31.5% | 11.3% | 14.5% | 5.6% | 23.8% | 1.53 |
| 正式推薦 | 248 | 33.5% | 60.9% | 60.9% | 75.0% | 100.0% | 71.8% | 39.1% | 1.47 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.5%（無作為9.5%、差+22.0）／P2 平均1.0頭 的中11.3%（無作為9.5%、差+1.8）／P3 平均1.0頭 的中14.5%（無作為9.5%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.9%（無作為28.5%、差+32.4）／P2 平均6.0頭 的中75.0%（無作為56.9%、差+18.1）／P3 平均10.78頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.39/40（選択性補正込み）・能力順位 13.96/20（248R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.17/40（選択性補正込み）・能力順位 13.53/20（248R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）60R・着順まで的中 2R／的中 93R のうち的中赤字 48R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 54.0%（同じ248Rの実績 57.1%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1280点 PFS 51.6%／WIDE 435点 PFS 91.2%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 124R PFS 63.8% 的中赤字 17/42／OPEN 11R PFS 52.3% 的中赤字 1/4／SOLID 110R PFS 47.6% 的中赤字 29/45／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 245R：実績 55.6% − ミラー 53.2% = Δ 2.4pt（95%区間 -18.0〜24.3、最高1R除き -1.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（23.6%）／保護層の資金比率 0.0（248R）／組だけ的中（三連単は外れ）69R・着順まで的中 56R／的中 139R のうち的中赤字 110R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 59.6%（同じ248Rの実績 53.0%）／券種別 EXACTA 3975点 PFS 52.9%／TRIFECTA 7844点 PFS 51.3%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 124R PFS 52.6% 的中赤字 51/67／OPEN 11R PFS 42.4% 的中赤字 2/4／SOLID 110R PFS 55.4% 的中赤字 54/65／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 245R：実績 53.4% − ミラー 63.0% = Δ -9.6pt（95%区間 -34.1〜17.4、最高1R除き -17.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、143R×3券種）：購入 40／予算で削除 0／予想で除外 125／未生成・券種なし 264／役割馬の行き先 {'PURCHASED': 429}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、143R×3券種）：購入 143／予算で削除 42／予想で除外 135／未生成・券種なし 109／役割馬の行き先 {'PURCHASED': 1082, 'BUDGET_COMPRESSED': 459}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 49R／W外 94R、2着が P2 役割 7R）：STATIC 7/49（平均3.71位）／STYLE_COND 11/49（平均3.59位） 救済4・喪失0／MARKET_COND 12/47（平均3.0位） 救済10・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 90R／W外 53R、2着が P2 役割 65R）：STATIC 71/90（平均4.16位）／STYLE_COND 71/90（平均4.04位） 救済1・喪失1／MARKET_COND 81/88（平均3.18位） 救済15・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 110 | 411,610 | RECURRING |
| P1:ROLE_W_MISS | P1 | 97 | 498,620 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 44 | 264,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 248 | 1,065,510 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 10,040 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 485／PAPER PFS 58.6%／正式推薦 PFS 72.0%
- 第一失敗：{'NONE': 57, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 138, 'PREDICTION_ROLE_W': 172, 'PREDICTION_ROLE_P2': 81, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 55 | 78.2 | 55.7 | {'NONE': 8, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 8, 'EXACT_ORIENTATION': 1} |
| KOC | 42 | 46.4 | 107.4 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 7, 'NONE': 6, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_W': 14} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 72 | 45.0 | 44.9 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 8, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 20, 'PREDICTION_ROLE_W': 19, 'PREDICTION_ROLE_P2': 13, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 60 | 73.8 | 55.4 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 22, 'CAPITAL_EFFICIENCY': 11, 'EXACT_ORIENTATION': 2} |
| SAG | 52 | 47.6 | 28.6 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 14, 'PREDICTION_ROLE_W': 17, 'CAPITAL_EFFICIENCY': 15, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 485 | 32.6% | 67.2% | 32.6% | 13.8% | 14.2% | 8.2% | 23.7% | 1.54 |
| 正式推薦 | 447 | 33.3% | 61.5% | 61.5% | 73.6% | 100.0% | 67.6% | 35.1% | 1.44 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.9%（無作為9.6%、差+23.3）／P2 平均1.0頭 的中13.3%（無作為9.6%、差+3.7）／P3 平均1.0頭 的中14.3%（無作為9.6%、差+4.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.0%（無作為28.6%、差+34.3）／P2 平均6.0頭 的中73.8%（無作為57.2%、差+16.6）／P3 平均10.75頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.62/40（選択性補正込み）・能力順位 13.97/20（305R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.32/40（選択性補正込み）・能力順位 13.56/20（298R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）60R・着順まで的中 2R／的中 93R のうち的中赤字 48R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 54.0%（同じ248Rの実績 57.1%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1280点 PFS 51.6%／WIDE 435点 PFS 91.2%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 124R PFS 63.8% 的中赤字 17/42／OPEN 11R PFS 52.3% 的中赤字 1/4／SOLID 110R PFS 47.6% 的中赤字 29/45／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 245R：実績 55.6% − ミラー 53.2% = Δ 2.4pt（95%区間 -18.0〜24.3、最高1R除き -1.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（23.6%）／保護層の資金比率 0.0（248R）／組だけ的中（三連単は外れ）69R・着順まで的中 56R／的中 139R のうち的中赤字 110R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 59.6%（同じ248Rの実績 53.0%）／券種別 EXACTA 3975点 PFS 52.9%／TRIFECTA 7844点 PFS 51.3%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 124R PFS 52.6% 的中赤字 51/67／OPEN 11R PFS 42.4% 的中赤字 2/4／SOLID 110R PFS 55.4% 的中赤字 54/65／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 245R：実績 53.4% − ミラー 63.0% = Δ -9.6pt（95%区間 -34.1〜17.4、最高1R除き -17.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、143R×3券種）：購入 40／予算で削除 0／予想で除外 125／未生成・券種なし 264／役割馬の行き先 {'PURCHASED': 429}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、143R×3券種）：購入 143／予算で削除 42／予想で除外 135／未生成・券種なし 109／役割馬の行き先 {'PURCHASED': 1082, 'BUDGET_COMPRESSED': 459}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 49R／W外 94R、2着が P2 役割 7R）：STATIC 7/49（平均3.71位）／STYLE_COND 11/49（平均3.59位） 救済4・喪失0／MARKET_COND 12/47（平均3.0位） 救済10・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 90R／W外 53R、2着が P2 役割 65R）：STATIC 71/90（平均4.16位）／STYLE_COND 71/90（平均4.04位） 救済1・喪失1／MARKET_COND 81/88（平均3.18位） 救済15・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 196 | 972,550 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 177 | 661,870 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 90 | 498,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 485 | 1,998,070 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 7 | 32,450 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
