# 地方版 2026-12-31 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 55／PAPER PFS 264.7%／正式推薦 PFS 76.7%
- 第一失敗：{'PREDICTION_ROLE_W': 17, 'CAPITAL_EFFICIENCY': 23, 'PREDICTION_ROLE_P2': 5, 'NONE': 10}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：4R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 8 | 28.8 | 16.8 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 4} |
| KSM | 11 | 47.4 | 34.2 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| MIZ | 12 | 54.6 | 108.4 | {'NONE': 5, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |
| OHI | 12 | 1129.1 | 177.9 | {'PREDICTION_ROLE_W': 3, 'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 29.8 | 22.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 59R／PAPER発走前送信 57／正式試行 57・発走前送信 57（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 57／Signed FINAL 57／KRS5000 57／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 264.7%／正式推薦 76.7%／実購入なし
5. Learning：RESULT署名検証 56／学習状態保存 56／前Raceの学習状態を結合した正式Race 57（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 55 | 30.9% | 67.3% | 30.9% | 14.5% | 18.2% | 3.6% | 29.1% | 1.71 |
| 正式推薦 | 55 | 25.5% | 69.1% | 69.1% | 85.5% | 100.0% | 76.4% | 38.2% | 1.8 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.9%（無作為9.9%、差+21.0）／P2 平均1.0頭 的中14.5%（無作為9.9%、差+4.6）／P3 平均1.0頭 的中18.2%（無作為9.9%、差+8.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中69.1%（無作為29.9%、差+39.2）／P2 平均6.0頭 的中85.5%（無作為59.8%、差+25.6）／P3 平均10.42頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.96/40（選択性補正込み）・能力順位 13.93/20（55R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.25/40（選択性補正込み）・能力順位 14.52/20（55R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（2.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）15R・着順まで的中 1R／的中 20R のうち的中赤字 10R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 42.0%（同じ55Rの実績 264.1%）／券種別 EXACTA 18点 PFS 18.9%／TRIFECTA 16点 PFS 33.1%／TRIO 285点 PFS 320.9%（返還 100円・1R、返還後の有効投資 28,400円で PFS 322.0%）／WIDE 94点 PFS 195.0%／WIN 6点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 28R PFS 36.2% 的中赤字 5/9／OPEN 4R PFS 3371.1% 的中赤字 0/1／SOLID 20R PFS 47.1% 的中赤字 4/8／UNKNOWN 3R PFS 54.3% 的中赤字 1/2／市場ミラーとの差 50R：実績 279.8% − ミラー 63.1% = Δ 216.7pt（95%区間 -53.1〜752.9、最高1R除き -29.6pt）／市場ミラー対象外 5/55R（2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）55R：COMPUTED 3R・PARTIAL 50R・UNKNOWN 2R、Q_min 平均 0.0・回収割れの決着を含む 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 34R、NO_PRE_RACE_ODDS_WIDE 47R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 60,600円（18.4%）／保護層の資金比率 0.0（55R）／組だけ的中（三連単は外れ）15R・着順まで的中 20R／的中 37R のうち的中赤字 27R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 45.2%（同じ55Rの実績 76.7%）／券種別 EXACTA 978点 PFS 80.3%／TRIFECTA 2074点 PFS 76.4%／TRIO 248点 PFS 65.9%／荒れ度（発走前・1番人気オッズ）MID 28R PFS 38.1% 的中赤字 16/17／OPEN 4R PFS 76.9% 的中赤字 1/3／SOLID 20R PFS 128.5% 的中赤字 9/15／UNKNOWN 3R PFS 92.5% 的中赤字 1/2／市場ミラーとの差 50R：実績 74.7% − ミラー 57.5% = Δ 17.2pt（95%区間 -49.1〜97.8、最高1R除き -12.7pt）／市場ミラー対象外 5/55R（2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）55R：COMPUTED 16R・PARTIAL 16R・UNKNOWN 23R、Q_min 平均 0.126・回収割れの決着を含む 16R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 39R、NO_PRE_RACE_ODDS_TRIFECTA 26R、NO_PRE_RACE_ODDS_TRIO 17R）
- PAPER 実着順の組の行き先（B1・証拠のみ、55R×3券種）：購入 18／予算で削除 0／予想で除外 47／未生成・券種なし 100／役割馬の行き先 {'PURCHASED': 165}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、55R×3券種）：購入 68／予算で削除 15／予想で除外 39／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 418, 'BUDGET_COMPRESSED': 155}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 38R、2着が P2 役割 4R）：STATIC 4/17（平均3.59位）／STYLE_COND 4/17（平均3.76位） 救済0・喪失0／MARKET_COND 5/15（平均3.13位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 38R／W外 17R、2着が P2 役割 33R）：STATIC 35/38（平均3.13位）／STYLE_COND 36/38（平均3.11位） 救済1・喪失0／MARKET_COND 33/35（平均3.09位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 27 | 103,370 | RECURRING |
| P1:ROLE_W_MISS | P1 | 17 | 92,510 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 55 | 211,370 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 6,880 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
