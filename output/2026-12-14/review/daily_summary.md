# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 9／PAPER PFS 167.3%／正式推薦 PFS 8.9%
- 第一失敗：{'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 1 | 227.1 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| MIZ | 8 | 162.3 | 10.0 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 14／正式試行 14・発走前送信 14（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 14／Signed FINAL 14／KRS5000 14／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 167.3%／正式推薦 8.9%／実購入なし
5. Learning：RESULT署名検証 9／学習状態保存 9／前Raceの学習状態を結合した正式Race 14（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 9 | 55.6% | 55.6% | 55.6% | 55.6% | 22.2% | 33.3% | 55.6% | 1.89 |
| 正式推薦 | 9 | 44.4% | 55.6% | 55.6% | 77.8% | 100.0% | 55.6% | 0.0% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中55.6%（無作為9.7%、差+45.8）／P2 平均1.0頭 的中55.6%（無作為9.7%、差+45.8）／P3 平均1.0頭 的中22.2%（無作為9.7%、差+12.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.6%（無作為29.1%、差+26.4）／P2 平均6.0頭 的中77.8%（無作為58.3%、差+19.5）／P3 平均10.44頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 21.33/40（選択性補正込み）・能力順位 15.24/20（9R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.33/40（選択性補正込み）・能力順位 13.18/20（9R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（20.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 6R のうち的中赤字 1R／損益分岐の倍率 平均 10.0倍／同じ点数を無作為に選んだ場合の期待PFS 14.3%（同じ9Rの実績 167.3%）／券種別 EXACTA 9点 PFS 278.9%／TRIFECTA 24点 PFS 252.9%／TRIO 45点 PFS 124.4%／WIDE 12点 PFS 73.3%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 198.2% 的中赤字 1/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 7R：実績 179.1% − ミラー 83.2% = Δ 95.9pt（95%区間 -32.7〜180.6、最高1R除き 49.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（9R）／組だけ的中（三連単は外れ）1R・着順まで的中 0R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 9.8%（同じ9Rの実績 8.9%）／券種別 EXACTA 123点 PFS 19.4%／TRIFECTA 147点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 11.4% 的中赤字 3/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 7R：実績 11.4% − ミラー 73.7% = Δ -62.3pt（95%区間 -147.3〜-7.5、最高1R除き -72.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 9／予算で削除 0／予想で除外 6／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 27}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 3／予算で削除 4／予想で除外 12／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 54, 'BUDGET_COMPRESSED': 40}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 4R、2着が P2 役割 3R）：STATIC 3/5（平均1.6位）／STYLE_COND 1/5（平均2.0位） 救済0・喪失2／MARKET_COND 0/4（平均3.25位） 救済0・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 4R、2着が P2 役割 3R）：STATIC 3/5（平均5.0位）／STYLE_COND 3/5（平均4.8位） 救済0・喪失0／MARKET_COND 4/4（平均3.25位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 12,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 6,610 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 9 | 24,610 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
