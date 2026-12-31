# 地方版 2026-12-31 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 58／PAPER PFS 253.4%／正式推薦 PFS 74.8%
- 第一失敗：{'PREDICTION_ROLE_W': 19, 'CAPITAL_EFFICIENCY': 23, 'NONE': 11, 'PREDICTION_ROLE_P2': 5}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：4R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 11 | 31.4 | 22.7 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| KSM | 11 | 47.4 | 34.2 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| MIZ | 12 | 54.6 | 108.4 | {'NONE': 5, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |
| OHI | 12 | 1129.1 | 177.9 | {'PREDICTION_ROLE_W': 3, 'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 29.8 | 22.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 59R／PAPER発走前送信 59／正式試行 59・発走前送信 59（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 59／Signed FINAL 59／KRS5000 59／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 253.4%／正式推薦 74.8%／実購入なし
5. Learning：RESULT署名検証 58／学習状態保存 58／前Raceの学習状態を結合した正式Race 59（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 58 | 29.3% | 67.2% | 29.3% | 13.8% | 22.4% | 3.4% | 31.0% | 1.72 |
| 正式推薦 | 58 | 25.9% | 67.2% | 67.2% | 84.5% | 100.0% | 74.1% | 37.9% | 1.78 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.3%（無作為10.1%、差+19.2）／P2 平均1.0頭 的中13.8%（無作為10.1%、差+3.7）／P3 平均1.0頭 的中22.4%（無作為10.1%、差+12.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.2%（無作為30.3%、差+36.9）／P2 平均6.0頭 的中84.5%（無作為60.6%、差+23.8）／P3 平均10.29頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.14/40（選択性補正込み）・能力順位 13.92/20（58R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.92/40（選択性補正込み）・能力順位 14.43/20（58R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（2.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）17R・着順まで的中 1R／的中 22R のうち的中赤字 12R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 41.0%（同じ58Rの実績 252.8%）／券種別 EXACTA 20点 PFS 17.0%／TRIFECTA 16点 PFS 33.1%／TRIO 300点 PFS 307.7%（返還 100円・1R、返還後の有効投資 29,900円で PFS 308.7%）／WIDE 98点 PFS 187.0%／WIN 7点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 29R PFS 35.1% 的中赤字 5/9／OPEN 4R PFS 3371.1% 的中赤字 0/1／SOLID 22R PFS 47.9% 的中赤字 6/10／UNKNOWN 3R PFS 54.3% 的中赤字 1/2／市場ミラーとの差 53R：実績 266.7% − ミラー 60.7% = Δ 206.0pt（95%区間 -47.0〜707.4、最高1R除き -26.9pt）／市場ミラー対象外 5/58R（2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）58R：COMPUTED 4R・PARTIAL 52R・UNKNOWN 2R、Q_min 平均 0.0・回収割れの決着を含む 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 35R、NO_PRE_RACE_ODDS_WIDE 49R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 60,600円（17.4%）／保護層の資金比率 0.0（58R）／組だけ的中（三連単は外れ）17R・着順まで的中 21R／的中 38R のうち的中赤字 27R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 44.3%（同じ58Rの実績 74.8%）／券種別 EXACTA 1021点 PFS 79.0%／TRIFECTA 2211点 PFS 73.8%／TRIO 248点 PFS 65.9%／荒れ度（発走前・1番人気オッズ）MID 29R PFS 36.8% 的中赤字 16/17／OPEN 4R PFS 76.9% 的中赤字 1/3／SOLID 22R PFS 122.0% 的中赤字 9/16／UNKNOWN 3R PFS 92.5% 的中赤字 1/2／市場ミラーとの差 53R：実績 72.6% − ミラー 59.9% = Δ 12.7pt（95%区間 -50.0〜87.9、最高1R除き -15.5pt）／市場ミラー対象外 5/58R（2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）58R：COMPUTED 17R・PARTIAL 18R・UNKNOWN 23R、Q_min 平均 0.119・回収割れの決着を含む 17R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 41R、NO_PRE_RACE_ODDS_TRIFECTA 27R、NO_PRE_RACE_ODDS_TRIO 17R）
- PAPER 実着順の組の行き先（B1・証拠のみ、58R×3券種）：購入 20／予算で削除 0／予想で除外 49／未生成・券種なし 105／役割馬の行き先 {'PURCHASED': 174}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、58R×3券種）：購入 70／予算で削除 15／予想で除外 43／未生成・券種なし 46／役割馬の行き先 {'PURCHASED': 440, 'BUDGET_COMPRESSED': 157}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 41R、2着が P2 役割 4R）：STATIC 4/17（平均3.59位）／STYLE_COND 4/17（平均3.76位） 救済0・喪失0／MARKET_COND 5/15（平均3.13位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 39R／W外 19R、2着が P2 役割 34R）：STATIC 36/39（平均3.08位）／STYLE_COND 37/39（平均3.08位） 救済1・喪失0／MARKET_COND 34/36（平均3.06位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 27 | 103,370 | RECURRING |
| P1:ROLE_W_MISS | P1 | 19 | 104,510 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 58 | 223,370 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 6,880 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
