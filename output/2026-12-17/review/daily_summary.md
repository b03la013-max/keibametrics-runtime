# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 66.0%／正式推薦 PFS 41.6%
- 第一失敗：{'PREDICTION_ROLE_W': 3, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 4, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 6 | 12.7 | 45.5 | {'PREDICTION_ROLE_W': 2, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 6 | 107.3 | 36.8 | {'CAPITAL_EFFICIENCY': 3, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 15／正式試行 15・発走前送信 15（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 15／Signed FINAL 15／KRS5000 15／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 66.0%／正式推薦 41.6%／実購入なし
5. Learning：RESULT署名検証 10／学習状態保存 10／前Raceの学習状態を結合した正式Race 15（Production変更なし）
6. 障害・改善：停止 {'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 41.7% | 75.0% | 41.7% | 8.3% | 8.3% | 16.7% | 41.7% | 1.5 |
| 正式推薦 | 9 | 44.4% | 66.7% | 66.7% | 88.9% | 100.0% | 66.7% | 22.2% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中41.7%（無作為10.4%、差+31.3）／P2 平均1.0頭 的中8.3%（無作為10.4%、差-2.1）／P3 平均1.0頭 的中8.3%（無作為10.4%、差-2.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為31.2%、差+35.5）／P2 平均6.0頭 的中88.9%（無作為62.4%、差+26.5）／P3 平均9.89頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.58/40（選択性補正込み）・能力順位 14.0/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.07/40（選択性補正込み）・能力順位 14.19/20（9R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,700円（15.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 5R のうち的中赤字 2R／損益分岐の倍率 平均 9.2倍／同じ点数を無作為に選んだ場合の期待PFS 32.7%（同じ12Rの実績 64.2%）／券種別 EXACTA 9点 PFS 51.1%／TRIFECTA 24点 PFS 123.8%／TRIO 62点 PFS 54.4%（返還 300円・1R、返還後の有効投資 5,900円で PFS 57.1%）／WIDE 18点 PFS 25.6%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 23.7% 的中赤字 0/1／SOLID 5R PFS 11.5% 的中赤字 2/2／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 9R：実績 15.9% − ミラー 62.7% = Δ -46.7pt（95%区間 -179.1〜8.0、最高1R除き -51.2pt）／市場ミラー対象外 3/12R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）12R：PARTIAL 11R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 3R、NO_PRE_RACE_ODDS_TRIO 12R、NO_PRE_RACE_ODDS_WIDE 9R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（9R）／組だけ的中（三連単は外れ）0R・着順まで的中 2R／的中 5R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 35.2%（同じ9Rの実績 41.6%）／券種別 EXACTA 108点 PFS 57.9%／TRIFECTA 162点 PFS 30.8%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 10.8% 的中赤字 1/1／SOLID 5R PFS 61.4% 的中赤字 2/3／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 8R：実績 42.4% − ミラー 46.1% = Δ -3.7pt（95%区間 -49.0〜29.8、最高1R除き -4.2pt）／市場ミラー対象外 1/9R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）9R：PARTIAL 9R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 9R、NO_PRE_RACE_ODDS_TRIFECTA 9R）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 7／予算で削除 0／予想で除外 11／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 7／予算で削除 5／予想で除外 6／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 54, 'BUDGET_COMPRESSED': 35}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 7R、2着が P2 役割 1R）：STATIC 1/5（平均2.6位）／STYLE_COND 0/5（平均3.4位） 救済0・喪失1／MARKET_COND 3/4（平均3.0位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 3R、2着が P2 役割 6R）：STATIC 6/6（平均2.5位）／STYLE_COND 6/6（平均2.33位） 救済0・喪失0／MARKET_COND 4/5（平均4.0位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 5 | 9,400 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 6,840 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 0 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 19,240 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
