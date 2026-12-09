# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 24／PAPER PFS 30.5%／正式推薦 PFS 95.2%
- 第一失敗：{'NONE': 6, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 2 | 245.7 | 79.8 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 9 | 17.2 | 91.9 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2} |
| NGY | 3 | 0.0 | 67.7 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 10 | 16.9 | 109.6 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 30.5%／正式推薦 95.2%／実購入なし
5. Learning：RESULT署名検証 24／学習状態保存 24／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 24 | 29.2% | 58.3% | 29.2% | 20.8% | 29.2% | 12.5% | 25.0% | 1.58 |
| 正式推薦 | 24 | 25.0% | 70.8% | 70.8% | 70.8% | 100.0% | 70.8% | 41.7% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.2%（無作為9.8%、差+19.4）／P2 平均1.0頭 的中20.8%（無作為9.8%、差+11.1）／P3 平均1.0頭 的中29.2%（無作為9.8%、差+19.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中70.8%（無作為29.3%、差+41.5）／P2 平均6.0頭 的中70.8%（無作為58.6%、差+12.2）／P3 平均10.42頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.71/40（選択性補正込み）・能力順位 13.61/20（24R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.02/40（選択性補正込み）・能力順位 13.84/20（24R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（11.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 47.2%（同じ24Rの実績 30.5%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 124点 PFS 43.5%／WIDE 34点 PFS 25.6%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 23.1% 的中赤字 3/4／SOLID 4R PFS 73.3% 的中赤字 1/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 22R：実績 36.0% − ミラー 26.4% = Δ 9.6pt（95%区間 -25.4〜52.4、最高1R除き -5.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（24R）／組だけ的中（三連単は外れ）3R・着順まで的中 10R／的中 11R のうち的中赤字 5R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 35.3%（同じ24Rの実績 95.2%）／券種別 EXACTA 360点 PFS 113.9%／TRIFECTA 1080点 PFS 89.0%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 72.9% 的中赤字 5/9／SOLID 4R PFS 243.1% 的中赤字 0/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 22R：実績 103.9% − ミラー 52.2% = Δ 51.7pt（95%区間 -41.9〜158.5、最高1R除き 13.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 6／予算で削除 0／予想で除外 29／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 72}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 21／予算で削除 2／予想で除外 26／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 180, 'BUDGET_COMPRESSED': 70}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 17R、2着が P2 役割 1R）：STATIC 1/7（平均4.0位）／STYLE_COND 1/7（平均3.86位） 救済0・喪失0／MARKET_COND 2/6（平均3.83位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 7R、2着が P2 役割 11R）：STATIC 14/17（平均3.88位）／STYLE_COND 14/17（平均4.0位） 救済0・喪失0／MARKET_COND 14/16（平均2.94位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 17,710 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 24 | 95,710 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
