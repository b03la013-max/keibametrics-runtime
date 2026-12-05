# 地方版 2026-12-05 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 15／PAPER PFS 23.7%／正式推薦 PFS 192.4%
- 第一失敗：{'TICKET_SELECTION': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 7 | 21.0 | 384.8 | {'TICKET_SELECTION': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |
| SAG | 8 | 26.5 | 0.0 | {'TICKET_SELECTION': 2, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 19／正式試行 19・発走前送信 19（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 19／Signed FINAL 19／KRS5000 19／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 23.7%／正式推薦 192.4%／実購入なし
5. Learning：RESULT署名検証 15／学習状態保存 15／前Raceの学習状態を結合した正式Race 19（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 15 | 13.3% | 53.3% | 13.3% | 6.7% | 6.7% | 13.3% | 26.7% | 1.67 |
| 正式推薦 | 15 | 20.0% | 53.3% | 53.3% | 80.0% | 100.0% | 53.3% | 33.3% | 2.07 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中13.3%（無作為10.0%、差+3.4）／P2 平均1.0頭 的中6.7%（無作為10.0%、差-3.3）／P3 平均1.0頭 的中6.7%（無作為10.0%、差-3.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中53.3%（無作為29.9%、差+23.5）／P2 平均6.0頭 的中80.0%（無作為59.7%、差+20.3）／P3 平均10.27頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.53/40（選択性補正込み）・能力順位 14.2/20（15R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.13/40（選択性補正込み）・能力順位 14.77/20（15R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（13.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 6R のうち的中赤字 5R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 62.1%（同じ15Rの実績 23.7%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 75点 PFS 29.1%／WIDE 22点 PFS 32.3%／WIN 1点 PFS 260.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 34.1% 的中赤字 2/2／SOLID 12R PFS 21.6% 的中赤字 3/4／市場ミラーとの差 15R：実績 23.7% − ミラー 55.5% = Δ -31.8pt（95%区間 -84.2〜10.8、最高1R除き -42.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（15R）／組だけ的中（三連単は外れ）5R・着順まで的中 5R／的中 6R のうち的中赤字 1R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 67.9%（同じ15Rの実績 174.4%）／券種別 EXACTA 225点 PFS 240.6%／TRIFECTA 675点 PFS 152.4%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 134.8% 的中赤字 1/2／SOLID 12R PFS 184.3% 的中赤字 0/4／市場ミラーとの差 15R：実績 174.4% − ミラー 102.0% = Δ 72.4pt（95%区間 -126.2〜269.5、最高1R除き 24.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 4／予算で削除 0／予想で除外 18／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 45}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 11／予算で削除 2／予想で除外 18／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 110, 'BUDGET_COMPRESSED': 44}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 13R、2着が P2 役割 0R）：STATIC 0/2（平均5.5位）／STYLE_COND 0/2（平均5.5位） 救済0・喪失0／MARKET_COND 1/2（平均4.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 7R、2着が P2 役割 6R）：STATIC 7/8（平均3.12位）／STYLE_COND 7/8（平均3.12位） 救済0・喪失0／MARKET_COND 7/8（平均4.5位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 9 | 0 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 15 | 24,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
