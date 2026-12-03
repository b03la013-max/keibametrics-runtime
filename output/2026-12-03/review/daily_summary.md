# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 125.1%／正式推薦 PFS 84.1%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 9 | 116.0 | 69.6 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 1} |
| OHI | 1 | 813.3 | 819.2 | {'PREDICTION_ROLE_W': 1} |
| SON | 9 | 48.6 | 16.9 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 25／正式試行 25・発走前送信 25（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 25／Signed FINAL 25／KRS5000 25／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 125.1%／正式推薦 84.1%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 25（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 47.4% | 73.7% | 47.4% | 26.3% | 15.8% | 15.8% | 36.8% | 1.68 |
| 正式推薦 | 19 | 52.6% | 68.4% | 68.4% | 78.9% | 100.0% | 94.7% | 42.1% | 1.53 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中47.4%（無作為10.1%、差+37.2）／P2 平均1.0頭 的中26.3%（無作為10.1%、差+16.2）／P3 平均1.0頭 的中15.8%（無作為10.1%、差+5.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中68.4%（無作為30.4%、差+38.1）／P2 平均6.0頭 的中78.9%（無作為60.7%、差+18.2）／P3 平均10.11頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.11/40（選択性補正込み）・能力順位 14.19/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.3/40（選択性補正込み）・能力順位 13.87/20（19R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（7.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 11R のうち的中赤字 5R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 43.0%（同じ19Rの実績 125.1%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 99点 PFS 162.3%／WIDE 32点 PFS 59.4%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 188.1% 的中赤字 1/3／OPEN 1R PFS 230.0% 的中赤字 0/1／SOLID 9R PFS 96.4% 的中赤字 3/6／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 15R：実績 134.5% − ミラー 74.3% = Δ 60.2pt（95%区間 -68.6〜231.7、最高1R除き 2.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（19R）／組だけ的中（三連単は外れ）4R・着順まで的中 8R／的中 14R のうち的中赤字 9R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 24.5%（同じ19Rの実績 84.1%）／券種別 EXACTA 351点 PFS 58.7%／TRIFECTA 789点 PFS 95.4%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 143.2% 的中赤字 4/5／OPEN 1R PFS 6.0% 的中赤字 1/1／SOLID 9R PFS 52.3% 的中赤字 4/7／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 15R：実績 92.2% − ミラー 44.8% = Δ 47.4pt（95%区間 -18.0〜151.7、最高1R除き 1.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 9／予算で削除 0／予想で除外 15／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 21／予算で削除 5／予想で除外 14／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 149, 'BUDGET_COMPRESSED': 43}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 10R、2着が P2 役割 4R）：STATIC 4/9（平均2.44位）／STYLE_COND 4/9（平均2.56位） 救済0・喪失0／MARKET_COND 3/8（平均1.75位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 6R、2着が P2 役割 9R）：STATIC 10/13（平均3.92位）／STYLE_COND 10/13（平均4.0位） 救済0・喪失0／MARKET_COND 10/10（平均2.5位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 39,060 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 24,300 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 69,060 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
