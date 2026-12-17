# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 24／PAPER PFS 52.1%／正式推薦 PFS 27.7%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'NONE': 3, 'WINNER_DISCOVERED_LOW': 1, 'TICKET_SELECTION': 2, 'CAPITAL_EFFICIENCY': 7, 'W_WIDTH_OR_ROLE': 1, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 3 | 105.2 | 43.3 | {'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| KSM | 10 | 18.1 | 27.7 | {'PREDICTION_ROLE_W': 3, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1, 'TICKET_SELECTION': 2, 'CAPITAL_EFFICIENCY': 3} |
| SON | 11 | 69.1 | 22.5 | {'CAPITAL_EFFICIENCY': 4, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1, 'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 25／正式試行 25・発走前送信 25（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 25／Signed FINAL 25／KRS5000 25／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 52.1%／正式推薦 27.7%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 25（Production変更なし）
6. 障害・改善：停止 {'KAW_06': 'STORED', 'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 24 | 45.8% | 62.5% | 45.8% | 4.2% | 8.3% | 16.7% | 25.0% | 1.42 |
| 正式推薦 | 21 | 38.1% | 57.1% | 57.1% | 85.7% | 100.0% | 57.1% | 19.0% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中45.8%（無作為10.8%、差+35.1）／P2 平均1.0頭 的中4.2%（無作為10.8%、差-6.6）／P3 平均1.0頭 的中8.3%（無作為10.8%、差-2.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.1%（無作為32.5%、差+24.6）／P2 平均6.0頭 的中85.7%（無作為65.0%、差+20.7）／P3 平均9.52頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.29/40（選択性補正込み）・能力順位 13.6/20（24R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.12/40（選択性補正込み）・能力順位 13.27/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,300円（11.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 1R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 53.3%（同じ24Rの実績 51.3%）／券種別 EXACTA 18点 PFS 135.0%／TRIFECTA 32点 PFS 92.8%／TRIO 122点 PFS 29.3%（返還 300円・1R、返還後の有効投資 11,900円で PFS 30.1%）／WIDE 34点 PFS 40.3%／WIN 3点 PFS 126.7%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 16.4% 的中赤字 1/2／SOLID 13R PFS 31.8% 的中赤字 5/6／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 21R：実績 26.8% − ミラー 79.9% = Δ -53.1pt（95%区間 -137.1〜5.9、最高1R除き -67.0pt）／市場ミラー対象外 3/24R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）24R：PARTIAL 22R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 24R、NO_PRE_RACE_ODDS_WIDE 17R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）0R・着順まで的中 4R／的中 9R のうち的中赤字 7R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 80.0%（同じ21Rの実績 27.7%）／券種別 EXACTA 252点 PFS 35.3%／TRIFECTA 378点 PFS 22.7%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 12.6% 的中赤字 2/2／SOLID 13R PFS 35.3% 的中赤字 4/6／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 20R：実績 27.3% − ミラー 59.6% = Δ -32.2pt（95%区間 -65.1〜-3.8、最高1R除き -33.9pt）／市場ミラー対象外 1/21R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）21R：PARTIAL 21R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 21R、NO_PRE_RACE_ODDS_TRIFECTA 21R）
- PAPER 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 10／予算で削除 0／予想で除外 25／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 72}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 13／予算で削除 9／予想で除外 20／未生成・券種なし 21／役割馬の行き先 {'BUDGET_COMPRESSED': 74, 'PURCHASED': 126}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 13R、2着が P2 役割 1R）：STATIC 1/11（平均3.18位）／STYLE_COND 0/11（平均3.55位） 救済0・喪失1／MARKET_COND 6/10（平均2.5位） 救済5・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 9R、2着が P2 役割 11R）：STATIC 12/12（平均2.75位）／STYLE_COND 12/12（平均2.58位） 救済0・喪失0／MARKET_COND 10/11（平均3.09位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 27,400 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 13,520 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 24 | 49,920 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
