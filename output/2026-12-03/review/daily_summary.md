# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 29／PAPER PFS 121.6%／正式推薦 PFS 58.9%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 7, 'PREDICTION_ROLE_W': 9}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 102.1 | 52.2 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 2} |
| OHI | 5 | 245.3 | 180.6 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 3} |
| SON | 12 | 94.4 | 15.1 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 121.6%／正式推薦 58.9%／実購入なし
5. Learning：RESULT署名検証 29／学習状態保存 29／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 29 | 48.3% | 69.0% | 48.3% | 27.6% | 13.8% | 10.3% | 37.9% | 1.62 |
| 正式推薦 | 29 | 48.3% | 69.0% | 69.0% | 72.4% | 100.0% | 89.7% | 34.5% | 1.48 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中48.3%（無作為10.2%、差+38.1）／P2 平均1.0頭 的中27.6%（無作為10.2%、差+17.4）／P3 平均1.0頭 的中13.8%（無作為10.2%、差+3.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中69.0%（無作為30.6%、差+38.3）／P2 平均5.97頭 的中72.4%（無作為60.5%、差+11.9）／P3 平均10.24頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.79/40（選択性補正込み）・能力順位 14.03/20（29R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.1/40（選択性補正込み）・能力順位 13.62/20（29R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（5.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）11R・着順まで的中 0R／的中 18R のうち的中赤字 10R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 36.1%（同じ29Rの実績 121.6%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 151点 PFS 142.1%／WIDE 51点 PFS 90.2%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 208.3% 的中赤字 1/5／OPEN 2R PFS 115.0% 的中赤字 0/1／SOLID 15R PFS 82.6% 的中赤字 8/11／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 25R：実績 127.1% − ミラー 61.4% = Δ 65.7pt（95%区間 -32.4〜181.0、最高1R除き 30.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（29R）／組だけ的中（三連単は外れ）5R・着順まで的中 10R／的中 19R のうち的中赤字 14R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 19.7%（同じ29Rの実績 58.9%）／券種別 EXACTA 525点 PFS 48.0%／TRIFECTA 1214点 PFS 63.6%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 101.3% 的中赤字 5/6／OPEN 2R PFS 3.0% 的中赤字 1/1／SOLID 15R PFS 38.0% 的中赤字 8/11／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 25R：実績 59.8% − ミラー 36.8% = Δ 23.0pt（95%区間 -17.5〜86.6、最高1R除き -5.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 13／予算で削除 0／予想で除外 21／未生成・券種なし 53／役割馬の行き先 {'PURCHASED': 87}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 28／予算で削除 8／予想で除外 25／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 221, 'BUDGET_COMPRESSED': 76}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 15R、2着が P2 役割 6R）：STATIC 6/14（平均3.07位）／STYLE_COND 5/14（平均3.07位） 救済0・喪失1／MARKET_COND 4/13（平均2.15位） 救済1・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 9R、2着が P2 役割 13R）：STATIC 16/20（平均4.0位）／STYLE_COND 16/20（平均4.0位） 救済0・喪失0／MARKET_COND 17/17（平均2.71位） 救済3・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 62,400 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 41,280 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 29 | 122,400 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 10,510 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
