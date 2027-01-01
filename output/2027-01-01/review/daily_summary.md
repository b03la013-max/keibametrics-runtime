# 地方版 2027-01-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 34／PAPER PFS 44.8%／正式推薦 PFS 45.3%
- 第一失敗：{'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 11, 'NONE': 4, 'TICKET_SELECTION': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 12 | 55.7 | 38.4 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| KOC | 11 | 34.4 | 48.7 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 5, 'NONE': 2} |
| NGY | 11 | 40.5 | 49.5 | {'TICKET_SELECTION': 2, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 44.8%／正式推薦 45.3%／実購入なし
5. Learning：RESULT署名検証 34／学習状態保存 34／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 34 | 23.5% | 64.7% | 23.5% | 8.8% | 11.8% | 5.9% | 23.5% | 1.47 |
| 正式推薦 | 34 | 26.5% | 64.7% | 64.7% | 73.5% | 100.0% | 73.5% | 32.4% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中23.5%（無作為9.5%、差+14.0）／P2 平均1.0頭 的中8.8%（無作為9.5%、差-0.7）／P3 平均1.0頭 的中11.8%（無作為9.5%、差+2.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.7%（無作為28.5%、差+36.2）／P2 平均6.0頭 的中73.5%（無作為57.0%、差+16.5）／P3 平均10.74頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.74/40（選択性補正込み）・能力順位 13.88/20（34R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.98/40（選択性補正込み）・能力順位 13.55/20（34R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（6.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 0R／的中 13R のうち的中赤字 8R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 156.4%（同じ34Rの実績 44.8%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 178点 PFS 45.8%／WIDE 60点 PFS 64.3%／WIN 1点 PFS 270.0%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 49.1% 的中赤字 3/6／OPEN 1R PFS 57.1% 的中赤字 1/1／SOLID 15R PFS 39.8% 的中赤字 4/6／市場ミラーとの差 34R：実績 44.8% − ミラー 87.3% = Δ -42.5pt（95%区間 -100.2〜14.9、最高1R除き -54.9pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）34R：COMPUTED 4R・PARTIAL 29R・UNKNOWN 1R、Q_min 平均 0.0・回収割れの決着を含む 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_TRIO 3R、NO_PRE_RACE_ODDS_WIDE 30R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（34R）／組だけ的中（三連単は外れ）7R・着順まで的中 11R／的中 17R のうち的中赤字 12R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 116.4%（同じ34Rの実績 45.3%）／券種別 EXACTA 539点 PFS 57.8%／TRIFECTA 1480点 PFS 41.4%／TRIO 21点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 52.3% 的中赤字 5/8／OPEN 1R PFS 26.3% 的中赤字 1/1／SOLID 15R PFS 38.2% 的中赤字 6/8／市場ミラーとの差 34R：実績 45.3% − ミラー 59.5% = Δ -14.2pt（95%区間 -72.8〜34.5、最高1R除き -24.1pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）34R：COMPUTED 31R・PARTIAL 3R、Q_min 平均 0.0・回収割れの決着を含む 31R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 2R）
- PAPER 実着順の組の行き先（B1・証拠のみ、34R×3券種）：購入 8／予算で削除 0／予想で除外 33／未生成・券種なし 61／役割馬の行き先 {'PURCHASED': 102}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、34R×3券種）：購入 28／予算で削除 10／予想で除外 31／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 278, 'BUDGET_COMPRESSED': 87}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 26R、2着が P2 役割 3R）：STATIC 3/8（平均3.38位）／STYLE_COND 2/8（平均3.75位） 救済0・喪失1／MARKET_COND 3/8（平均3.12位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 12R、2着が P2 役割 17R）：STATIC 20/22（平均3.27位）／STYLE_COND 20/22（平均3.32位） 救済0・喪失0／MARKET_COND 21/22（平均3.32位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 12 | 66,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 12 | 44,210 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 29,570 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 34 | 146,210 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
