# 地方版 2026-12-05 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 22／PAPER PFS 29.3%／正式推薦 PFS 169.5%
- 第一失敗：{'TICKET_SELECTION': 9, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 11 | 35.8 | 296.5 | {'TICKET_SELECTION': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1} |
| SAG | 11 | 22.1 | 0.0 | {'TICKET_SELECTION': 5, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 24／正式試行 24・発走前送信 24（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 29.3%／正式推薦 169.5%／実購入なし
5. Learning：RESULT署名検証 22／学習状態保存 22／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 22 | 22.7% | 63.6% | 22.7% | 13.6% | 13.6% | 13.6% | 22.7% | 1.68 |
| 正式推薦 | 22 | 31.8% | 63.6% | 63.6% | 86.4% | 100.0% | 63.6% | 45.5% | 1.95 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中22.7%（無作為10.2%、差+12.6）／P2 平均1.0頭 的中13.6%（無作為10.2%、差+3.5）／P3 平均1.0頭 的中13.6%（無作為10.2%、差+3.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為30.5%、差+33.1）／P2 平均6.0頭 的中86.4%（無作為61.0%、差+25.4）／P3 平均10.05頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.95/40（選択性補正込み）・能力順位 14.34/20（22R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.09/40（選択性補正込み）・能力順位 14.77/20（22R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（9.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 9R のうち的中赤字 7R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 56.6%（同じ22Rの実績 29.3%）／券種別 EXACTA 13点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 114点 PFS 34.1%／WIDE 34点 PFS 35.3%／WIN 2点 PFS 195.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 52.4% 的中赤字 2/3／SOLID 15R PFS 19.9% 的中赤字 5/6／市場ミラーとの差 22R：実績 29.3% − ミラー 50.2% = Δ -20.9pt（95%区間 -61.9〜22.4、最高1R除き -33.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（22R）／組だけ的中（三連単は外れ）5R・着順まで的中 10R／的中 12R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 52.0%（同じ22Rの実績 142.0%）／券種別 EXACTA 330点 PFS 183.8%／TRIFECTA 990点 PFS 128.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 102.3% 的中赤字 2/5／SOLID 15R PFS 160.5% 的中赤字 2/7／市場ミラーとの差 22R：実績 142.0% − ミラー 82.9% = Δ 59.1pt（95%区間 -78.3〜187.9、最高1R除き 26.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 5／予算で削除 0／予想で除外 25／未生成・券種なし 36／役割馬の行き先 {'PURCHASED': 66}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 22／予算で削除 3／予想で除外 20／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 161, 'BUDGET_COMPRESSED': 60}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 17R、2着が P2 役割 1R）：STATIC 1/5（平均4.2位）／STYLE_COND 1/5（平均4.2位） 救済0・喪失0／MARKET_COND 1/5（平均4.6位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 8R、2着が P2 役割 12R）：STATIC 13/14（平均2.57位）／STYLE_COND 13/14（平均2.71位） 救済0・喪失0／MARKET_COND 13/14（平均3.79位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 15 | 0 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 1 | 4,090 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 22 | 28,090 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
