# 地方版 2026-12-29 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 59／PAPER PFS 70.4%／正式推薦 PFS 72.9%
- 第一失敗：{'PREDICTION_ROLE_W': 22, 'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_P2': 9, 'W_WIDTH_OR_ROLE': 1, 'NONE': 8, 'WINNER_NOT_DISCOVERED': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：7R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 12 | 74.6 | 19.9 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1} |
| KSM | 11 | 28.9 | 41.7 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 114.2 | 146.9 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3, 'NONE': 4, 'PREDICTION_ROLE_P2': 2} |
| OHI | 12 | 115.8 | 84.2 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1, 'WINNER_NOT_DISCOVERED': 1} |
| SON | 12 | 17.0 | 65.5 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 59R／PAPER発走前送信 56／正式試行 57・発走前送信 57（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 57／Signed FINAL 57／KRS5000 57／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 70.4%／正式推薦 72.9%／実購入なし
5. Learning：RESULT署名検証 57／学習状態保存 57／前Raceの学習状態を結合した正式Race 57（Production変更なし）
6. 障害・改善：停止 {'KOC_06': 'DELIVERY_SUBMITTED', 'KOC_07': 'DELIVERY_SUBMITTED', 'OHI_12': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 59 | 39.0% | 64.4% | 39.0% | 27.1% | 13.6% | 13.6% | 20.3% | 1.53 |
| 正式推薦 | 57 | 36.8% | 61.4% | 61.4% | 75.4% | 100.0% | 75.4% | 38.6% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中39.0%（無作為9.7%、差+29.3）／P2 平均1.0頭 的中27.1%（無作為9.7%、差+17.4）／P3 平均1.0頭 的中13.6%（無作為9.7%、差+3.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.4%（無作為29.3%、差+32.1）／P2 平均6.0頭 的中75.4%（無作為58.6%、差+16.9）／P3 平均10.77頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.19/40（選択性補正込み）・能力順位 14.19/20（59R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.46/40（選択性補正込み）・能力順位 14.33/20（57R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,800円（9.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 4R／的中 23R のうち的中赤字 16R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 26.4%（同じ59Rの実績 70.4%）／券種別 EXACTA 28点 PFS 61.1%／TRIFECTA 64点 PFS 85.2%／TRIO 303点 PFS 70.2%／WIDE 98点 PFS 62.2%／WIN 2点 PFS 170.0%／荒れ度（発走前・1番人気オッズ）MID 29R PFS 48.4% 的中赤字 8/10／OPEN 3R PFS 0.0% 的中赤字 0/0／SOLID 23R PFS 106.0% 的中赤字 8/13／UNKNOWN 4R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 55R：実績 74.7% − ミラー 127.3% = Δ -52.7pt（95%区間 -160.7〜29.4、最高1R除き -53.5pt）／市場ミラー対象外 4/59R（2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:OHI_12 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）59R：PARTIAL 55R・UNKNOWN 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 10R、NO_PRE_RACE_ODDS_TRIFECTA 8R、NO_PRE_RACE_ODDS_TRIO 48R、NO_PRE_RACE_ODDS_WIDE 49R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 23,100円（6.8%）／保護層の資金比率 0.0（57R）／組だけ的中（三連単は外れ）14R・着順まで的中 19R／的中 33R のうち的中赤字 24R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 29.6%（同じ57Rの実績 72.9%）／券種別 EXACTA 991点 PFS 105.4%／TRIFECTA 2292点 PFS 59.6%／TRIO 137点 PFS 59.3%／荒れ度（発走前・1番人気オッズ）MID 28R PFS 38.4% 的中赤字 12/15／OPEN 3R PFS 0.0% 的中赤字 0/0／SOLID 23R PFS 125.1% 的中赤字 11/16／UNKNOWN 3R PFS 66.5% 的中赤字 1/2／市場ミラーとの差 54R：実績 73.2% − ミラー 47.2% = Δ 26.0pt（95%区間 -19.2〜75.9、最高1R除き 11.0pt）／市場ミラー対象外 3/57R（2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）57R：COMPUTED 6R・PARTIAL 35R・UNKNOWN 16R、Q_min 平均 0.526・回収割れの決着を含む 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 51R、NO_PRE_RACE_ODDS_TRIFECTA 45R、NO_PRE_RACE_ODDS_TRIO 9R）
- PAPER 実着順の組の行き先（B1・証拠のみ、59R×3券種）：購入 22／予算で削除 0／予想で除外 55／未生成・券種なし 100／役割馬の行き先 {'PURCHASED': 177}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、57R×3券種）：購入 52／予算で削除 11／予想で除外 57／未生成・券種なし 51／役割馬の行き先 {'PURCHASED': 455, 'BUDGET_COMPRESSED': 159}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 36R、2着が P2 役割 10R）：STATIC 10/23（平均3.26位）／STYLE_COND 11/23（平均3.09位） 救済1・喪失0／MARKET_COND 4/22（平均3.18位） 救済1・喪失7
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 35R／W外 22R、2着が P2 役割 26R）：STATIC 27/35（平均3.37位）／STYLE_COND 28/35（平均3.17位） 救済1・喪失0／MARKET_COND 29/33（平均3.24位） 救済6・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 24 | 121,370 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 24 | 99,900 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 9 | 50,470 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 59 | 245,300 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
