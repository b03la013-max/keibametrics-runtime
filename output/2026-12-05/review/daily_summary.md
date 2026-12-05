# 地方版 2026-12-05 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 20／PAPER PFS 31.0%／正式推薦 PFS 192.4%
- 第一失敗：{'TICKET_SELECTION': 8, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 8}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 10 | 38.6 | 384.8 | {'TICKET_SELECTION': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |
| SAG | 10 | 22.6 | 0.0 | {'TICKET_SELECTION': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 24／正式試行 24・発走前送信 24（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 31.0%／正式推薦 192.4%／実購入なし
5. Learning：RESULT署名検証 20／学習状態保存 20／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 20 | 25.0% | 60.0% | 25.0% | 15.0% | 15.0% | 15.0% | 25.0% | 1.7 |
| 正式推薦 | 20 | 30.0% | 60.0% | 60.0% | 85.0% | 100.0% | 60.0% | 45.0% | 1.95 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中25.0%（無作為9.9%、差+15.1）／P2 平均1.0頭 的中15.0%（無作為9.9%、差+5.1）／P3 平均1.0頭 的中15.0%（無作為9.9%、差+5.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為29.8%、差+30.2）／P2 平均6.0頭 的中85.0%（無作為59.6%、差+25.4）／P3 平均10.25頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.15/40（選択性補正込み）・能力順位 14.48/20（20R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.04/40（選択性補正込み）・能力順位 14.85/20（20R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（10.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 59.6%（同じ20Rの実績 31.0%）／券種別 EXACTA 13点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 104点 PFS 37.4%／WIDE 30点 PFS 36.0%／WIN 2点 PFS 195.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 52.4% 的中赤字 2/3／SOLID 13R PFS 21.3% 的中赤字 4/5／市場ミラーとの差 20R：実績 31.0% − ミラー 49.9% = Δ -18.9pt（95%区間 -62.2〜26.2、最高1R除き -32.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（20R）／組だけ的中（三連単は外れ）5R・着順まで的中 9R／的中 10R のうち的中赤字 2R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 56.0%（同じ20Rの実績 154.1%）／券種別 EXACTA 300点 PFS 198.5%／TRIFECTA 900点 PFS 139.3%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 102.3% 的中赤字 2/5／SOLID 13R PFS 182.0% 的中赤字 0/5／市場ミラーとの差 20R：実績 154.1% − ミラー 89.1% = Δ 65.0pt（95%区間 -78.3〜207.6、最高1R除き 29.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 5／予算で削除 0／予想で除外 23／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 60}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 19／予算で削除 2／予想で除外 20／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 145, 'BUDGET_COMPRESSED': 60}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 15R、2着が P2 役割 1R）：STATIC 1/5（平均4.2位）／STYLE_COND 1/5（平均4.2位） 救済0・喪失0／MARKET_COND 1/5（平均4.6位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 8R、2着が P2 役割 10R）：STATIC 11/12（平均2.83位）／STYLE_COND 11/12（平均2.92位） 救済0・喪失0／MARKET_COND 11/12（平均4.25位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 14 | 0 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 20 | 24,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
