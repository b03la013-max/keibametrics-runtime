# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 76.9%／正式推薦 PFS 28.0%
- 第一失敗：{'PREDICTION_ROLE_P2': 11, 'NONE': 2, 'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 10}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 6 | 209.3 | 39.4 | {'PREDICTION_ROLE_P2': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 12 | 86.3 | 35.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| NGY | 7 | 3.5 | 9.0 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2} |
| SAG | 6 | 17.7 | 22.9 | {'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 37／正式試行 37・発走前送信 37（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 37／Signed FINAL 37／KRS5000 37／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 76.9%／正式推薦 28.0%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 37（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 32.3% | 64.5% | 32.3% | 9.7% | 16.1% | 9.7% | 25.8% | 1.65 |
| 正式推薦 | 31 | 35.5% | 74.2% | 74.2% | 61.3% | 100.0% | 83.9% | 25.8% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.3%（無作為9.3%、差+22.9）／P2 平均1.0頭 的中9.7%（無作為9.3%、差+0.3）／P3 平均1.0頭 的中16.1%（無作為9.3%、差+6.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中74.2%（無作為28.0%、差+46.2）／P2 平均6.0頭 的中61.3%（無作為56.0%、差+5.3）／P3 平均10.81頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.58/40（選択性補正込み）・能力順位 14.38/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.88/40（選択性補正込み）・能力順位 14.05/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 0R／的中 13R のうち的中赤字 7R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 65.4%（同じ31Rの実績 74.8%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 157点 PFS 85.1%／WIDE 50点 PFS 98.4%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 99.8% 的中赤字 3/7／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 13R PFS 55.8% 的中赤字 4/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 30R：実績 76.9% − ミラー 114.3% = Δ -37.4pt（95%区間 -174.0〜82.4、最高1R除き -71.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）7R・着順まで的中 8R／的中 15R のうち的中赤字 13R／損益分岐の倍率 平均 58.7倍／同じ点数を無作為に選んだ場合の期待PFS 49.0%（同じ31Rの実績 27.4%）／券種別 EXACTA 525点 PFS 31.0%／TRIFECTA 1335点 PFS 26.1%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 21.4% 的中赤字 5/6／OPEN 1R PFS 52.9% 的中赤字 1/1／SOLID 13R PFS 37.7% 的中赤字 7/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 30R：実績 28.4% − ミラー 56.6% = Δ -28.3pt（95%区間 -66.0〜0.3、最高1R除き -29.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 8／予算で削除 0／予想で除外 32／未生成・券種なし 53／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 21／予算で削除 7／予想で除外 35／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 237, 'BUDGET_COMPRESSED': 98}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 21R、2着が P2 役割 1R）：STATIC 1/10（平均3.8位）／STYLE_COND 1/10（平均4.0位） 救済0・喪失0／MARKET_COND 4/10（平均2.8位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 8R、2着が P2 役割 12R）：STATIC 17/23（平均4.3位）／STYLE_COND 16/23（平均4.26位） 救済1・喪失2／MARKET_COND 19/22（平均3.05位） 救済4・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 44,710 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 11 | 66,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 34,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 140,710 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
