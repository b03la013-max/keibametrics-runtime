# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 23／PAPER PFS 55.3%／正式推薦 PFS 32.9%
- 第一失敗：{'PREDICTION_ROLE_P2': 8, 'NONE': 2, 'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 4 | 43.3 | 59.2 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 11 | 87.0 | 36.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| NGY | 4 | 5.2 | 7.7 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 4 | 28.6 | 23.3 | {'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 30／正式試行 30・発走前送信 30（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 55.3%／正式推薦 32.9%／実購入なし
5. Learning：RESULT署名検証 23／学習状態保存 23／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 23 | 30.4% | 69.6% | 30.4% | 8.7% | 13.0% | 13.0% | 26.1% | 1.74 |
| 正式推薦 | 23 | 39.1% | 69.6% | 69.6% | 60.9% | 100.0% | 82.6% | 30.4% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.4%（無作為9.4%、差+21.1）／P2 平均1.0頭 的中8.7%（無作為9.4%、差-0.7）／P3 平均1.0頭 的中13.0%（無作為9.4%、差+3.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中69.6%（無作為28.1%、差+41.5）／P2 平均6.0頭 的中60.9%（無作為56.2%、差+4.7）／P3 平均10.78頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.57/40（選択性補正込み）・能力順位 14.75/20（23R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.53/40（選択性補正込み）・能力順位 13.96/20（23R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（6.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 11R のうち的中赤字 6R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 59.5%（同じ23Rの実績 55.3%）／券種別 EXACTA 12点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 117点 PFS 64.2%／WIDE 36点 PFS 64.4%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 56.4% 的中赤字 3/6／SOLID 11R PFS 58.3% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 22R：実績 57.5% − ミラー 151.9% = Δ -94.5pt（95%区間 -274.6〜27.0、最高1R除き -128.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（23R）／組だけ的中（三連単は外れ）5R・着順まで的中 7R／的中 11R のうち的中赤字 9R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 45.3%（同じ23Rの実績 32.9%）／券種別 EXACTA 390点 PFS 29.9%／TRIFECTA 990点 PFS 34.1%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 26.4% 的中赤字 3/4／SOLID 11R PFS 42.4% 的中赤字 6/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 22R：実績 34.4% − ミラー 71.5% = Δ -37.1pt（95%区間 -82.3〜1.0、最高1R除き -38.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 6／予算で削除 0／予想で除外 24／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 69}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 16／予算で削除 4／予想で除外 27／未生成・券種なし 22／役割馬の行き先 {'PURCHASED': 173, 'BUDGET_COMPRESSED': 75}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 16R、2着が P2 役割 0R）：STATIC 0/7（平均3.86位）／STYLE_COND 0/7（平均4.0位） 救済0・喪失0／MARKET_COND 3/7（平均3.0位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 7R、2着が P2 役割 8R）：STATIC 12/16（平均4.31位）／STYLE_COND 12/16（平均4.19位） 救済1・喪失1／MARKET_COND 14/15（平均2.4位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 30,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 8 | 48,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 28,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 23 | 102,260 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
