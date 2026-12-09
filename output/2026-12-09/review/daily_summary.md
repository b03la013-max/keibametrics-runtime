# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 32.4%／正式推薦 PFS 64.2%
- 第一失敗：{'NONE': 5, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 2 | 245.7 | 79.8 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 8 | 18.8 | 103.3 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2} |
| NGY | 2 | 0.0 | 60.1 | {'PREDICTION_ROLE_W': 1, 'NONE': 1} |
| SON | 9 | 12.9 | 26.8 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 32.4%／正式推薦 64.2%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 28.6% | 61.9% | 28.6% | 19.0% | 33.3% | 14.3% | 23.8% | 1.57 |
| 正式推薦 | 21 | 23.8% | 66.7% | 66.7% | 71.4% | 100.0% | 66.7% | 38.1% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.6%（無作為9.8%、差+18.8）／P2 平均1.0頭 的中19.0%（無作為9.8%、差+9.2）／P3 平均1.0頭 的中33.3%（無作為9.8%、差+23.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為29.4%、差+37.2）／P2 平均6.0頭 的中71.4%（無作為58.9%、差+12.6）／P3 平均10.38頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.76/40（選択性補正込み）・能力順位 13.47/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.56/40（選択性補正込み）・能力順位 13.65/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（9.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 48.2%（同じ21Rの実績 32.4%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 109点 PFS 44.2%／WIDE 30点 PFS 29.0%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 24.4% 的中赤字 3/4／SOLID 2R PFS 121.3% 的中赤字 0/1／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 19R：実績 39.3% − ミラー 28.1% = Δ 11.3pt（95%区間 -27.0〜61.6、最高1R除き -6.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）3R・着順まで的中 8R／的中 9R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 35.9%（同じ21Rの実績 64.2%）／券種別 EXACTA 315点 PFS 56.1%／TRIFECTA 945点 PFS 66.9%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 72.4% 的中赤字 4/8／SOLID 2R PFS 58.9% 的中赤字 0/1／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 19R：実績 70.9% − ミラー 56.1% = Δ 14.8pt（95%区間 -62.2〜91.9、最高1R除き -9.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 5／予算で削除 0／予想で除外 25／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 17／予算で削除 2／予想で除外 24／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 157, 'BUDGET_COMPRESSED': 61}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 15R、2着が P2 役割 1R）：STATIC 1/6（平均3.5位）／STYLE_COND 1/6（平均3.33位） 救済0・喪失0／MARKET_COND 2/5（平均3.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 7R、2着が P2 役割 9R）：STATIC 12/14（平均3.71位）／STYLE_COND 12/14（平均3.64位） 救済0・喪失0／MARKET_COND 12/13（平均2.62位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 16,680 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 88,680 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
