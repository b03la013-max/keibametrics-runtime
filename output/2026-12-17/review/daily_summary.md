# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 43.8%／正式推薦 PFS 24.9%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'NONE': 3, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 2, 'WINNER_NOT_DISCOVERED': 1, 'WINNER_DISCOVERED_LOW': 1, 'TICKET_SELECTION': 2, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 7 | 45.7 | 24.2 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1, 'WINNER_NOT_DISCOVERED': 1} |
| KSM | 11 | 19.0 | 30.0 | {'PREDICTION_ROLE_W': 3, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1, 'TICKET_SELECTION': 2, 'CAPITAL_EFFICIENCY': 4} |
| SON | 12 | 64.5 | 20.3 | {'CAPITAL_EFFICIENCY': 4, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 28／正式試行 28・発走前送信 28（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 28／Signed FINAL 28／KRS5000 28／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 43.8%／正式推薦 24.9%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 28（Production変更なし）
6. 障害・改善：停止 {'KAW_06': 'DELIVERY_SUBMITTED', 'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 40.0% | 63.3% | 40.0% | 6.7% | 10.0% | 13.3% | 20.0% | 1.43 |
| 正式推薦 | 26 | 38.5% | 57.7% | 57.7% | 84.6% | 100.0% | 57.7% | 15.4% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為10.5%、差+29.5）／P2 平均1.0頭 的中6.7%（無作為10.5%、差-3.9）／P3 平均1.0頭 的中10.0%（無作為10.5%、差-0.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.7%（無作為31.8%、差+25.9）／P2 平均6.0頭 的中84.6%（無作為63.5%、差+21.1）／P3 平均9.73頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.0/40（選択性補正込み）・能力順位 13.28/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.01/40（選択性補正込み）・能力順位 13.3/20（26R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,300円（9.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 1R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 52.6%（同じ30Rの実績 43.2%）／券種別 EXACTA 18点 PFS 135.0%／TRIFECTA 32点 PFS 92.8%／TRIO 154点 PFS 23.2%（返還 300円・1R、返還後の有効投資 15,100円で PFS 23.7%）／WIDE 46点 PFS 34.3%／WIN 3点 PFS 126.7%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 10.1% 的中赤字 1/2／SOLID 14R PFS 31.7% 的中赤字 6/7／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 27R：実績 22.4% − ミラー 82.4% = Δ -60.0pt（95%区間 -128.0〜-6.8、最高1R除き -71.3pt）／市場ミラー対象外 3/30R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）30R：PARTIAL 27R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 30R、NO_PRE_RACE_ODDS_WIDE 23R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（26R）／組だけ的中（三連単は外れ）0R・着順まで的中 4R／的中 11R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 70.4%（同じ26Rの実績 24.9%）／券種別 EXACTA 312点 PFS 34.8%／TRIFECTA 468点 PFS 18.3%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 9.4% 的中赤字 3/3／SOLID 14R PFS 36.4% 的中赤字 5/7／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 25R：実績 24.5% − ミラー 49.2% = Δ -24.7pt（95%区間 -52.5〜-0.2、最高1R除き -25.8pt）／市場ミラー対象外 1/26R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）26R：PARTIAL 26R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 26R、NO_PRE_RACE_ODDS_TRIFECTA 26R）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 10／予算で削除 0／予想で除外 31／未生成・券種なし 49／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 15／予算で削除 11／予想で除外 26／未生成・券種なし 26／役割馬の行き先 {'BUDGET_COMPRESSED': 97, 'PURCHASED': 156}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 18R、2着が P2 役割 1R）：STATIC 1/12（平均3.42位）／STYLE_COND 0/12（平均3.67位） 救済0・喪失1／MARKET_COND 6/11（平均3.09位） 救済5・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 11R、2着が P2 役割 13R）：STATIC 15/15（平均2.8位）／STYLE_COND 15/15（平均2.67位） 救済0・喪失0／MARKET_COND 12/14（平均3.21位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 14 | 34,300 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 17,550 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 6,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 63,850 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
