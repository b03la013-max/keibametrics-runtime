# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 45.2%／正式推薦 PFS 36.0%
- 第一失敗：{'PREDICTION_ROLE_P2': 7, 'NONE': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 8.3 | 78.9 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1} |
| MIZ | 10 | 77.7 | 39.6 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| NGY | 4 | 5.2 | 7.7 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 4 | 28.6 | 23.3 | {'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 30／正式試行 30・発走前送信 30（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 45.2%／正式推薦 36.0%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 28.6% | 66.7% | 28.6% | 9.5% | 14.3% | 14.3% | 19.0% | 1.71 |
| 正式推薦 | 21 | 42.9% | 71.4% | 71.4% | 66.7% | 100.0% | 85.7% | 33.3% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.6%（無作為9.3%、差+19.2）／P2 平均1.0頭 的中9.5%（無作為9.3%、差+0.2）／P3 平均1.0頭 的中14.3%（無作為9.3%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中71.4%（無作為28.0%、差+43.4）／P2 平均6.0頭 的中66.7%（無作為56.0%、差+10.7）／P3 平均10.81頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.29/40（選択性補正込み）・能力順位 14.54/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.97/40（選択性補正込み）・能力順位 14.11/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 9R のうち的中赤字 6R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 63.4%（同じ21Rの実績 45.2%）／券種別 EXACTA 12点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 107点 PFS 51.5%／WIDE 32点 PFS 57.5%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 31.2% 的中赤字 3/4／SOLID 11R PFS 58.3% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 47.2% − ミラー 156.6% = Δ -109.4pt（95%区間 -300.6〜29.7、最高1R除き -148.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）5R・着順まで的中 7R／的中 11R のうち的中赤字 9R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 48.0%（同じ21Rの実績 36.0%）／券種別 EXACTA 357点 PFS 32.7%／TRIFECTA 903点 PFS 37.4%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 32.2% 的中赤字 3/4／SOLID 11R PFS 42.4% 的中赤字 6/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 37.8% − ミラー 62.0% = Δ -24.2pt（95%区間 -72.8〜9.8、最高1R除き -25.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 4／予算で削除 0／予想で除外 24／未生成・券種なし 35／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 16／予算で削除 4／予想で除外 23／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 158, 'BUDGET_COMPRESSED': 69}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 15R、2着が P2 役割 0R）：STATIC 0/6（平均3.83位）／STYLE_COND 0/6（平均4.0位） 救済0・喪失0／MARKET_COND 3/6（平均2.83位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 6R、2着が P2 役割 8R）：STATIC 12/15（平均4.13位）／STYLE_COND 11/15（平均4.07位） 救済0・喪失1／MARKET_COND 13/14（平均2.36位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 30,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 22,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 90,260 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
