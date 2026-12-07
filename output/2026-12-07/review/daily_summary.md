# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 42／PAPER PFS 69.9%／正式推薦 PFS 28.2%
- 第一失敗：{'PREDICTION_ROLE_P2': 12, 'NONE': 3, 'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 15}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 10 | 146.2 | 47.4 | {'PREDICTION_ROLE_P2': 3, 'NONE': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |
| MIZ | 12 | 86.3 | 35.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| NGY | 10 | 2.3 | 6.7 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 3} |
| SAG | 10 | 36.9 | 20.8 | {'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 69.9%／正式推薦 28.2%／実購入なし
5. Learning：RESULT署名検証 42／学習状態保存 42／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 42 | 31.0% | 61.9% | 31.0% | 9.5% | 16.7% | 7.1% | 28.6% | 1.6 |
| 正式推薦 | 42 | 38.1% | 71.4% | 71.4% | 66.7% | 100.0% | 78.6% | 26.2% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.0%（無作為9.2%、差+21.8）／P2 平均1.0頭 的中9.5%（無作為9.2%、差+0.3）／P3 平均1.0頭 的中16.7%（無作為9.2%、差+7.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中71.4%（無作為27.5%、差+43.9）／P2 平均6.0頭 的中66.7%（無作為55.1%、差+11.6）／P3 平均11.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.33/40（選択性補正込み）・能力順位 14.25/20（42R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.21/40（選択性補正込み）・能力順位 14.08/20（42R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（5.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）12R・着順まで的中 0R／的中 17R のうち的中赤字 9R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 56.3%（同じ42Rの実績 68.4%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 218点 PFS 75.8%／WIDE 72点 PFS 81.1%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 84.2% 的中赤字 3/8／OPEN 2R PFS 90.0% 的中赤字 0/1／SOLID 17R PFS 50.4% 的中赤字 6/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 41R：実績 69.9% − ミラー 92.9% = Δ -23.0pt（95%区間 -128.2〜65.6、最高1R除き -47.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（42R）／組だけ的中（三連単は外れ）10R・着順まで的中 11R／的中 21R のうち的中赤字 18R／損益分岐の倍率 平均 59.1倍／同じ点数を無作為に選んだ場合の期待PFS 41.6%（同じ42Rの実績 27.7%）／券種別 EXACTA 717点 PFS 28.3%／TRIFECTA 1803点 PFS 27.5%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 18.4% 的中赤字 6/7／OPEN 2R PFS 74.6% 的中赤字 2/2／SOLID 17R PFS 38.7% 的中赤字 10/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 41R：実績 28.4% − ミラー 49.3% = Δ -20.9pt（95%区間 -46.6〜-0.3、最高1R除き -21.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、42R×3券種）：購入 12／予算で削除 0／予想で除外 39／未生成・券種なし 75／役割馬の行き先 {'PURCHASED': 126}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、42R×3券種）：購入 30／予算で削除 11／予想で除外 45／未生成・券種なし 40／役割馬の行き先 {'PURCHASED': 324, 'BUDGET_COMPRESSED': 138}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 29R、2着が P2 役割 2R）：STATIC 2/13（平均3.92位）／STYLE_COND 2/13（平均4.0位） 救済0・喪失0／MARKET_COND 4/13（平均2.62位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 30R／W外 12R、2着が P2 役割 18R）：STATIC 24/30（平均4.03位）／STYLE_COND 23/30（平均3.97位） 救済1・喪失2／MARKET_COND 25/29（平均3.03位） 救済4・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 18 | 64,790 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 12 | 72,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 58,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 42 | 190,790 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
