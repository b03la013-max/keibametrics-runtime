# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 15／PAPER PFS 54.3%／正式推薦 PFS 32.3%
- 第一失敗：{'PREDICTION_ROLE_W': 5, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 5, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 7 | 15.8 | 40.2 | {'PREDICTION_ROLE_W': 2, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 8 | 86.4 | 24.5 | {'CAPITAL_EFFICIENCY': 3, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 17／正式試行 17・発走前送信 17（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 17／Signed FINAL 17／KRS5000 17／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 54.3%／正式推薦 32.3%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 17（Production変更なし）
6. 障害・改善：停止 {'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 15 | 40.0% | 66.7% | 40.0% | 6.7% | 6.7% | 20.0% | 33.3% | 1.4 |
| 正式推薦 | 12 | 41.7% | 58.3% | 58.3% | 91.7% | 100.0% | 58.3% | 16.7% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為10.6%、差+29.4）／P2 平均1.0頭 的中6.7%（無作為10.6%、差-3.9）／P3 平均1.0頭 的中6.7%（無作為10.6%、差-3.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.3%（無作為31.8%、差+26.5）／P2 平均6.0頭 的中91.7%（無作為63.6%、差+28.1）／P3 平均9.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.73/40（選択性補正込み）・能力順位 13.87/20（15R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.12/40（選択性補正込み）・能力順位 13.83/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,300円（16.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 9.4倍／同じ点数を無作為に選んだ場合の期待PFS 27.8%（同じ15Rの実績 53.2%）／券種別 EXACTA 14点 PFS 61.4%／TRIFECTA 32点 PFS 92.8%／TRIO 77点 PFS 43.8%（返還 300円・1R、返還後の有効投資 7,400円で PFS 45.5%）／WIDE 20点 PFS 23.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 23.7% 的中赤字 0/1／SOLID 8R PFS 12.0% 的中赤字 3/3／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 12R：実績 15.1% − ミラー 49.1% = Δ -34.0pt（95%区間 -123.6〜5.9、最高1R除き -36.4pt）／市場ミラー対象外 3/15R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）15R：PARTIAL 14R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 15R、NO_PRE_RACE_ODDS_WIDE 10R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）0R・着順まで的中 2R／的中 6R のうち的中赤字 5R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 28.1%（同じ12Rの実績 32.3%）／券種別 EXACTA 144点 PFS 46.2%／TRIFECTA 216点 PFS 23.1%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 10.8% 的中赤字 1/1／SOLID 8R PFS 40.0% 的中赤字 3/4／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 11R：実績 32.1% − ミラー 54.5% = Δ -22.4pt（95%区間 -71.1〜16.0、最高1R除き -24.6pt）／市場ミラー対象外 1/12R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）12R：PARTIAL 12R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 12R、NO_PRE_RACE_ODDS_TRIFECTA 12R）
- PAPER 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 8／予算で削除 0／予想で除外 16／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 45}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 8／予算で削除 6／予想で除外 10／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 72, 'BUDGET_COMPRESSED': 44}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 9R、2着が P2 役割 1R）：STATIC 1/6（平均2.67位）／STYLE_COND 0/6（平均3.33位） 救済0・喪失1／MARKET_COND 3/5（平均3.0位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 5R、2着が P2 役割 7R）：STATIC 7/7（平均2.43位）／STYLE_COND 7/7（平均2.29位） 救済0・喪失0／MARKET_COND 5/6（平均3.83位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 15,400 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 9,440 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 0 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 15 | 27,840 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
