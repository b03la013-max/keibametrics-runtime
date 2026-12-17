# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 23／PAPER PFS 53.3%／正式推薦 PFS 29.1%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'NONE': 3, 'WINNER_DISCOVERED_LOW': 1, 'TICKET_SELECTION': 2, 'CAPITAL_EFFICIENCY': 7, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 3 | 105.2 | 43.3 | {'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| KSM | 10 | 18.1 | 27.7 | {'PREDICTION_ROLE_W': 3, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1, 'TICKET_SELECTION': 2, 'CAPITAL_EFFICIENCY': 3} |
| SON | 10 | 73.1 | 25.3 | {'CAPITAL_EFFICIENCY': 4, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 24／正式試行 24・発走前送信 24（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 53.3%／正式推薦 29.1%／実購入なし
5. Learning：RESULT署名検証 20／学習状態保存 20／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 {'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 23 | 47.8% | 65.2% | 47.8% | 4.3% | 8.7% | 17.4% | 26.1% | 1.39 |
| 正式推薦 | 20 | 40.0% | 60.0% | 60.0% | 85.0% | 100.0% | 60.0% | 20.0% | 1.55 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中47.8%（無作為10.9%、差+37.0）／P2 平均1.0頭 的中4.3%（無作為10.9%、差-6.5）／P3 平均1.0頭 的中8.7%（無作為10.9%、差-2.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為32.8%、差+27.2）／P2 平均6.0頭 的中85.0%（無作為65.6%、差+19.4）／P3 平均9.45頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.35/40（選択性補正込み）・能力順位 13.54/20（23R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.15/40（選択性補正込み）・能力順位 13.18/20（20R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,300円（11.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 1R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 55.0%（同じ23Rの実績 52.5%）／券種別 EXACTA 18点 PFS 135.0%／TRIFECTA 32点 PFS 92.8%／TRIO 117点 PFS 30.6%（返還 300円・1R、返還後の有効投資 11,400円で PFS 31.4%）／WIDE 32点 PFS 39.1%／WIN 3点 PFS 126.7%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 16.4% 的中赤字 1/2／SOLID 12R PFS 32.7% 的中赤字 4/5／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 20R：実績 27.2% − ミラー 80.3% = Δ -53.1pt（95%区間 -141.3〜7.9、最高1R除き -67.6pt）／市場ミラー対象外 3/23R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）23R：PARTIAL 21R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 23R、NO_PRE_RACE_ODDS_WIDE 16R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（20R）／組だけ的中（三連単は外れ）0R・着順まで的中 4R／的中 9R のうち的中赤字 7R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 82.6%（同じ20Rの実績 29.1%）／券種別 EXACTA 240点 PFS 37.0%／TRIFECTA 360点 PFS 23.8%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 12.6% 的中赤字 2/2／SOLID 12R PFS 38.2% 的中赤字 4/6／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 19R：実績 28.8% − ミラー 62.7% = Δ -33.9pt（95%区間 -68.0〜-2.8、最高1R除き -35.8pt）／市場ミラー対象外 1/20R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）20R：PARTIAL 20R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 20R、NO_PRE_RACE_ODDS_TRIFECTA 20R）
- PAPER 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 10／予算で削除 0／予想で除外 24／未生成・券種なし 35／役割馬の行き先 {'PURCHASED': 69}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 13／予算で削除 9／予想で除外 18／未生成・券種なし 20／役割馬の行き先 {'BUDGET_COMPRESSED': 69, 'PURCHASED': 120}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 12R、2着が P2 役割 1R）：STATIC 1/11（平均3.18位）／STYLE_COND 0/11（平均3.55位） 救済0・喪失1／MARKET_COND 6/10（平均2.5位） 救済5・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 8R、2着が P2 役割 11R）：STATIC 12/12（平均2.75位）／STYLE_COND 12/12（平均2.58位） 救済0・喪失0／MARKET_COND 10/11（平均3.09位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 24,400 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 13,520 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 23 | 46,920 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
