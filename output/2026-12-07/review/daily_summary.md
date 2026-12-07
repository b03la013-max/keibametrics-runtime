# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 24／PAPER PFS 53.2%／正式推薦 PFS 31.8%
- 第一失敗：{'PREDICTION_ROLE_P2': 8, 'NONE': 2, 'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 4 | 43.3 | 59.2 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 11 | 87.0 | 36.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| NGY | 5 | 4.2 | 7.7 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| SAG | 4 | 28.6 | 23.3 | {'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 53.2%／正式推薦 31.8%／実購入なし
5. Learning：RESULT署名検証 24／学習状態保存 24／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 24 | 33.3% | 70.8% | 33.3% | 8.3% | 12.5% | 12.5% | 25.0% | 1.71 |
| 正式推薦 | 24 | 41.7% | 70.8% | 70.8% | 62.5% | 100.0% | 83.3% | 29.2% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.3%、差+24.0）／P2 平均1.0頭 的中8.3%（無作為9.3%、差-1.0）／P3 平均1.0頭 的中12.5%（無作為9.3%、差+3.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中70.8%（無作為28.0%、差+42.8）／P2 平均6.0頭 的中62.5%（無作為56.1%、差+6.4）／P3 平均10.79頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.67/40（選択性補正込み）・能力順位 14.79/20（24R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.69/40（選択性補正込み）・能力順位 14.0/20（24R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（6.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 11R のうち的中赤字 6R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 57.8%（同じ24Rの実績 53.2%）／券種別 EXACTA 12点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 122点 PFS 61.6%／WIDE 38点 PFS 61.1%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 51.9% 的中赤字 3/6／SOLID 11R PFS 58.3% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 23R：実績 55.3% − ミラー 146.1% = Δ -90.9pt（95%区間 -262.8〜26.8、最高1R除き -123.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（24R）／組だけ的中（三連単は外れ）5R・着順まで的中 7R／的中 12R のうち的中赤字 10R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 43.5%（同じ24Rの実績 31.8%）／券種別 EXACTA 405点 PFS 29.9%／TRIFECTA 1035点 PFS 32.6%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 24.8% 的中赤字 4/5／SOLID 11R PFS 42.4% 的中赤字 6/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 23R：実績 33.2% − ミラー 71.6% = Δ -38.4pt（95%区間 -81.1〜-3.0、最高1R除き -40.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 6／予算で削除 0／予想で除外 25／未生成・券種なし 41／役割馬の行き先 {'PURCHASED': 72}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 17／予算で削除 5／予想で除外 27／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 181, 'BUDGET_COMPRESSED': 78}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 16R、2着が P2 役割 0R）：STATIC 0/8（平均3.75位）／STYLE_COND 0/8（平均3.88位） 救済0・喪失0／MARKET_COND 3/8（平均3.0位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 7R、2着が P2 役割 9R）：STATIC 13/17（平均4.24位）／STYLE_COND 13/17（平均4.12位） 救済1・喪失1／MARKET_COND 15/16（平均2.44位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 10 | 35,800 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 8 | 48,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 28,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 24 | 107,800 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
