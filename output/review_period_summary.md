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

- 反省済みRace 226／PAPER PFS 56.8%／正式推薦 PFS 54.2%
- 第一失敗：{'PREDICTION_ROLE_P2': 39, 'CAPITAL_EFFICIENCY': 74, 'PREDICTION_ROLE_W': 93, 'NONE': 20}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 26 | 47.0 | 61.9 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_W': 7, 'NONE': 2} |
| KOC | 13 | 19.8 | 258.8 | {'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 4, 'PREDICTION_ROLE_W': 4} |
| MIZ | 31 | 37.5 | 46.3 | {'PREDICTION_ROLE_W': 13, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 10, 'NONE': 2} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| SAG | 24 | 31.7 | 22.8 | {'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 5, 'NONE': 1} |
| SON | 36 | 102.8 | 37.8 | {'PREDICTION_ROLE_W': 18, 'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 14} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 226 | 31.4% | 64.6% | 31.4% | 11.9% | 14.6% | 6.2% | 23.0% | 1.52 |
| 正式推薦 | 226 | 31.4% | 58.8% | 58.8% | 74.8% | 100.0% | 69.0% | 39.4% | 1.46 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.4%（無作為9.5%、差+21.9）／P2 平均1.0頭 的中11.9%（無作為9.5%、差+2.5）／P3 平均1.0頭 的中14.6%（無作為9.5%、差+5.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.8%（無作為28.4%、差+30.4）／P2 平均6.0頭 的中74.8%（無作為56.8%、差+18.0）／P3 平均10.81頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.34/40（選択性補正込み）・能力順位 13.93/20（226R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.97/40（選択性補正込み）・能力順位 13.44/20（226R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）53R・着順まで的中 2R／的中 80R のうち的中赤字 41R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 49.5%（同じ226Rの実績 56.8%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1168点 PFS 51.3%／WIDE 391点 PFS 93.2%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 115R PFS 67.2% 的中赤字 14/39／OPEN 10R PFS 57.0% 的中赤字 1/4／SOLID 98R PFS 42.4% 的中赤字 25/35／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 223R：実績 55.2% − ミラー 55.2% = Δ -0.1pt（95%区間 -20.9〜22.6、最高1R除き -4.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（25.9%）／保護層の資金比率 0.0（226R）／組だけ的中（三連単は外れ）65R・着順まで的中 48R／的中 122R のうち的中赤字 97R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 45.3%（同じ226Rの実績 54.2%）／券種別 EXACTA 3585点 PFS 48.6%／TRIFECTA 6914点 PFS 55.4%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 115R PFS 53.6% 的中赤字 47/61／OPEN 10R PFS 31.5% 的中赤字 2/3／SOLID 98R PFS 58.1% 的中赤字 45/55／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 223R：実績 54.6% − ミラー 65.8% = Δ -11.2pt（95%区間 -39.2〜19.0、最高1R除き -20.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、121R×3券種）：購入 33／予算で削除 0／予想で除外 110／未生成・券種なし 220／役割馬の行き先 {'PURCHASED': 363}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、121R×3券種）：購入 118／予算で削除 34／予想で除外 122／未生成・券種なし 89／役割馬の行き先 {'PURCHASED': 913, 'BUDGET_COMPRESSED': 398}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 42R／W外 79R、2着が P2 役割 6R）：STATIC 6/42（平均3.74位）／STYLE_COND 10/42（平均3.6位） 救済4・喪失0／MARKET_COND 9/40（平均3.08位） 救済7・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 72R／W外 49R、2着が P2 役割 52R）：STATIC 57/72（平均4.17位）／STYLE_COND 57/72（平均4.08位） 救済1・喪失1／MARKET_COND 66/70（平均3.01位） 救済12・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 97 | 358,790 | RECURRING |
| P1:ROLE_W_MISS | P1 | 93 | 483,180 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 39 | 234,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 226 | 982,690 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 10,040 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 463／PAPER PFS 58.6%／正式推薦 PFS 73.5%
- 第一失敗：{'NONE': 54, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 128, 'PREDICTION_ROLE_W': 168, 'PREDICTION_ROLE_P2': 76, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 50 | 74.1 | 56.1 | {'NONE': 6, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 7, 'EXACT_ORIENTATION': 1} |
| KOC | 36 | 44.8 | 124.3 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 6, 'NONE': 6, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 12} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 67 | 47.6 | 41.8 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 7, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 18, 'PREDICTION_ROLE_P2': 13, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 60 | 73.8 | 55.4 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 22, 'CAPITAL_EFFICIENCY': 11, 'EXACT_ORIENTATION': 2} |
| SAG | 46 | 46.6 | 29.0 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 11, 'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 13, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 463 | 32.6% | 67.0% | 32.6% | 14.3% | 14.3% | 8.6% | 23.3% | 1.54 |
| 正式推薦 | 425 | 32.2% | 60.5% | 60.5% | 73.4% | 100.0% | 65.9% | 35.1% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.0%（無作為9.6%、差+23.4）／P2 平均1.0頭 的中13.8%（無作為9.6%、差+4.2）／P3 平均1.0頭 的中14.4%（無作為9.6%、差+4.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.8%（無作為28.6%、差+33.2）／P2 平均6.0頭 的中73.6%（無作為57.1%、差+16.4）／P3 平均10.76頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.6/40（選択性補正込み）・能力順位 13.95/20（283R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.16/40（選択性補正込み）・能力順位 13.5/20（276R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）53R・着順まで的中 2R／的中 80R のうち的中赤字 41R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 49.5%（同じ226Rの実績 56.8%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1168点 PFS 51.3%／WIDE 391点 PFS 93.2%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 115R PFS 67.2% 的中赤字 14/39／OPEN 10R PFS 57.0% 的中赤字 1/4／SOLID 98R PFS 42.4% 的中赤字 25/35／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 223R：実績 55.2% − ミラー 55.2% = Δ -0.1pt（95%区間 -20.9〜22.6、最高1R除き -4.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（25.9%）／保護層の資金比率 0.0（226R）／組だけ的中（三連単は外れ）65R・着順まで的中 48R／的中 122R のうち的中赤字 97R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 45.3%（同じ226Rの実績 54.2%）／券種別 EXACTA 3585点 PFS 48.6%／TRIFECTA 6914点 PFS 55.4%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 115R PFS 53.6% 的中赤字 47/61／OPEN 10R PFS 31.5% 的中赤字 2/3／SOLID 98R PFS 58.1% 的中赤字 45/55／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 223R：実績 54.6% − ミラー 65.8% = Δ -11.2pt（95%区間 -39.2〜19.0、最高1R除き -20.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、121R×3券種）：購入 33／予算で削除 0／予想で除外 110／未生成・券種なし 220／役割馬の行き先 {'PURCHASED': 363}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、121R×3券種）：購入 118／予算で削除 34／予想で除外 122／未生成・券種なし 89／役割馬の行き先 {'PURCHASED': 913, 'BUDGET_COMPRESSED': 398}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 42R／W外 79R、2着が P2 役割 6R）：STATIC 6/42（平均3.74位）／STYLE_COND 10/42（平均3.6位） 救済4・喪失0／MARKET_COND 9/40（平均3.08位） 救済7・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 72R／W外 49R、2着が P2 役割 52R）：STATIC 57/72（平均4.17位）／STYLE_COND 57/72（平均4.08位） 救済1・喪失1／MARKET_COND 66/70（平均3.01位） 救済12・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 192 | 957,110 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 164 | 609,050 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 85 | 468,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 463 | 1,915,250 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 7 | 32,450 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
