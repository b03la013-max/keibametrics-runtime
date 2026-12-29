# 地方版 2026-12-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 55／PAPER PFS 66.2%／正式推薦 PFS 75.3%
- 第一失敗：{'PREDICTION_ROLE_W': 21, 'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_P2': 7, 'W_WIDTH_OR_ROLE': 1, 'NONE': 7, 'WINNER_NOT_DISCOVERED': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：6R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 8 | 50.4 | 8.1 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'W_WIDTH_OR_ROLE': 1} |
| KSM | 11 | 28.9 | 41.7 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 114.2 | 146.9 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3, 'NONE': 4, 'PREDICTION_ROLE_P2': 2} |
| OHI | 12 | 115.8 | 84.2 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1, 'WINNER_NOT_DISCOVERED': 1} |
| SON | 12 | 17.0 | 65.5 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 59R／PAPER発走前送信 54／正式試行 55・発走前送信 55（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 55／Signed FINAL 55／KRS5000 55／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 66.2%／正式推薦 75.3%／実購入なし
5. Learning：RESULT署名検証 54／学習状態保存 54／前Raceの学習状態を結合した正式Race 55（Production変更なし）
6. 障害・改善：停止 {'KOC_06': 'DELIVERY_SUBMITTED', 'KOC_07': 'DELIVERY_SUBMITTED', 'OHI_12': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 55 | 38.2% | 63.6% | 38.2% | 27.3% | 12.7% | 12.7% | 20.0% | 1.53 |
| 正式推薦 | 53 | 35.8% | 60.4% | 60.4% | 79.2% | 100.0% | 75.5% | 37.7% | 1.7 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.2%（無作為9.8%、差+28.4）／P2 平均1.0頭 的中27.3%（無作為9.8%、差+17.5）／P3 平均1.0頭 的中12.7%（無作為9.8%、差+2.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.4%（無作為29.5%、差+30.8）／P2 平均6.0頭 的中79.2%（無作為59.1%、差+20.2）／P3 平均10.72頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.02/40（選択性補正込み）・能力順位 14.18/20（55R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.5/40（選択性補正込み）・能力順位 14.43/20（53R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（9.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 3R／的中 21R のうち的中赤字 15R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 24.9%（同じ55Rの実績 66.2%）／券種別 EXACTA 25点 PFS 57.6%／TRIFECTA 56点 PFS 50.2%／TRIO 283点 PFS 70.0%／WIDE 92点 PFS 64.3%／WIN 2点 PFS 170.0%／荒れ度（発走前・1番人気オッズ）MID 27R PFS 51.9% 的中赤字 8/10／OPEN 3R PFS 0.0% 的中赤字 0/0／SOLID 21R PFS 96.0% 的中赤字 7/11／UNKNOWN 4R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 51R：実績 70.5% − ミラー 129.8% = Δ -59.3pt（95%区間 -172.0〜25.4、最高1R除き -60.3pt）／市場ミラー対象外 4/55R（2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:OHI_12 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）55R：PARTIAL 51R・UNKNOWN 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 9R、NO_PRE_RACE_ODDS_TRIFECTA 7R、NO_PRE_RACE_ODDS_TRIO 47R、NO_PRE_RACE_ODDS_WIDE 46R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 23,100円（7.3%）／保護層の資金比率 0.0（53R）／組だけ的中（三連単は外れ）12R・着順まで的中 18R／的中 31R のうち的中赤字 23R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 26.3%（同じ53Rの実績 75.3%）／券種別 EXACTA 935点 PFS 110.7%／TRIFECTA 2143点 PFS 61.1%／TRIO 102点 PFS 48.5%／荒れ度（発走前・1番人気オッズ）MID 26R PFS 39.3% 的中赤字 11/14／OPEN 3R PFS 0.0% 的中赤字 0/0／SOLID 21R PFS 131.8% 的中赤字 11/15／UNKNOWN 3R PFS 66.5% 的中赤字 1/2／市場ミラーとの差 50R：実績 75.8% − ミラー 41.1% = Δ 34.7pt（95%区間 -9.3〜87.5、最高1R除き 18.6pt）／市場ミラー対象外 3/53R（2026-12-29:KSM_01 NO_PREPOST_POPULARITY、2026-12-29:MIZ_01 NO_PREPOST_POPULARITY、2026-12-29:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）53R：COMPUTED 4R・PARTIAL 33R・UNKNOWN 16R、Q_min 平均 0.789・回収割れの決着を含む 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 49R、NO_PRE_RACE_ODDS_TRIFECTA 44R、NO_PRE_RACE_ODDS_TRIO 9R）
- PAPER 実着順の組の行き先（B1・証拠のみ、55R×3券種）：購入 19／予算で削除 0／予想で除外 52／未生成・券種なし 94／役割馬の行き先 {'PURCHASED': 165}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、53R×3券種）：購入 49／予算で削除 11／予想で除外 51／未生成・券種なし 48／役割馬の行き先 {'PURCHASED': 413, 'BUDGET_COMPRESSED': 155}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 34R、2着が P2 役割 9R）：STATIC 9/21（平均3.38位）／STYLE_COND 10/21（平均3.24位） 救済1・喪失0／MARKET_COND 4/20（平均3.25位） 救済1・喪失6
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 32R／W外 21R、2着が P2 役割 25R）：STATIC 26/32（平均3.12位）／STYLE_COND 27/32（平均2.91位） 救済1・喪失0／MARKET_COND 26/30（平均3.33位） 救済4・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 23 | 115,370 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 23 | 97,080 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 41,650 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 55 | 230,480 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
