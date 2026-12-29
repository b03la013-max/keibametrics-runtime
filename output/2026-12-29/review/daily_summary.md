# 地方版 2026-12-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 56／PAPER PFS 65.6%／正式推薦 PFS 75.9%
- 第一失敗：{'PREDICTION_ROLE_W': 21, 'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_P2': 7, 'W_WIDTH_OR_ROLE': 1, 'NONE': 8, 'WINNER_NOT_DISCOVERED': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：6R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 9 | 48.3 | 20.7 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1} |
| KSM | 11 | 28.9 | 41.7 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 114.2 | 146.9 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3, 'NONE': 4, 'PREDICTION_ROLE_P2': 2} |
| OHI | 12 | 115.8 | 84.2 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1, 'WINNER_NOT_DISCOVERED': 1} |
| SON | 12 | 17.0 | 65.5 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 59R／PAPER発走前送信 55／正式試行 56・発走前送信 56（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 56／Signed FINAL 56／KRS5000 56／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 65.6%／正式推薦 75.9%／実購入なし
5. Learning：RESULT署名検証 55／学習状態保存 55／前Raceの学習状態を結合した正式Race 56（Production変更なし）
6. 障害・改善：停止 {'KOC_06': 'DELIVERY_SUBMITTED', 'KOC_07': 'DELIVERY_SUBMITTED', 'OHI_12': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 56 | 37.5% | 64.3% | 37.5% | 26.8% | 12.5% | 12.5% | 19.6% | 1.54 |
| 正式推薦 | 54 | 35.2% | 61.1% | 61.1% | 79.6% | 100.0% | 75.9% | 38.9% | 1.72 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.5%（無作為9.8%、差+27.7）／P2 平均1.0頭 的中26.8%（無作為9.8%、差+17.0）／P3 平均1.0頭 的中12.5%（無作為9.8%、差+2.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.1%（無作為29.4%、差+31.7）／P2 平均6.0頭 的中79.6%（無作為58.9%、差+20.7）／P3 平均10.74頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.0/40（選択性補正込み）・能力順位 14.19/20（56R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.65/40（選択性補正込み）・能力順位 14.5/20（54R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（9.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 3R／的中 22R のうち的中赤字 16R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 24.7%（同じ56Rの実績 65.6%）／券種別 EXACTA 25点 PFS 57.6%／TRIFECTA 56点 PFS 50.2%／TRIO 288点 PFS 68.8%／WIDE 94点 PFS 64.9%／WIN 2点 PFS 170.0%／荒れ度（発走前・1番人気オッズ）MID 27R PFS 51.9% 的中赤字 8/10／OPEN 3R PFS 0.0% 的中赤字 0/0／SOLID 22R PFS 93.7% 的中赤字 8/12／UNKNOWN 4R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 52R：実績 69.8% − ミラー 127.7% = Δ -57.9pt（95%区間 -172.9〜24.7、最高1R除き -58.9pt）／市場ミラー対象外 4/56R（2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:OHI_12 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）56R：PARTIAL 52R・UNKNOWN 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 9R、NO_PRE_RACE_ODDS_TRIFECTA 7R、NO_PRE_RACE_ODDS_TRIO 47R、NO_PRE_RACE_ODDS_WIDE 47R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 23,100円（7.1%）／保護層の資金比率 0.0（54R）／組だけ的中（三連単は外れ）12R・着順まで的中 19R／的中 32R のうち的中赤字 23R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 25.9%（同じ54Rの実績 75.9%）／券種別 EXACTA 948点 PFS 110.1%／TRIFECTA 2186点 PFS 62.5%／TRIO 106点 PFS 46.7%／荒れ度（発走前・1番人気オッズ）MID 26R PFS 39.3% 的中赤字 11/14／OPEN 3R PFS 0.0% 的中赤字 0/0／SOLID 22R PFS 130.8% 的中赤字 11/16／UNKNOWN 3R PFS 66.5% 的中赤字 1/2／市場ミラーとの差 51R：実績 76.5% − ミラー 40.6% = Δ 35.8pt（95%区間 -8.5〜89.0、最高1R除き 20.1pt）／市場ミラー対象外 3/54R（2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）54R：COMPUTED 5R・PARTIAL 33R・UNKNOWN 16R、Q_min 平均 0.631・回収割れの決着を含む 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 49R、NO_PRE_RACE_ODDS_TRIFECTA 44R、NO_PRE_RACE_ODDS_TRIO 9R）
- PAPER 実着順の組の行き先（B1・証拠のみ、56R×3券種）：購入 19／予算で削除 0／予想で除外 53／未生成・券種なし 96／役割馬の行き先 {'PURCHASED': 168}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、54R×3券種）：購入 51／予算で削除 11／予想で除外 51／未生成・券種なし 49／役割馬の行き先 {'PURCHASED': 424, 'BUDGET_COMPRESSED': 156}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 35R、2着が P2 役割 9R）：STATIC 9/21（平均3.38位）／STYLE_COND 10/21（平均3.24位） 救済1・喪失0／MARKET_COND 4/20（平均3.25位） 救済1・喪失6
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 33R／W外 21R、2着が P2 役割 26R）：STATIC 27/33（平均3.06位）／STYLE_COND 28/33（平均2.85位） 救済1・喪失0／MARKET_COND 27/31（平均3.29位） 救済4・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 23 | 115,370 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 23 | 97,080 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 41,650 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 56 | 230,480 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
