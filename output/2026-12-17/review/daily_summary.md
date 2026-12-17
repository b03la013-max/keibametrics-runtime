# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 8／PAPER PFS 96.3%／正式推薦 PFS 47.6%
- 第一失敗：{'PREDICTION_ROLE_W': 2, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 1, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 4 | 11.2 | 67.6 | {'PREDICTION_ROLE_W': 1, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1, 'TICKET_SELECTION': 1} |
| SON | 4 | 170.5 | 17.7 | {'CAPITAL_EFFICIENCY': 1, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 9／正式試行 9・発走前送信 9（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 9／Signed FINAL 9／KRS5000 9／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 96.3%／正式推薦 47.6%／実購入なし
5. Learning：RESULT署名検証 5／学習状態保存 5／前Raceの学習状態を結合した正式Race 9（Production変更なし）
6. 障害・改善：停止 {'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 8 | 25.0% | 75.0% | 25.0% | 0.0% | 0.0% | 12.5% | 50.0% | 1.5 |
| 正式推薦 | 5 | 20.0% | 60.0% | 60.0% | 80.0% | 100.0% | 60.0% | 20.0% | 1.4 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中25.0%（無作為10.4%、差+14.6）／P2 平均1.0頭 的中0.0%（無作為10.4%、差-10.4）／P3 平均1.0頭 的中0.0%（無作為10.4%、差-10.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為31.2%、差+28.8）／P2 平均6.0頭 的中80.0%（無作為62.3%、差+17.7）／P3 平均9.8頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.62/40（選択性補正込み）・能力順位 14.09/20（8R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.62/40（選択性補正込み）・能力順位 13.95/20（5R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（15.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 1R／的中 4R のうち的中赤字 1R／損益分岐の倍率 平均 9.1倍／同じ点数を無作為に選んだ場合の期待PFS 35.2%（同じ8Rの実績 92.5%）／券種別 EXACTA 6点 PFS 76.7%／TRIFECTA 16点 PFS 185.6%／TRIO 42点 PFS 77.1%（返還 300円・1R、返還後の有効投資 3,900円で PFS 83.1%）／WIDE 12点 PFS 30.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 30.9% 的中赤字 0/1／SOLID 2R PFS 16.5% 的中赤字 1/1／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 5R：実績 23.7% − ミラー 19.3% = Δ 4.3pt（95%区間 -15.1〜18.4、最高1R除き 4.9pt）／市場ミラー対象外 3/8R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）8R：PARTIAL 7R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 8R、NO_PRE_RACE_ODDS_WIDE 6R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（5R）／組だけ的中（三連単は外れ）0R・着順まで的中 1R／的中 2R のうち的中赤字 1R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 47.5%（同じ5Rの実績 47.6%）／券種別 EXACTA 60点 PFS 44.2%／TRIFECTA 90点 PFS 49.9%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 0.0% 的中赤字 0/0／SOLID 2R PFS 101.3% 的中赤字 0/1／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 4R：実績 50.7% − ミラー 86.0% = Δ -35.3pt（95%区間 -106.0〜0.0、最高1R除き -47.1pt）／市場ミラー対象外 1/5R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）5R：PARTIAL 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 5R）
- PAPER 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 6／予算で削除 0／予想で除外 6／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 24}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、5R×3券種）：購入 3／予算で削除 3／予想で除外 4／未生成・券種なし 5／役割馬の行き先 {'PURCHASED': 30, 'BUDGET_COMPRESSED': 19}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 6R、2着が P2 役割 0R）：STATIC 0/2（平均2.0位）／STYLE_COND 0/2（平均2.5位） 救済0・喪失0／MARKET_COND 1/1（平均1.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 2R、2着が P2 役割 3R）：STATIC 3/3（平均3.0位）／STYLE_COND 3/3（平均2.33位） 救済0・喪失0／MARKET_COND 2/2（平均4.5位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 6,400 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 1 | 1,940 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 0 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 8 | 11,340 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
