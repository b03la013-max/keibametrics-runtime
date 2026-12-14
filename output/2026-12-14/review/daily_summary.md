# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 134.5%／正式推薦 PFS 82.2%
- 第一失敗：{'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KNZ | 2 | 113.6 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 9 | 149.7 | 109.7 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 16／正式試行 17・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 17／Signed FINAL 17／KRS5000 17／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 134.5%／正式推薦 82.2%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 17（Production変更なし）
6. 障害・改善：停止 なし／正式停止 {'KNZ_04': 'DELIVERY_SUBMITTED'}／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 58.3% | 66.7% | 58.3% | 41.7% | 25.0% | 25.0% | 41.7% | 1.75 |
| 正式推薦 | 12 | 41.7% | 58.3% | 58.3% | 66.7% | 100.0% | 58.3% | 8.3% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中58.3%（無作為9.9%、差+48.4）／P2 平均1.0頭 的中41.7%（無作為9.9%、差+31.8）／P3 平均1.0頭 的中25.0%（無作為9.9%、差+15.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.3%（無作為29.7%、差+28.7）／P2 平均6.0頭 的中66.7%（無作為59.4%、差+7.3）／P3 平均10.25頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 20.25/40（選択性補正込み）・能力順位 14.84/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.23/40（選択性補正込み）・能力順位 13.22/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（16.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 6R のうち的中赤字 1R／損益分岐の倍率 平均 9.3倍／同じ点数を無作為に選んだ場合の期待PFS 18.8%（同じ12Rの実績 134.5%）／券種別 EXACTA 11点 PFS 228.2%／TRIFECTA 24点 PFS 252.9%／TRIO 60点 PFS 93.3%／WIDE 16点 PFS 55.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 198.2% 的中赤字 1/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 10R：実績 138.9% − ミラー 64.5% = Δ 74.4pt（95%区間 -24.1〜149.6、最高1R除き 36.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）1R・着順まで的中 1R／的中 4R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 16.1%（同じ12Rの実績 82.2%）／券種別 EXACTA 165点 PFS 33.9%／TRIFECTA 195点 PFS 123.2%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 226.8% 的中赤字 0/1／SOLID 7R PFS 11.4% 的中赤字 3/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 10R：実績 98.7% − ミラー 55.4% = Δ 43.3pt（95%区間 -101.7〜254.9、最高1R除き -52.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 9／予算で削除 0／予想で除外 10／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 5／予算で削除 4／予想で除外 16／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 72, 'BUDGET_COMPRESSED': 51}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 5R、2着が P2 役割 3R）：STATIC 3/7（平均3.14位）／STYLE_COND 1/7（平均3.57位） 救済0・喪失2／MARKET_COND 0/6（平均3.17位） 救済0・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 5R、2着が P2 役割 4R）：STATIC 4/7（平均4.86位）／STYLE_COND 4/7（平均4.86位） 救済0・喪失0／MARKET_COND 6/6（平均3.17位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 5 | 15,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 6,610 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 30,610 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
