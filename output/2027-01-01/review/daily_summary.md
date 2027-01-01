# 地方版 2027-01-01 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 35／PAPER PFS 43.7%／正式推薦 PFS 44.0%
- 第一失敗：{'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 11, 'NONE': 4, 'TICKET_SELECTION': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 12 | 55.7 | 38.4 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| KOC | 11 | 34.4 | 48.7 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 5, 'NONE': 2} |
| NGY | 12 | 37.5 | 45.3 | {'TICKET_SELECTION': 2, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 43.7%／正式推薦 44.0%／実購入なし
5. Learning：RESULT署名検証 36／学習状態保存 36／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 35 | 22.9% | 62.9% | 22.9% | 11.4% | 11.4% | 5.7% | 22.9% | 1.46 |
| 正式推薦 | 35 | 25.7% | 62.9% | 62.9% | 74.3% | 100.0% | 74.3% | 31.4% | 1.51 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中22.9%（無作為9.5%、差+13.4）／P2 平均1.0頭 的中11.4%（無作為9.5%、差+1.9）／P3 平均1.0頭 的中11.4%（無作為9.5%、差+1.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.9%（無作為28.5%、差+34.4）／P2 平均6.0頭 的中74.3%（無作為56.9%、差+17.3）／P3 平均10.74頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.77/40（選択性補正込み）・能力順位 13.81/20（35R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.94/40（選択性補正込み）・能力順位 13.59/20（35R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（6.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 0R／的中 13R のうち的中赤字 8R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 153.9%（同じ35Rの実績 43.7%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 183点 PFS 44.5%／WIDE 62点 PFS 62.3%／WIN 1点 PFS 270.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 46.7% 的中赤字 3/6／OPEN 1R PFS 57.1% 的中赤字 1/1／SOLID 15R PFS 39.8% 的中赤字 4/6／市場ミラーとの差 35R：実績 43.7% − ミラー 85.2% = Δ -41.5pt（95%区間 -97.7〜12.0、最高1R除き -53.5pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）35R：COMPUTED 4R・PARTIAL 30R・UNKNOWN 1R、Q_min 平均 0.0・回収割れの決着を含む 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_TRIO 3R、NO_PRE_RACE_ODDS_WIDE 31R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（35R）／組だけ的中（三連単は外れ）7R・着順まで的中 11R／的中 17R のうち的中赤字 12R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 115.4%（同じ35Rの実績 44.0%）／券種別 EXACTA 557点 PFS 55.9%／TRIFECTA 1522点 PFS 40.2%／TRIO 21点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 49.6% 的中赤字 5/8／OPEN 1R PFS 26.3% 的中赤字 1/1／SOLID 15R PFS 38.2% 的中赤字 6/8／市場ミラーとの差 35R：実績 44.0% − ミラー 57.8% = Δ -13.7pt（95%区間 -70.3〜34.6、最高1R除き -23.4pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）35R：COMPUTED 32R・PARTIAL 3R、Q_min 平均 0.0・回収割れの決着を含む 32R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 2R）
- PAPER 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 8／予算で削除 0／予想で除外 34／未生成・券種なし 63／役割馬の行き先 {'PURCHASED': 105}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 28／予算で削除 10／予想で除外 33／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 287, 'BUDGET_COMPRESSED': 89}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 27R、2着が P2 役割 3R）：STATIC 3/8（平均3.38位）／STYLE_COND 2/8（平均3.75位） 救済0・喪失1／MARKET_COND 3/8（平均3.12位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 13R、2着が P2 役割 17R）：STATIC 20/22（平均3.27位）／STYLE_COND 20/22（平均3.32位） 救済0・喪失0／MARKET_COND 21/22（平均3.32位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 13 | 72,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 12 | 44,210 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 29,570 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 35 | 152,210 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
