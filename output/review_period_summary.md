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

- 反省済みRace 234／PAPER PFS 56.9%／正式推薦 PFS 53.7%
- 第一失敗：{'PREDICTION_ROLE_P2': 41, 'CAPITAL_EFFICIENCY': 78, 'PREDICTION_ROLE_W': 94, 'NONE': 21}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 28 | 49.8 | 62.9 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 7, 'NONE': 3} |
| KOC | 15 | 26.9 | 226.7 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 2, 'NONE': 4, 'PREDICTION_ROLE_W': 4} |
| MIZ | 33 | 35.5 | 46.4 | {'PREDICTION_ROLE_W': 13, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 12, 'NONE': 2} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| SAG | 26 | 34.1 | 22.3 | {'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 6, 'NONE': 1} |
| SON | 36 | 102.8 | 37.8 | {'PREDICTION_ROLE_W': 18, 'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 14} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 234 | 30.8% | 65.0% | 30.8% | 11.5% | 14.5% | 6.0% | 23.5% | 1.52 |
| 正式推薦 | 234 | 32.1% | 59.8% | 59.8% | 74.8% | 100.0% | 70.1% | 39.3% | 1.47 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.8%（無作為9.5%、差+21.3）／P2 平均1.0頭 的中11.5%（無作為9.5%、差+2.0）／P3 平均1.0頭 的中14.5%（無作為9.5%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.8%（無作為28.5%、差+31.4）／P2 平均6.0頭 的中74.8%（無作為56.9%、差+17.9）／P3 平均10.8頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.26/40（選択性補正込み）・能力順位 13.91/20（234R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.05/40（選択性補正込み）・能力順位 13.47/20（234R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）56R・着順まで的中 2R／的中 84R のうち的中赤字 42R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 55.4%（同じ234Rの実績 56.9%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1208点 PFS 51.5%／WIDE 407点 PFS 92.0%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 119R PFS 65.4% 的中赤字 15/40／OPEN 10R PFS 57.0% 的中赤字 1/4／SOLID 102R PFS 44.7% 的中赤字 25/38／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 231R：実績 55.3% − ミラー 53.8% = Δ 1.5pt（95%区間 -19.8〜23.9、最高1R除き -2.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（25.0%）／保護層の資金比率 0.0（234R）／組だけ的中（三連単は外れ）65R・着順まで的中 51R／的中 128R のうち的中赤字 102R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 62.4%（同じ234Rの実績 53.7%）／券種別 EXACTA 3726点 PFS 50.4%／TRIFECTA 7253点 PFS 53.6%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 119R PFS 53.6% 的中赤字 48/63／OPEN 10R PFS 31.5% 的中赤字 2/3／SOLID 102R PFS 56.9% 的中赤字 49/59／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 231R：実績 54.1% − ミラー 64.4% = Δ -10.3pt（95%区間 -36.5〜19.6、最高1R除き -19.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、129R×3券種）：購入 36／予算で削除 0／予想で除外 115／未生成・券種なし 236／役割馬の行き先 {'PURCHASED': 387}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、129R×3券種）：購入 127／予算で削除 38／予想で除外 126／未生成・券種なし 96／役割馬の行き先 {'PURCHASED': 973, 'BUDGET_COMPRESSED': 421}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 43R／W外 86R、2着が P2 役割 6R）：STATIC 6/43（平均3.72位）／STYLE_COND 10/43（平均3.6位） 救済4・喪失0／MARKET_COND 9/41（平均3.12位） 救済7・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 79R／W外 50R、2着が P2 役割 57R）：STATIC 62/79（平均4.16位）／STYLE_COND 62/79（平均4.09位） 救済1・喪失1／MARKET_COND 71/77（平均3.17位） 救済13・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 102 | 376,640 | RECURRING |
| P1:ROLE_W_MISS | P1 | 94 | 487,230 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 41 | 246,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 234 | 1,012,540 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 10,040 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 471／PAPER PFS 58.6%／正式推薦 PFS 72.9%
- 第一失敗：{'NONE': 55, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 132, 'PREDICTION_ROLE_W': 169, 'PREDICTION_ROLE_P2': 78, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 52 | 74.8 | 57.0 | {'NONE': 7, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 7, 'EXACT_ORIENTATION': 1} |
| KOC | 38 | 46.5 | 118.1 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 7, 'NONE': 6, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_W': 12} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 69 | 46.4 | 42.1 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 7, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_W': 18, 'PREDICTION_ROLE_P2': 13, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 60 | 73.8 | 55.4 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 22, 'CAPITAL_EFFICIENCY': 11, 'EXACT_ORIENTATION': 2} |
| SAG | 48 | 47.3 | 28.4 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 12, 'PREDICTION_ROLE_W': 17, 'CAPITAL_EFFICIENCY': 13, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 471 | 32.3% | 67.1% | 32.3% | 14.0% | 14.2% | 8.5% | 23.6% | 1.54 |
| 正式推薦 | 433 | 32.6% | 61.0% | 61.0% | 73.4% | 100.0% | 66.5% | 35.1% | 1.44 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.5%（無作為9.6%、差+22.9）／P2 平均1.0頭 的中13.5%（無作為9.6%、差+3.9）／P3 平均1.0頭 的中14.3%（無作為9.6%、差+4.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.4%（無作為28.6%、差+33.7）／P2 平均6.0頭 的中73.6%（無作為57.2%、差+16.4）／P3 平均10.76頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.53/40（選択性補正込み）・能力順位 13.93/20（291R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.22/40（選択性補正込み）・能力順位 13.52/20（284R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（5.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）56R・着順まで的中 2R／的中 84R のうち的中赤字 42R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 55.4%（同じ234Rの実績 56.9%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1208点 PFS 51.5%／WIDE 407点 PFS 92.0%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 119R PFS 65.4% 的中赤字 15/40／OPEN 10R PFS 57.0% 的中赤字 1/4／SOLID 102R PFS 44.7% 的中赤字 25/38／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 231R：実績 55.3% − ミラー 53.8% = Δ 1.5pt（95%区間 -19.8〜23.9、最高1R除き -2.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（25.0%）／保護層の資金比率 0.0（234R）／組だけ的中（三連単は外れ）65R・着順まで的中 51R／的中 128R のうち的中赤字 102R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 62.4%（同じ234Rの実績 53.7%）／券種別 EXACTA 3726点 PFS 50.4%／TRIFECTA 7253点 PFS 53.6%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 119R PFS 53.6% 的中赤字 48/63／OPEN 10R PFS 31.5% 的中赤字 2/3／SOLID 102R PFS 56.9% 的中赤字 49/59／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 231R：実績 54.1% − ミラー 64.4% = Δ -10.3pt（95%区間 -36.5〜19.6、最高1R除き -19.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、129R×3券種）：購入 36／予算で削除 0／予想で除外 115／未生成・券種なし 236／役割馬の行き先 {'PURCHASED': 387}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、129R×3券種）：購入 127／予算で削除 38／予想で除外 126／未生成・券種なし 96／役割馬の行き先 {'PURCHASED': 973, 'BUDGET_COMPRESSED': 421}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 43R／W外 86R、2着が P2 役割 6R）：STATIC 6/43（平均3.72位）／STYLE_COND 10/43（平均3.6位） 救済4・喪失0／MARKET_COND 9/41（平均3.12位） 救済7・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 79R／W外 50R、2着が P2 役割 57R）：STATIC 62/79（平均4.16位）／STYLE_COND 62/79（平均4.09位） 救済1・喪失1／MARKET_COND 71/77（平均3.17位） 救済13・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 193 | 961,160 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 169 | 626,900 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 87 | 480,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 471 | 1,945,100 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 7 | 32,450 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
