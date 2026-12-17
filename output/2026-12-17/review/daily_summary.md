# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 5／PAPER PFS 162.2%／正式推薦 PFS 17.7%
- 第一失敗：{'PREDICTION_ROLE_W': 1, 'WINNER_DISCOVERED_LOW': 1, 'CAPITAL_EFFICIENCY': 1, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 2 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1, 'WINNER_DISCOVERED_LOW': 1} |
| SON | 3 | 221.7 | 35.3 | {'CAPITAL_EFFICIENCY': 1, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 6／正式試行 6・発走前送信 6（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 6／Signed FINAL 6／KRS5000 6／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 162.2%／正式推薦 17.7%／実購入なし
5. Learning：RESULT署名検証 2／学習状態保存 2／前Raceの学習状態を結合した正式Race 6（Production変更なし）
6. 障害・改善：停止 {'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 5 | 40.0% | 60.0% | 40.0% | 0.0% | 0.0% | 20.0% | 60.0% | 1.6 |
| 正式推薦 | 2 | 50.0% | 50.0% | 50.0% | 50.0% | 100.0% | 50.0% | 0.0% | 1.0 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為9.9%、差+30.1）／P2 平均1.0頭 的中0.0%（無作為9.9%、差-9.9）／P3 平均1.0頭 的中0.0%（無作為9.9%、差-9.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為27.5%、差+22.5）／P2 平均6.0頭 的中50.0%（無作為55.0%、差-5.0）／P3 平均11.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.6/40（選択性補正込み）・能力順位 14.48/20（5R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.83/40（選択性補正込み）・能力順位 12.82/20（2R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（13.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 1R／的中 3R のうち的中赤字 0R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 26.2%（同じ5Rの実績 151.1%）／券種別 EXACTA 3点 PFS 153.3%／TRIFECTA 8点 PFS 371.2%／TRIO 25点 PFS 114.4%（返還 300円・1R、返還後の有効投資 2,200円で PFS 130.0%）／WIDE 8点 PFS 45.0%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 101.4% 的中赤字 0/1／SOLID 1R PFS 0.0% 的中赤字 0/0／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 2R：実績 50.7% − ミラー 63.6% = Δ -12.9pt（95%区間 -27.1〜1.4、最高1R除き -27.1pt）／市場ミラー対象外 3/5R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）5R：PARTIAL 4R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 5R、NO_PRE_RACE_ODDS_WIDE 4R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（2R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 1R のうち的中赤字 1R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 6.2%（同じ2Rの実績 17.7%）／券種別 EXACTA 24点 PFS 19.2%／TRIFECTA 36点 PFS 16.7%／荒れ度（発走前・1番人気オッズ）SOLID 1R PFS 0.0% 的中赤字 0/0／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 1R：実績 0.0% − ミラー 141.3% = Δ -141.3pt（95%区間 -141.3〜-141.3、最高1R除き Nonept）／市場ミラー対象外 1/2R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）2R：PARTIAL 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 2R）
- PAPER 実着順の組の行き先（B1・証拠のみ、5R×3券種）：購入 5／予算で削除 0／予想で除外 2／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 15}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、2R×3券種）：購入 1／予算で削除 1／予想で除外 2／未生成・券種なし 2／役割馬の行き先 {'PURCHASED': 12, 'BUDGET_COMPRESSED': 10}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 3R、2着が P2 役割 0R）：STATIC 0/2（平均2.0位）／STYLE_COND 0/2（平均2.5位） 救済0・喪失0／MARKET_COND 1/1（平均1.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 1R、2着が P2 役割 1R）：STATIC 1/1（平均2.0位）／STYLE_COND 1/1（平均2.0位） 救済0・喪失0／MARKET_COND 未検証

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 3 | 3,400 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 1 | 1,940 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 0 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 5 | 5,340 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
