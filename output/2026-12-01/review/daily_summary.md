# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 24／PAPER PFS 137.8%／正式推薦 PFS 49.5%
- 第一失敗：{'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 9, 'NONE': 1, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 7 | 145.5 | 18.8 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4} |
| MIZ | 11 | 190.4 | 74.0 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 3} |
| OHI | 6 | 27.5 | 40.3 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 28／正式試行 28・発走前送信 28／本人確認 0
2. 計算完走：Full29 28／Signed FINAL 28／KRS5000 28／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 137.8%／正式推薦 49.5%／実購入なし
5. Learning：RESULT署名検証 24／学習状態保存 24／前Raceの学習状態を結合した正式Race 28（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 24 | 33.3% | 62.5% | 33.3% | 16.7% | 8.3% | 12.5% | 29.2% | 1.5 |
| 正式推薦 | 24 | 37.5% | 62.5% | 62.5% | 83.3% | 100.0% | 83.3% | 20.8% | 1.38 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.7%、差+23.7）／P2 平均1.0頭 的中16.7%（無作為9.7%、差+7.0）／P3 平均1.0頭 的中8.3%（無作為9.7%、差-1.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.5%（無作為29.0%、差+33.5）／P2 平均6.0頭 的中83.3%（無作為58.0%、差+25.4）／P3 平均10.62頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.58/40（選択性補正込み）・能力順位 13.84/20（24R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.16/40（選択性補正込み）・能力順位 13.04/20（24R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（14.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 2R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 9.0倍／同じ点数を無作為に選んだ場合の期待PFS 38.5%（同じ24Rの実績 137.8%）／券種別 EXACTA 15点 PFS 94.0%／TRIFECTA 40点 PFS 123.0%／TRIO 122点 PFS 179.9%／WIDE 38点 PFS 35.3%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 236.7% 的中赤字 2/5／SOLID 14R PFS 78.0% 的中赤字 5/7／市場ミラーとの差 24R：実績 137.8% − ミラー 71.6% = Δ 66.1pt（95%区間 -61.7〜231.7、最高1R除き 5.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（24R）／組だけ的中（三連単は外れ）6R・着順まで的中 5R／的中 17R のうち的中赤字 15R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 35.6%（同じ24Rの実績 49.5%）／券種別 EXACTA 453点 PFS 67.3%／TRIFECTA 987点 PFS 41.3%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 20.1% 的中赤字 7/7／SOLID 14R PFS 70.4% 的中赤字 8/10／市場ミラーとの差 24R：実績 49.5% − ミラー 36.4% = Δ 13.1pt（95%区間 -26.7〜57.9、最高1R除き -4.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 12／予算で削除 0／予想で除外 22／未生成・券種なし 38／役割馬の行き先 {'PURCHASED': 72}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 22／予算で削除 11／予想で除外 16／未生成・券種なし 23／役割馬の行き先 {'BUDGET_COMPRESSED': 65, 'PURCHASED': 190}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 16R、2着が P2 役割 3R）：STATIC 3/8（平均1.75位）／STYLE_COND 3/8（平均2.0位） 救済0・喪失0／MARKET_COND 4/8（平均2.62位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 9R、2着が P2 役割 14R）：STATIC 15/15（平均2.8位）／STYLE_COND 15/15（平均2.73位） 救済0・喪失0／MARKET_COND 14/15（平均2.53位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 15 | 61,460 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 42,990 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 24 | 103,460 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
