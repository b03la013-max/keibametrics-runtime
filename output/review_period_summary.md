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

- 反省済みRace 222／PAPER PFS 57.0%／正式推薦 PFS 52.4%
- 第一失敗：{'PREDICTION_ROLE_P2': 38, 'CAPITAL_EFFICIENCY': 74, 'PREDICTION_ROLE_W': 90, 'NONE': 20}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 25 | 48.6 | 64.4 | {'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_W': 7, 'NONE': 2} |
| KOC | 12 | 21.0 | 280.0 | {'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 4, 'PREDICTION_ROLE_W': 3} |
| MIZ | 30 | 37.8 | 32.5 | {'PREDICTION_ROLE_W': 12, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 10, 'NONE': 2} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| SAG | 23 | 27.8 | 17.9 | {'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 5, 'NONE': 1} |
| SON | 36 | 102.8 | 37.8 | {'PREDICTION_ROLE_W': 18, 'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 14} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 222 | 31.5% | 64.4% | 31.5% | 12.2% | 14.9% | 6.3% | 23.0% | 1.52 |
| 正式推薦 | 222 | 31.5% | 59.5% | 59.5% | 74.8% | 100.0% | 68.9% | 39.2% | 1.46 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.5%（無作為9.4%、差+22.1）／P2 平均1.0頭 的中12.2%（無作為9.4%、差+2.7）／P3 平均1.0頭 的中14.9%（無作為9.4%、差+5.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.5%（無作為28.2%、差+31.2）／P2 平均6.0頭 的中74.8%（無作為56.5%、差+18.3）／P3 平均10.86頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.41/40（選択性補正込み）・能力順位 13.94/20（222R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.09/40（選択性補正込み）・能力順位 13.5/20（222R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）52R・着順まで的中 2R／的中 78R のうち的中赤字 40R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 50.0%（同じ222Rの実績 57.0%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1148点 PFS 51.5%／WIDE 384点 PFS 94.1%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 113R PFS 67.2% 的中赤字 14/38／OPEN 10R PFS 57.0% 的中赤字 1/4／SOLID 96R PFS 42.9% 的中赤字 24/34／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 219R：実績 55.4% − ミラー 55.6% = Δ -0.2pt（95%区間 -21.8〜22.8、最高1R除き -5.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（26.4%）／保護層の資金比率 0.0（222R）／組だけ的中（三連単は外れ）63R・着順まで的中 46R／的中 120R のうち的中赤字 97R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 45.5%（同じ222Rの実績 52.4%）／券種別 EXACTA 3516点 PFS 48.9%／TRIFECTA 6744点 PFS 51.9%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 113R PFS 53.4% 的中赤字 47/60／OPEN 10R PFS 31.5% 的中赤字 2/3／SOLID 96R PFS 54.5% 的中赤字 45/54／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 219R：実績 52.9% − ミラー 66.6% = Δ -13.7pt（95%区間 -40.8〜16.3、最高1R除き -22.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、117R×3券種）：購入 32／予算で削除 0／予想で除外 107／未生成・券種なし 212／役割馬の行き先 {'PURCHASED': 351}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、117R×3券種）：購入 115／予算で削除 34／予想で除外 117／未生成・券種なし 85／役割馬の行き先 {'PURCHASED': 884, 'BUDGET_COMPRESSED': 393}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 41R／W外 76R、2着が P2 役割 6R）：STATIC 6/41（平均3.73位）／STYLE_COND 10/41（平均3.59位） 救済4・喪失0／MARKET_COND 8/39（平均3.13位） 救済6・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 71R／W外 46R、2着が P2 役割 52R）：STATIC 56/71（平均4.14位）／STYLE_COND 56/71（平均4.06位） 救済1・喪失1／MARKET_COND 65/69（平均3.01位） 救済12・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 97 | 358,790 | RECURRING |
| P1:ROLE_W_MISS | P1 | 90 | 477,280 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 38 | 228,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 222 | 970,790 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 4,140 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 459／PAPER PFS 58.7%／正式推薦 PFS 72.8%
- 第一失敗：{'NONE': 54, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 128, 'PREDICTION_ROLE_W': 165, 'PREDICTION_ROLE_P2': 75, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 49 | 75.4 | 57.5 | {'NONE': 6, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 6, 'EXACT_ORIENTATION': 1} |
| KOC | 35 | 45.8 | 128.3 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 6, 'NONE': 6, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 11} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 66 | 47.8 | 34.1 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 7, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 17, 'PREDICTION_ROLE_P2': 13, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 60 | 73.8 | 55.4 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 22, 'CAPITAL_EFFICIENCY': 11, 'EXACT_ORIENTATION': 2} |
| SAG | 45 | 44.9 | 26.5 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 11, 'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 13, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 459 | 32.7% | 66.9% | 32.7% | 14.4% | 14.4% | 8.7% | 23.3% | 1.54 |
| 正式推薦 | 421 | 32.3% | 60.8% | 60.8% | 73.4% | 100.0% | 65.8% | 34.9% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.0%（無作為9.5%、差+23.5）／P2 平均1.0頭 的中14.0%（無作為9.5%、差+4.4）／P3 平均1.0頭 的中14.5%（無作為9.5%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.2%（無作為28.5%、差+33.7）／P2 平均6.0頭 的中73.5%（無作為57.0%、差+16.6）／P3 平均10.79頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.66/40（選択性補正込み）・能力順位 13.96/20（279R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.26/40（選択性補正込み）・能力順位 13.54/20（272R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）52R・着順まで的中 2R／的中 78R のうち的中赤字 40R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 50.0%（同じ222Rの実績 57.0%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1148点 PFS 51.5%／WIDE 384点 PFS 94.1%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 113R PFS 67.2% 的中赤字 14/38／OPEN 10R PFS 57.0% 的中赤字 1/4／SOLID 96R PFS 42.9% 的中赤字 24/34／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 219R：実績 55.4% − ミラー 55.6% = Δ -0.2pt（95%区間 -21.8〜22.8、最高1R除き -5.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（26.4%）／保護層の資金比率 0.0（222R）／組だけ的中（三連単は外れ）63R・着順まで的中 46R／的中 120R のうち的中赤字 97R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 45.5%（同じ222Rの実績 52.4%）／券種別 EXACTA 3516点 PFS 48.9%／TRIFECTA 6744点 PFS 51.9%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 113R PFS 53.4% 的中赤字 47/60／OPEN 10R PFS 31.5% 的中赤字 2/3／SOLID 96R PFS 54.5% 的中赤字 45/54／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 219R：実績 52.9% − ミラー 66.6% = Δ -13.7pt（95%区間 -40.8〜16.3、最高1R除き -22.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、117R×3券種）：購入 32／予算で削除 0／予想で除外 107／未生成・券種なし 212／役割馬の行き先 {'PURCHASED': 351}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、117R×3券種）：購入 115／予算で削除 34／予想で除外 117／未生成・券種なし 85／役割馬の行き先 {'PURCHASED': 884, 'BUDGET_COMPRESSED': 393}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 41R／W外 76R、2着が P2 役割 6R）：STATIC 6/41（平均3.73位）／STYLE_COND 10/41（平均3.59位） 救済4・喪失0／MARKET_COND 8/39（平均3.13位） 救済6・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 71R／W外 46R、2着が P2 役割 52R）：STATIC 56/71（平均4.14位）／STYLE_COND 56/71（平均4.06位） 救済1・喪失1／MARKET_COND 65/69（平均3.01位） 救済12・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 189 | 951,210 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 164 | 609,050 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 84 | 462,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 459 | 1,903,350 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 6 | 26,550 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
