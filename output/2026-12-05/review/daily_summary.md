# 地方版 2026-12-05 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 32.7%／正式推薦 PFS 192.4%
- 第一失敗：{'TICKET_SELECTION': 8, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 9 | 42.8 | 384.8 | {'TICKET_SELECTION': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |
| SAG | 10 | 22.6 | 0.0 | {'TICKET_SELECTION': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 32.7%／正式推薦 192.4%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 26.3% | 63.2% | 26.3% | 10.5% | 15.8% | 15.8% | 26.3% | 1.74 |
| 正式推薦 | 19 | 31.6% | 63.2% | 63.2% | 84.2% | 100.0% | 63.2% | 47.4% | 2.05 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.3%（無作為9.9%、差+16.4）／P2 平均1.0頭 的中10.5%（無作為9.9%、差+0.6）／P3 平均1.0頭 的中15.8%（無作為9.9%、差+5.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.2%（無作為29.8%、差+33.4）／P2 平均6.0頭 的中84.2%（無作為59.6%、差+24.7）／P3 平均10.26頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.16/40（選択性補正込み）・能力順位 14.66/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.4/40（選択性補正込み）・能力順位 15.13/20（19R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（11.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 53.1%（同じ19Rの実績 32.7%）／券種別 EXACTA 13点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 97点 PFS 40.1%／WIDE 28点 PFS 38.6%／WIN 2点 PFS 195.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 62.9% 的中赤字 2/3／SOLID 13R PFS 21.3% 的中赤字 4/5／市場ミラーとの差 19R：実績 32.7% − ミラー 50.1% = Δ -17.4pt（95%区間 -62.9〜27.8、最高1R除き -31.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（19R）／組だけ的中（三連単は外れ）5R・着順まで的中 9R／的中 10R のうち的中赤字 2R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 55.6%（同じ19Rの実績 162.2%）／券種別 EXACTA 285点 PFS 209.0%／TRIFECTA 855点 PFS 146.6%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 119.3% 的中赤字 2/5／SOLID 13R PFS 182.0% 的中赤字 0/5／市場ミラーとの差 19R：実績 162.2% − ミラー 92.3% = Δ 69.9pt（95%区間 -76.2〜222.2、最高1R除き 32.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 5／予算で削除 0／予想で除外 22／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 19／予算で削除 2／予想で除外 18／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 138, 'BUDGET_COMPRESSED': 57}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 14R、2着が P2 役割 1R）：STATIC 1/5（平均4.2位）／STYLE_COND 1/5（平均4.2位） 救済0・喪失0／MARKET_COND 1/5（平均4.6位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 7R、2着が P2 役割 10R）：STATIC 11/12（平均2.83位）／STYLE_COND 11/12（平均2.92位） 救済0・喪失0／MARKET_COND 11/12（平均4.25位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 13 | 0 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 24,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
