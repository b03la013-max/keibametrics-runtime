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

- 反省済みRace 218／PAPER PFS 57.7%／正式推薦 PFS 53.1%
- 第一失敗：{'PREDICTION_ROLE_P2': 37, 'CAPITAL_EFFICIENCY': 73, 'PREDICTION_ROLE_W': 88, 'NONE': 20}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 23 | 49.7 | 70.0 | {'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_W': 6, 'NONE': 2} |
| KOC | 12 | 21.0 | 280.0 | {'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 4, 'PREDICTION_ROLE_W': 3} |
| MIZ | 28 | 40.1 | 32.7 | {'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 9, 'NONE': 2} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| SAG | 23 | 27.8 | 17.9 | {'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 5, 'NONE': 1} |
| SON | 36 | 102.8 | 37.8 | {'PREDICTION_ROLE_W': 18, 'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 14} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 218 | 31.7% | 63.8% | 31.7% | 12.4% | 14.2% | 6.4% | 22.9% | 1.52 |
| 正式推薦 | 218 | 31.7% | 59.6% | 59.6% | 75.2% | 100.0% | 68.8% | 39.4% | 1.46 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.7%（無作為9.4%、差+22.2）／P2 平均1.0頭 的中12.4%（無作為9.4%、差+3.0）／P3 平均1.0頭 的中14.2%（無作為9.4%、差+4.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.6%（無作為28.2%、差+31.4）／P2 平均6.0頭 的中75.2%（無作為56.4%、差+18.8）／P3 平均10.87頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.38/40（選択性補正込み）・能力順位 13.95/20（218R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.15/40（選択性補正込み）・能力順位 13.52/20（218R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）51R・着順まで的中 2R／的中 77R のうち的中赤字 39R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 50.3%（同じ218Rの実績 57.7%）／券種別 EXACTA 74点 PFS 33.5%／TRIFECTA 128点 PFS 12.5%／TRIO 1128点 PFS 51.9%／WIDE 378点 PFS 95.6%／WIN 13点 PFS 39.2%／荒れ度（発走前・1番人気オッズ）MID 112R PFS 67.8% 的中赤字 14/38／OPEN 9R PFS 56.2% 的中赤字 0/3／SOLID 94R PFS 43.6% 的中赤字 24/34／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 215R：実績 56.0% − ミラー 55.5% = Δ 0.5pt（95%区間 -22.2〜23.4、最高1R除き -4.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（26.9%）／保護層の資金比率 0.0（218R）／組だけ的中（三連単は外れ）63R・着順まで的中 45R／的中 119R のうち的中赤字 96R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 45.7%（同じ218Rの実績 53.1%）／券種別 EXACTA 3447点 PFS 49.6%／TRIFECTA 6573点 PFS 52.8%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 112R PFS 53.3% 的中赤字 46/59／OPEN 9R PFS 35.0% 的中赤字 2/3／SOLID 94R PFS 55.6% 的中赤字 45/54／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 215R：実績 53.6% − ミラー 67.5% = Δ -14.0pt（95%区間 -42.2〜17.3、最高1R除き -23.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、113R×3券種）：購入 31／予算で削除 0／予想で除外 103／未生成・券種なし 205／役割馬の行き先 {'PURCHASED': 339}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、113R×3券種）：購入 113／予算で削除 34／予想で除外 111／未生成・券種なし 81／役割馬の行き先 {'PURCHASED': 851, 'BUDGET_COMPRESSED': 386}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 40R／W外 73R、2着が P2 役割 6R）：STATIC 6/40（平均3.65位）／STYLE_COND 10/40（平均3.5位） 救済4・喪失0／MARKET_COND 8/38（平均3.03位） 救済6・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 69R／W外 44R、2着が P2 役割 51R）：STATIC 54/69（平均4.14位）／STYLE_COND 55/69（平均4.04位） 救済1・喪失0／MARKET_COND 63/67（平均3.0位） 救済12・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 96 | 356,350 | RECURRING |
| P1:ROLE_W_MISS | P1 | 88 | 465,280 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 37 | 222,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 218 | 950,350 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 4,140 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 455／PAPER PFS 59.0%／正式推薦 PFS 73.3%
- 第一失敗：{'NONE': 54, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 127, 'PREDICTION_ROLE_W': 163, 'PREDICTION_ROLE_P2': 74, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 47 | 77.0 | 60.8 | {'NONE': 6, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 5, 'EXACT_ORIENTATION': 1} |
| KOC | 35 | 45.8 | 128.3 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 6, 'NONE': 6, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 11} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 64 | 49.1 | 34.3 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 7, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 16, 'PREDICTION_ROLE_P2': 13, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 60 | 73.8 | 55.4 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 22, 'CAPITAL_EFFICIENCY': 11, 'EXACT_ORIENTATION': 2} |
| SAG | 45 | 44.9 | 26.5 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 11, 'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 13, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 455 | 32.7% | 66.6% | 32.7% | 14.5% | 14.1% | 8.8% | 23.3% | 1.54 |
| 正式推薦 | 417 | 32.4% | 60.9% | 60.9% | 73.6% | 100.0% | 65.7% | 35.0% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.1%（無作為9.5%、差+23.6）／P2 平均1.0頭 的中14.1%（無作為9.5%、差+4.6）／P3 平均1.0頭 的中14.1%（無作為9.5%、差+4.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.4%（無作為28.5%、差+33.9）／P2 平均6.0頭 的中73.8%（無作為56.9%、差+16.9）／P3 平均10.8頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.64/40（選択性補正込み）・能力順位 13.97/20（275R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.31/40（選択性補正込み）・能力順位 13.56/20（268R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）51R・着順まで的中 2R／的中 77R のうち的中赤字 39R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 50.3%（同じ218Rの実績 57.7%）／券種別 EXACTA 74点 PFS 33.5%／TRIFECTA 128点 PFS 12.5%／TRIO 1128点 PFS 51.9%／WIDE 378点 PFS 95.6%／WIN 13点 PFS 39.2%／荒れ度（発走前・1番人気オッズ）MID 112R PFS 67.8% 的中赤字 14/38／OPEN 9R PFS 56.2% 的中赤字 0/3／SOLID 94R PFS 43.6% 的中赤字 24/34／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 215R：実績 56.0% − ミラー 55.5% = Δ 0.5pt（95%区間 -22.2〜23.4、最高1R除き -4.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（26.9%）／保護層の資金比率 0.0（218R）／組だけ的中（三連単は外れ）63R・着順まで的中 45R／的中 119R のうち的中赤字 96R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 45.7%（同じ218Rの実績 53.1%）／券種別 EXACTA 3447点 PFS 49.6%／TRIFECTA 6573点 PFS 52.8%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 112R PFS 53.3% 的中赤字 46/59／OPEN 9R PFS 35.0% 的中赤字 2/3／SOLID 94R PFS 55.6% 的中赤字 45/54／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 215R：実績 53.6% − ミラー 67.5% = Δ -14.0pt（95%区間 -42.2〜17.3、最高1R除き -23.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、113R×3券種）：購入 31／予算で削除 0／予想で除外 103／未生成・券種なし 205／役割馬の行き先 {'PURCHASED': 339}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、113R×3券種）：購入 113／予算で削除 34／予想で除外 111／未生成・券種なし 81／役割馬の行き先 {'PURCHASED': 851, 'BUDGET_COMPRESSED': 386}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 40R／W外 73R、2着が P2 役割 6R）：STATIC 6/40（平均3.65位）／STYLE_COND 10/40（平均3.5位） 救済4・喪失0／MARKET_COND 8/38（平均3.03位） 救済6・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 69R／W外 44R、2着が P2 役割 51R）：STATIC 54/69（平均4.14位）／STYLE_COND 55/69（平均4.04位） 救済1・喪失0／MARKET_COND 63/67（平均3.0位） 救済12・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 187 | 939,210 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 163 | 606,610 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 83 | 456,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 455 | 1,882,910 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 6 | 26,550 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
