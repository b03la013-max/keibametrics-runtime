# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 20／PAPER PFS 47.2%／正式推薦 PFS 35.3%
- 第一失敗：{'PREDICTION_ROLE_P2': 7, 'NONE': 2, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 8.3 | 78.9 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1} |
| MIZ | 10 | 77.7 | 39.6 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| NGY | 4 | 5.2 | 7.7 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 3 | 35.3 | 14.3 | {'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 28／正式試行 28・発走前送信 28（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 28／Signed FINAL 28／KRS5000 28／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 47.2%／正式推薦 35.3%／実購入なし
5. Learning：RESULT署名検証 20／学習状態保存 20／前Raceの学習状態を結合した正式Race 28（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 20 | 30.0% | 70.0% | 30.0% | 10.0% | 15.0% | 15.0% | 20.0% | 1.7 |
| 正式推薦 | 20 | 45.0% | 75.0% | 75.0% | 65.0% | 100.0% | 85.0% | 30.0% | 1.55 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.0%（無作為9.3%、差+20.7）／P2 平均1.0頭 的中10.0%（無作為9.3%、差+0.7）／P3 平均1.0頭 的中15.0%（無作為9.3%、差+5.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中75.0%（無作為27.9%、差+47.1）／P2 平均6.0頭 的中65.0%（無作為55.8%、差+9.2）／P3 平均10.85頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.55/40（選択性補正込み）・能力順位 14.58/20（20R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.17/40（選択性補正込み）・能力順位 14.11/20（20R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（7.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 9R のうち的中赤字 6R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 65.7%（同じ20Rの実績 47.2%）／券種別 EXACTA 12点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 102点 PFS 54.0%／WIDE 30点 PFS 61.3%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 31.2% 的中赤字 3/4／SOLID 10R PFS 62.9% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 19R：実績 49.3% − ミラー 157.6% = Δ -108.3pt（95%区間 -315.0〜26.7、最高1R除き -149.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（20R）／組だけ的中（三連単は外れ）5R・着順まで的中 6R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 49.9%（同じ20Rの実績 35.3%）／券種別 EXACTA 336点 PFS 34.7%／TRIFECTA 864点 PFS 35.6%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 32.2% 的中赤字 3/4／SOLID 10R PFS 41.6% 的中赤字 5/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 19R：実績 37.2% − ミラー 61.3% = Δ -24.1pt（95%区間 -72.8〜12.0、最高1R除き -25.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 4／予算で削除 0／予想で除外 23／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 60}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 15／予算で削除 4／予想で除外 22／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 150, 'BUDGET_COMPRESSED': 67}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 14R、2着が P2 役割 0R）：STATIC 0/6（平均3.83位）／STYLE_COND 0/6（平均4.0位） 救済0・喪失0／MARKET_COND 3/6（平均2.83位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 5R、2着が P2 役割 8R）：STATIC 12/15（平均4.13位）／STYLE_COND 11/15（平均4.07位） 救済0・喪失1／MARKET_COND 13/14（平均2.36位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 8 | 27,270 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 20,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 20 | 87,270 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
