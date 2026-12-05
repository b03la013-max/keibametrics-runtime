# 地方版 2026-12-05 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 36.2%／正式推薦 PFS 192.4%
- 第一失敗：{'TICKET_SELECTION': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 8 | 46.8 | 384.8 | {'TICKET_SELECTION': 3, 'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |
| SAG | 9 | 25.3 | 0.0 | {'TICKET_SELECTION': 3, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 21／正式試行 21・発走前送信 21（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 21／Signed FINAL 21／KRS5000 21／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 36.2%／正式推薦 192.4%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 21（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 23.5% | 58.8% | 23.5% | 11.8% | 11.8% | 17.6% | 29.4% | 1.71 |
| 正式推薦 | 17 | 23.5% | 58.8% | 58.8% | 82.4% | 100.0% | 58.8% | 41.2% | 2.06 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中23.5%（無作為10.0%、差+13.6）／P2 平均1.0頭 的中11.8%（無作為10.0%、差+1.8）／P3 平均1.0頭 的中11.8%（無作為10.0%、差+1.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.8%（無作為29.9%、差+28.9）／P2 平均6.0頭 的中82.4%（無作為59.8%、差+22.5）／P3 平均10.24頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.59/40（選択性補正込み）・能力順位 14.42/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.79/40（選択性補正込み）・能力順位 14.89/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（12.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 57.8%（同じ17Rの実績 36.2%）／券種別 EXACTA 13点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 85点 PFS 45.8%／WIDE 24点 PFS 45.0%／WIN 2点 PFS 195.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 97.6% 的中赤字 2/3／SOLID 13R PFS 21.3% 的中赤字 4/5／市場ミラーとの差 17R：実績 36.2% − ミラー 50.7% = Δ -14.5pt（95%区間 -65.6〜36.6、最高1R除き -30.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）5R・着順まで的中 7R／的中 8R のうち的中赤字 1R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 61.4%（同じ17Rの実績 170.8%）／券種別 EXACTA 255点 PFS 225.4%／TRIFECTA 765点 PFS 152.6%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 134.5% 的中赤字 1/3／SOLID 13R PFS 182.0% 的中赤字 0/5／市場ミラーとの差 17R：実績 170.8% − ミラー 99.8% = Δ 71.0pt（95%区間 -95.6〜238.7、最高1R除き 29.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 5／予算で削除 0／予想で除外 20／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 15／予算で削除 2／予想で除外 18／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 124, 'BUDGET_COMPRESSED': 50}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 13R、2着が P2 役割 1R）：STATIC 1/4（平均4.5位）／STYLE_COND 1/4（平均4.5位） 救済0・喪失0／MARKET_COND 1/4（平均4.5位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 7R、2着が P2 役割 8R）：STATIC 9/10（平均3.0位）／STYLE_COND 9/10（平均3.0位） 救済0・喪失0／MARKET_COND 9/10（平均4.5位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 11 | 0 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 24,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
