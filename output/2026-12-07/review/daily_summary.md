# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 22／PAPER PFS 49.7%／正式推薦 PFS 34.4%
- 第一失敗：{'PREDICTION_ROLE_P2': 7, 'NONE': 2, 'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 4 | 43.3 | 59.2 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 10 | 77.7 | 39.6 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| NGY | 4 | 5.2 | 7.7 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 4 | 28.6 | 23.3 | {'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 30／正式試行 30・発走前送信 30（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 49.7%／正式推薦 34.4%／実購入なし
5. Learning：RESULT署名検証 22／学習状態保存 22／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 22 | 31.8% | 68.2% | 31.8% | 9.1% | 13.6% | 13.6% | 22.7% | 1.73 |
| 正式推薦 | 22 | 40.9% | 68.2% | 68.2% | 63.6% | 100.0% | 81.8% | 31.8% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.8%（無作為9.3%、差+22.5）／P2 平均1.0頭 的中9.1%（無作為9.3%、差-0.2）／P3 平均1.0頭 的中13.6%（無作為9.3%、差+4.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中68.2%（無作為27.8%、差+40.3）／P2 平均6.0頭 的中63.6%（無作為55.7%、差+7.9）／P3 平均10.86頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.68/40（選択性補正込み）・能力順位 14.67/20（22R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.59/40（選択性補正込み）・能力順位 14.03/20（22R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（6.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 61.2%（同じ22Rの実績 49.7%）／券種別 EXACTA 12点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 112点 PFS 56.7%／WIDE 34点 PFS 62.1%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 43.2% 的中赤字 3/5／SOLID 11R PFS 58.3% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 21R：実績 51.8% − ミラー 150.1% = Δ -98.4pt（95%区間 -289.4〜30.1、最高1R除き -134.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（22R）／組だけ的中（三連単は外れ）5R・着順まで的中 7R／的中 11R のうち的中赤字 9R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 46.0%（同じ22Rの実績 34.4%）／券種別 EXACTA 375点 PFS 31.1%／TRIFECTA 945点 PFS 35.7%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 29.0% 的中赤字 3/4／SOLID 11R PFS 42.4% 的中赤字 6/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 21R：実績 36.0% − ミラー 63.4% = Δ -27.4pt（95%区間 -73.5〜7.2、最高1R除き -28.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 5／予算で削除 0／予想で除外 24／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 66}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 16／予算で削除 4／予想で除外 25／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 165, 'BUDGET_COMPRESSED': 74}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 15R、2着が P2 役割 0R）：STATIC 0/7（平均3.86位）／STYLE_COND 0/7（平均4.0位） 救済0・喪失0／MARKET_COND 3/7（平均3.0位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 7R、2着が P2 役割 8R）：STATIC 12/15（平均4.13位）／STYLE_COND 11/15（平均4.07位） 救済0・喪失1／MARKET_COND 13/14（平均2.36位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 30,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 28,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 22 | 96,260 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
