# 地方版 2026-12-17 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 35／PAPER PFS 45.2%／正式推薦 PFS 47.2%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'NONE': 4, 'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_P2': 3, 'WINNER_NOT_DISCOVERED': 1, 'TICKET_SELECTION': 3, 'WINNER_DISCOVERED_LOW': 1, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 12 | 49.1 | 87.3 | {'PREDICTION_ROLE_W': 4, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2, 'WINNER_NOT_DISCOVERED': 1, 'TICKET_SELECTION': 1} |
| KSM | 11 | 19.0 | 30.0 | {'PREDICTION_ROLE_W': 3, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1, 'TICKET_SELECTION': 2, 'CAPITAL_EFFICIENCY': 4} |
| SON | 12 | 64.5 | 20.3 | {'CAPITAL_EFFICIENCY': 4, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 45.2%／正式推薦 47.2%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 {'KAW_06': 'DELIVERY_SUBMITTED', 'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 35 | 40.0% | 65.7% | 40.0% | 11.4% | 8.6% | 14.3% | 22.9% | 1.49 |
| 正式推薦 | 31 | 38.7% | 61.3% | 61.3% | 80.6% | 100.0% | 61.3% | 19.4% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為10.5%、差+29.5）／P2 平均1.0頭 的中11.4%（無作為10.5%、差+0.9）／P3 平均1.0頭 的中8.6%（無作為10.5%、差-1.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.3%（無作為31.5%、差+29.7）／P2 平均6.0頭 的中80.6%（無作為63.1%、差+17.5）／P3 平均9.84頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.37/40（選択性補正込み）・能力順位 13.43/20（35R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.24/40（選択性補正込み）・能力順位 13.43/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,900円（9.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 1R／的中 14R のうち的中赤字 9R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 58.0%（同じ35Rの実績 44.8%）／券種別 EXACTA 23点 PFS 124.8%／TRIFECTA 40点 PFS 74.2%／TRIO 181点 PFS 29.9%（返還 300円・1R、返還後の有効投資 17,800円で PFS 30.4%）／WIDE 52点 PFS 34.4%／WIN 4点 PFS 95.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 23.7% 的中赤字 1/3／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 16R PFS 33.5% 的中赤字 8/9／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 32R：実績 27.7% − ミラー 76.4% = Δ -48.7pt（95%区間 -113.7〜-2.4、最高1R除き -57.6pt）／市場ミラー対象外 3/35R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）35R：PARTIAL 32R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 9R、NO_PRE_RACE_ODDS_TRIFECTA 5R、NO_PRE_RACE_ODDS_TRIO 35R、NO_PRE_RACE_ODDS_WIDE 26R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）0R・着順まで的中 6R／的中 13R のうち的中赤字 10R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 67.8%（同じ31Rの実績 47.2%）／券種別 EXACTA 372点 PFS 42.4%／TRIFECTA 558点 PFS 50.3%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 71.8% 的中赤字 3/4／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 16R PFS 35.4% 的中赤字 6/8／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 30R：実績 47.6% − ミラー 43.4% = Δ 4.2pt（95%区間 -41.2〜66.7、最高1R除き -21.8pt）／市場ミラー対象外 1/31R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）31R：PARTIAL 31R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 31R、NO_PRE_RACE_ODDS_TRIFECTA 31R）
- PAPER 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 13／予算で削除 0／予想で除外 36／未生成・券種なし 56／役割馬の行き先 {'PURCHASED': 105}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 19／予算で削除 13／予想で除外 30／未生成・券種なし 31／役割馬の行き先 {'BUDGET_COMPRESSED': 119, 'PURCHASED': 186}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 21R、2着が P2 役割 2R）：STATIC 2/14（平均3.21位）／STYLE_COND 1/14（平均3.43位） 救済0・喪失1／MARKET_COND 7/13（平均2.85位） 救済5・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 12R、2着が P2 役割 16R）：STATIC 18/19（平均2.95位）／STYLE_COND 19/19（平均2.79位） 救済1・喪失0／MARKET_COND 16/18（平均3.11位） 救済1・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 15 | 37,300 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 18,850 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 9,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 35 | 74,150 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
