# 地方版 2026-12-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 54／PAPER PFS 62.2%／正式推薦 PFS 76.1%
- 第一失敗：{'PREDICTION_ROLE_W': 21, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_P2': 7, 'W_WIDTH_OR_ROLE': 1, 'NONE': 7, 'WINNER_NOT_DISCOVERED': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：6R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 7 | 15.5 | 3.8 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1, 'W_WIDTH_OR_ROLE': 1} |
| KSM | 11 | 28.9 | 41.7 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 114.2 | 146.9 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3, 'NONE': 4, 'PREDICTION_ROLE_P2': 2} |
| OHI | 12 | 115.8 | 84.2 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1, 'WINNER_NOT_DISCOVERED': 1} |
| SON | 12 | 17.0 | 65.5 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 59R／PAPER発走前送信 53／正式試行 54・発走前送信 54（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 54／Signed FINAL 54／KRS5000 54／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 62.2%／正式推薦 76.1%／実購入なし
5. Learning：RESULT署名検証 52／学習状態保存 52／前Raceの学習状態を結合した正式Race 54（Production変更なし）
6. 障害・改善：停止 {'KOC_06': 'DELIVERY_SUBMITTED', 'KOC_07': 'DELIVERY_SUBMITTED', 'OHI_12': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 54 | 37.0% | 63.0% | 37.0% | 25.9% | 13.0% | 11.1% | 18.5% | 1.52 |
| 正式推薦 | 52 | 34.6% | 59.6% | 59.6% | 78.8% | 100.0% | 75.0% | 36.5% | 1.69 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.0%（無作為9.8%、差+27.2）／P2 平均1.0頭 的中25.9%（無作為9.8%、差+16.1）／P3 平均1.0頭 的中13.0%（無作為9.8%、差+3.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.6%（無作為29.6%、差+30.0）／P2 平均6.0頭 的中78.8%（無作為59.2%、差+19.6）／P3 平均10.69頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.76/40（選択性補正込み）・能力順位 14.11/20（54R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.35/40（選択性補正込み）・能力順位 14.36/20（52R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（8.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 2R／的中 20R のうち的中赤字 15R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 25.8%（同じ54Rの実績 62.2%）／券種別 EXACTA 22点 PFS 46.4%／TRIFECTA 48点 PFS 25.4%／TRIO 278点 PFS 68.3%／WIDE 92点 PFS 64.3%／WIN 2点 PFS 170.0%／荒れ度（発走前・1番人気オッズ）MID 27R PFS 51.9% 的中赤字 8/10／OPEN 3R PFS 0.0% 的中赤字 0/0／SOLID 20R PFS 89.3% 的中赤字 7/10／UNKNOWN 4R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 50R：実績 66.4% − ミラー 134.8% = Δ -68.4pt（95%区間 -185.8〜13.3、最高1R除き -69.6pt）／市場ミラー対象外 4/54R（2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:OHI_12 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）54R：PARTIAL 50R・UNKNOWN 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 8R、NO_PRE_RACE_ODDS_TRIFECTA 6R、NO_PRE_RACE_ODDS_TRIO 46R、NO_PRE_RACE_ODDS_WIDE 46R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 23,100円（7.4%）／保護層の資金比率 0.0（52R）／組だけ的中（三連単は外れ）12R・着順まで的中 17R／的中 30R のうち的中赤字 22R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 26.8%（同じ52Rの実績 76.1%）／券種別 EXACTA 920点 PFS 112.1%／TRIFECTA 2105点 PFS 61.5%／TRIO 95点 PFS 52.1%／荒れ度（発走前・1番人気オッズ）MID 26R PFS 39.3% 的中赤字 11/14／OPEN 3R PFS 0.0% 的中赤字 0/0／SOLID 20R PFS 136.8% 的中赤字 10/14／UNKNOWN 3R PFS 66.5% 的中赤字 1/2／市場ミラーとの差 49R：実績 76.7% − ミラー 41.8% = Δ 34.8pt（95%区間 -10.4〜91.4、最高1R除き 18.4pt）／市場ミラー対象外 3/52R（2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）52R：COMPUTED 4R・PARTIAL 32R・UNKNOWN 16R、Q_min 平均 0.789・回収割れの決着を含む 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 48R、NO_PRE_RACE_ODDS_TRIFECTA 43R、NO_PRE_RACE_ODDS_TRIO 9R）
- PAPER 実着順の組の行き先（B1・証拠のみ、54R×3券種）：購入 16／予算で削除 0／予想で除外 52／未生成・券種なし 94／役割馬の行き先 {'PURCHASED': 162}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、52R×3券種）：購入 47／予算で削除 11／予想で除外 51／未生成・券種なし 47／役割馬の行き先 {'PURCHASED': 402, 'BUDGET_COMPRESSED': 154}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 34R、2着が P2 役割 8R）：STATIC 8/20（平均3.5位）／STYLE_COND 9/20（平均3.35位） 救済1・喪失0／MARKET_COND 4/19（平均3.16位） 救済1・喪失5
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 31R／W外 21R、2着が P2 役割 24R）：STATIC 25/31（平均3.19位）／STYLE_COND 26/31（平均2.97位） 救済1・喪失0／MARKET_COND 25/29（平均3.28位） 救済4・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 23 | 115,370 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 22 | 93,090 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 41,650 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 54 | 226,490 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
