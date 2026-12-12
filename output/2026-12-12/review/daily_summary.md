# 地方版 2026-12-12 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 24.1%／正式推薦 PFS 59.9%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 2, 'NONE': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 9 | 20.9 | 87.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 10 | 27.4 | 35.1 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 24.1%／正式推薦 59.9%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 21.1% | 42.1% | 21.1% | 15.8% | 26.3% | 10.5% | 26.3% | 1.47 |
| 正式推薦 | 19 | 15.8% | 42.1% | 42.1% | 63.2% | 100.0% | 42.1% | 26.3% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中21.1%（無作為10.2%、差+10.8）／P2 平均1.0頭 的中15.8%（無作為10.2%、差+5.6）／P3 平均1.0頭 的中26.3%（無作為10.2%、差+16.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中42.1%（無作為30.7%、差+11.4）／P2 平均6.0頭 的中63.2%（無作為61.4%、差+1.7）／P3 平均10.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.37/40（選択性補正込み）・能力順位 13.3/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.31/40（選択性補正込み）・能力順位 13.2/20（19R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（10.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 102.8%（同じ19Rの実績 24.1%）／券種別 EXACTA 13点 PFS 38.5%／TRIFECTA 24点 PFS 0.0%／TRIO 101点 PFS 28.2%／WIDE 28点 PFS 21.1%／WIN 2点 PFS 55.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 18.8% 的中赤字 1/2／SOLID 8R PFS 29.3% 的中赤字 4/5／市場ミラーとの差 19R：実績 24.1% − ミラー 263.5% = Δ -239.3pt（95%区間 -616.7〜-26.9、最高1R除き -254.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（19R）／組だけ的中（三連単は外れ）1R・着順まで的中 5R／的中 6R のうち的中赤字 2R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 223.2%（同じ19Rの実績 59.9%）／券種別 EXACTA 228点 PFS 44.4%／TRIFECTA 342点 PFS 70.3%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 26.2% 的中赤字 1/2／SOLID 8R PFS 106.3% 的中赤字 1/4／市場ミラーとの差 19R：実績 59.9% − ミラー 83.9% = Δ -24.0pt（95%区間 -96.5〜66.6、最高1R除き -55.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 6／予算で削除 0／予想で除外 21／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 11／予算で削除 2／予想で除外 26／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 114, 'BUDGET_COMPRESSED': 76}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 15R、2着が P2 役割 1R）：STATIC 1/4（平均3.5位）／STYLE_COND 1/4（平均4.0位） 救済0・喪失0／MARKET_COND 0/4（平均2.75位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 11R、2着が P2 役割 6R）：STATIC 7/8（平均3.0位）／STYLE_COND 7/8（平均3.0位） 救済0・喪失0／MARKET_COND 8/8（平均2.62位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 33,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 2 | 3,480 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 42,480 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
