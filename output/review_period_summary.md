# 地方版 週次 2026-W48（自動・推薦試算・実購入なし）

- 反省済みRace 257／PAPER PFS 56.4%／正式推薦 PFS 54.6%
- 第一失敗：{'PREDICTION_ROLE_P2': 45, 'CAPITAL_EFFICIENCY': 86, 'PREDICTION_ROLE_W': 101, 'NONE': 25}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 31 | 58.0 | 60.5 | {'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 7, 'NONE': 4} |
| KOC | 24 | 36.5 | 174.5 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 6, 'NONE': 6, 'PREDICTION_ROLE_W': 7} |
| MIZ | 36 | 33.4 | 50.8 | {'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 13, 'NONE': 3} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| SAG | 34 | 32.5 | 25.3 | {'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 9, 'NONE': 1} |
| SON | 36 | 102.8 | 37.8 | {'PREDICTION_ROLE_W': 18, 'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 14} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 257 | 31.5% | 65.0% | 31.5% | 11.3% | 14.4% | 5.4% | 23.3% | 1.52 |
| 正式推薦 | 257 | 33.5% | 60.7% | 60.7% | 75.1% | 100.0% | 72.4% | 38.9% | 1.47 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.5%（無作為9.5%、差+22.0）／P2 平均1.0頭 的中11.3%（無作為9.5%、差+1.8）／P3 平均1.0頭 的中14.4%（無作為9.5%、差+4.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.7%（無作為28.6%、差+32.1）／P2 平均6.0頭 的中75.1%（無作為57.1%、差+18.0）／P3 平均10.76頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.34/40（選択性補正込み）・能力順位 13.92/20（257R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.13/40（選択性補正込み）・能力順位 13.52/20（257R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,600円（4.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）61R・着順まで的中 2R／的中 95R のうち的中赤字 49R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 53.8%（同じ257Rの実績 56.4%）／券種別 EXACTA 76点 PFS 32.6%／TRIFECTA 128点 PFS 12.5%／TRIO 1325点 PFS 51.4%／WIDE 453点 PFS 87.9%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 128R PFS 61.9% 的中赤字 17/42／OPEN 12R PFS 48.2% 的中赤字 1/4／SOLID 114R PFS 48.5% 的中赤字 30/47／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 254R：実績 54.9% − ミラー 53.3% = Δ 1.6pt（95%区間 -17.4〜22.3、最高1R除き -2.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（22.8%）／保護層の資金比率 0.0（257R）／組だけ的中（三連単は外れ）70R・着順まで的中 59R／的中 146R のうち的中赤字 114R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 58.3%（同じ257Rの実績 54.6%）／券種別 EXACTA 4131点 PFS 53.4%／TRIFECTA 8228点 PFS 54.1%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 128R PFS 52.2% 的中赤字 53/70／OPEN 12R PFS 82.2% 的中赤字 2/5／SOLID 114R PFS 55.3% 的中赤字 56/68／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 254R：実績 55.0% − ミラー 66.6% = Δ -11.6pt（95%区間 -37.6〜15.6、最高1R除き -19.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、152R×3券種）：購入 41／予算で削除 0／予想で除外 133／未生成・券種なし 282／役割馬の行き先 {'PURCHASED': 456}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、152R×3券種）：購入 153／予算で削除 45／予想で除外 141／未生成・券種なし 117／役割馬の行き先 {'PURCHASED': 1149, 'BUDGET_COMPRESSED': 484}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 52R／W外 100R、2着が P2 役割 8R）：STATIC 8/52（平均3.71位）／STYLE_COND 11/52（平均3.6位） 救済4・喪失1／MARKET_COND 13/50（平均2.98位） 救済11・喪失5
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 95R／W外 57R、2着が P2 役割 69R）：STATIC 75/95（平均4.19位）／STYLE_COND 75/95（平均4.09位） 救済1・喪失1／MARKET_COND 86/93（平均3.15位） 救済16・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 114 | 432,070 | RECURRING |
| P1:ROLE_W_MISS | P1 | 101 | 514,020 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 45 | 270,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 257 | 1,097,970 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 10,040 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 週次 2026-W49（自動・推薦試算・実購入なし）

- 反省済みRace 8／PAPER PFS 9.7%／正式推薦 PFS 215.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 3 | 17.1 | 16.9 | {'CAPITAL_EFFICIENCY': 3} |
| MIZ | 5 | 6.1 | 333.8 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 1} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 8 | 62.5% | 75.0% | 62.5% | 0.0% | 25.0% | 12.5% | 12.5% | 1.75 |
| 正式推薦 | 8 | 50.0% | 87.5% | 87.5% | 62.5% | 100.0% | 100.0% | 37.5% | 1.75 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中62.5%（無作為11.2%、差+51.3）／P2 平均1.0頭 的中0.0%（無作為11.2%、差-11.2）／P3 平均1.0頭 的中25.0%（無作為11.2%、差+13.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中87.5%（無作為33.5%、差+54.0）／P2 平均6.0頭 的中62.5%（無作為67.0%、差-4.5）／P3 平均9.25頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.0/40（選択性補正込み）・能力順位 13.98/20（8R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.13/40（選択性補正込み）・能力順位 13.64/20（8R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（9.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）1R・着順まで的中 0R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 26.0%（同じ8Rの実績 9.7%）／券種別 EXACTA 3点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 40点 PFS 5.8%／WIDE 14点 PFS 28.6%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 18.0% 的中赤字 2/2／SOLID 3R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 8R：実績 9.7% − ミラー 68.6% = Δ -58.9pt（95%区間 -173.0〜5.0、最高1R除き -66.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（8R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 5R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 26.6%（同じ8Rの実績 215.0%）／券種別 EXACTA 153点 PFS 129.7%／TRIFECTA 327点 PFS 254.9%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 341.2% 的中赤字 2/3／SOLID 3R PFS 4.6% 的中赤字 2/2／市場ミラーとの差 8R：実績 215.0% − ミラー 36.5% = Δ 178.5pt（95%区間 -77.2〜616.2、最高1R除き -32.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 1／予算で削除 0／予想で除外 9／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 24}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 8／予算で削除 2／予想で除外 6／未生成・券種なし 8／役割馬の行き先 {'BUDGET_COMPRESSED': 13, 'PURCHASED': 61}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 3R、2着が P2 役割 0R）：STATIC 0/5（平均4.0位）／STYLE_COND 0/5（平均4.0位） 救済0・喪失0／MARKET_COND 1/5（平均3.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 1R、2着が P2 役割 5R）：STATIC 5/7（平均4.14位）／STYLE_COND 5/7（平均4.0位） 救済0・喪失0／MARKET_COND 6/7（平均2.57位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 4 | 19,970 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_W_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 8 | 37,970 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>

# 地方版 月次 2026-11（自動・推薦試算・実購入なし）

- 反省済みRace 502／PAPER PFS 57.4%／正式推薦 PFS 74.9%
- 第一失敗：{'NONE': 60, 'WINNER_DISCOVERED_LOW': 9, 'THIRD_MISS': 3, 'P2_MISS': 6, 'WINNER_NOT_DISCOVERED': 3, 'W_WIDTH_OR_ROLE': 12, 'CAPITAL_EFFICIENCY': 144, 'PREDICTION_ROLE_W': 177, 'PREDICTION_ROLE_P2': 84, 'EXACT_ORIENTATION': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 58 | 75.4 | 53.3 | {'NONE': 8, 'WINNER_DISCOVERED_LOW': 2, 'THIRD_MISS': 1, 'P2_MISS': 2, 'WINNER_NOT_DISCOVERED': 1, 'W_WIDTH_OR_ROLE': 2, 'CAPITAL_EFFICIENCY': 22, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 8, 'EXACT_ORIENTATION': 1} |
| KOC | 47 | 48.0 | 111.7 | {'WINNER_DISCOVERED_LOW': 3, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 7, 'NONE': 8, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 15} |
| KSM | 36 | 50.0 | 317.6 | {'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 8, 'NONE': 7} |
| MIZ | 77 | 42.2 | 67.1 | {'P2_MISS': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 5, 'NONE': 9, 'THIRD_MISS': 1, 'WINNER_NOT_DISCOVERED': 1, 'CAPITAL_EFFICIENCY': 21, 'PREDICTION_ROLE_W': 20, 'PREDICTION_ROLE_P2': 15, 'EXACT_ORIENTATION': 1} |
| NGY | 48 | 51.9 | 46.3 | {'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 14, 'NONE': 6, 'PREDICTION_ROLE_P2': 8} |
| OHI | 60 | 73.8 | 55.4 | {'THIRD_MISS': 1, 'WINNER_DISCOVERED_LOW': 2, 'NONE': 10, 'W_WIDTH_OR_ROLE': 2, 'WINNER_NOT_DISCOVERED': 1, 'P2_MISS': 1, 'PREDICTION_ROLE_P2': 8, 'PREDICTION_ROLE_W': 22, 'CAPITAL_EFFICIENCY': 11, 'EXACT_ORIENTATION': 2} |
| SAG | 56 | 44.6 | 29.4 | {'W_WIDTH_OR_ROLE': 2, 'WINNER_DISCOVERED_LOW': 1, 'PREDICTION_ROLE_P2': 15, 'PREDICTION_ROLE_W': 20, 'CAPITAL_EFFICIENCY': 15, 'NONE': 3} |
| SON | 72 | 62.3 | 47.3 | {'PREDICTION_ROLE_W': 34, 'CAPITAL_EFFICIENCY': 24, 'PREDICTION_ROLE_P2': 9, 'NONE': 5} |
| URW | 48 | 65.7 | 35.5 | {'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 20, 'NONE': 4, 'PREDICTION_ROLE_P2': 8} |

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 502 | 33.1% | 67.1% | 33.1% | 13.5% | 14.3% | 8.2% | 23.3% | 1.54 |
| 正式推薦 | 464 | 33.6% | 61.9% | 61.9% | 73.5% | 100.0% | 68.5% | 35.1% | 1.45 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.5%（無作為9.6%、差+23.9）／P2 平均1.0頭 的中12.9%（無作為9.6%、差+3.3）／P3 平均1.0頭 的中14.5%（無作為9.6%、差+4.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.3%（無作為28.8%、差+34.5）／P2 平均6.0頭 的中73.6%（無作為57.5%、差+16.1）／P3 平均10.7頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.66/40（選択性補正込み）・能力順位 13.94/20（322R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.27/40（選択性補正込み）・能力順位 13.56/20（315R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 10,200円（4.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）62R・着順まで的中 2R／的中 97R のうち的中赤字 51R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 52.9%（同じ265Rの実績 54.9%）／券種別 EXACTA 79点 PFS 31.4%／TRIFECTA 136点 PFS 11.8%／TRIO 1365点 PFS 50.1%／WIDE 467点 PFS 86.1%／WIN 14点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 133R PFS 60.3% 的中赤字 19/44／OPEN 12R PFS 48.2% 的中赤字 1/4／SOLID 117R PFS 47.0% 的中赤字 30/47／UNKNOWN 3R PFS 152.7% 的中赤字 1/2／市場ミラーとの差 262R：実績 53.5% − ミラー 53.8% = Δ -0.4pt（95%区間 -18.5〜19.5、最高1R除き -4.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 351,200円（22.1%）／保護層の資金比率 0.0（265R）／組だけ的中（三連単は外れ）72R・着順まで的中 62R／的中 151R のうち的中赤字 118R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 57.4%（同じ265Rの実績 59.5%）／券種別 EXACTA 4284点 PFS 56.1%／TRIFECTA 8555点 PFS 61.7%／TRIO 3060点 PFS 57.8%／荒れ度（発走前・1番人気オッズ）MID 133R PFS 63.1% 的中赤字 55/73／OPEN 12R PFS 82.2% 的中赤字 2/5／SOLID 117R PFS 54.0% 的中赤字 58/70／UNKNOWN 3R PFS 21.7% 的中赤字 3/3／市場ミラーとの差 262R：実績 59.9% − ミラー 65.7% = Δ -5.8pt（95%区間 -33.2〜24.9、最高1R除き -13.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、160R×3券種）：購入 42／予算で削除 0／予想で除外 142／未生成・券種なし 296／役割馬の行き先 {'PURCHASED': 480}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、160R×3券種）：購入 161／予算で削除 47／予想で除外 147／未生成・券種なし 125／役割馬の行き先 {'PURCHASED': 1210, 'BUDGET_COMPRESSED': 497}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 57R／W外 103R、2着が P2 役割 8R）：STATIC 8/57（平均3.74位）／STYLE_COND 11/57（平均3.63位） 救済4・喪失1／MARKET_COND 14/55（平均2.98位） 救済12・喪失5
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 102R／W外 58R、2着が P2 役割 74R）：STATIC 80/102（平均4.19位）／STYLE_COND 80/102（平均4.09位） 救済1・喪失1／MARKET_COND 92/100（平均3.11位） 救済17・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:FORMAL_HOLD:SOURCE_FREEZE | P0 | 5 | 3,540 | RECURRING |
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 35,780 | RECURRING |
| P1:ROLE_W_MISS | P1 | 201 | 993,950 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 185 | 702,300 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 93 | 516,660 | RECURRING |
| P1:ROLE_P3_MISS | P1 | 3 | 880 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 502 | 2,068,500 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 7 | 32,450 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
