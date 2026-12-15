# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 39.9%／正式推薦 PFS 109.1%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KNZ | 3 | 214.8 | 107.6 | {'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| KSM | 8 | 23.3 | 58.9 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| MIZ | 9 | 2.9 | 166.4 | {'PREDICTION_ROLE_W': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 39.9%／正式推薦 109.1%／実購入なし
5. Learning：RESULT署名検証 24／学習状態保存 24／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 33.3% | 57.1% | 33.3% | 14.3% | 23.8% | 9.5% | 23.8% | 1.38 |
| 正式推薦 | 21 | 28.6% | 47.6% | 47.6% | 85.7% | 100.0% | 47.6% | 19.0% | 1.33 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為11.2%、差+22.2）／P2 平均1.0頭 的中14.3%（無作為11.2%、差+3.1）／P3 平均1.0頭 的中23.8%（無作為11.2%、差+12.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中47.6%（無作為33.5%、差+14.1）／P2 平均6.0頭 的中85.7%（無作為67.0%、差+18.7）／P3 平均9.14頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.62/40（選択性補正込み）・能力順位 13.08/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.99/40（選択性補正込み）・能力順位 12.46/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 9R のうち的中赤字 6R／損益分岐の倍率 平均 7.2倍／同じ点数を無作為に選んだ場合の期待PFS 32.6%（同じ21Rの実績 39.9%）／券種別 EXACTA 4点 PFS 0.0%／TRIO 107点 PFS 43.5%／WIDE 38点 PFS 27.1%／WIN 2点 PFS 175.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 54.8% 的中赤字 2/4／SOLID 11R PFS 30.9% 的中赤字 4/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 41.9% − ミラー 70.3% = Δ -28.5pt（95%区間 -69.5〜20.3、最高1R除き -42.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）0R・着順まで的中 4R／的中 8R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 24.4%（同じ21Rの実績 109.1%）／券種別 EXACTA 277点 PFS 67.4%／TRIFECTA 353点 PFS 141.8%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 55.0% 的中赤字 1/3／SOLID 11R PFS 163.3% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 114.6% − ミラー 104.8% = Δ 9.8pt（95%区間 -171.3〜186.4、最高1R除き -59.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 5／予算で削除 0／予想で除外 18／未生成・券種なし 40／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 12／予算で削除 4／予想で除外 26／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 126, 'BUDGET_COMPRESSED': 66}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 14R、2着が P2 役割 3R）：STATIC 3/7（平均3.29位）／STYLE_COND 3/7（平均3.29位） 救済0・喪失0／MARKET_COND 2/7（平均4.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 11R、2着が P2 役割 8R）：STATIC 9/10（平均3.4位）／STYLE_COND 9/10（平均3.5位） 救済0・喪失0／MARKET_COND 8/10（平均4.3位） 救済1・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 33,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 8,760 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 47,760 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
