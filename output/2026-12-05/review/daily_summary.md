# 地方版 2026-12-05 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 28.0%／正式推薦 PFS 230.9%
- 第一失敗：{'TICKET_SELECTION': 3, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 6 | 27.5 | 577.2 | {'TICKET_SELECTION': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| SAG | 6 | 28.4 | 0.0 | {'TICKET_SELECTION': 1, 'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 16／正式試行 16・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 16／Signed FINAL 16／KRS5000 16／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 28.0%／正式推薦 230.9%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 16（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 16.7% | 66.7% | 16.7% | 8.3% | 8.3% | 16.7% | 33.3% | 1.75 |
| 正式推薦 | 12 | 25.0% | 58.3% | 58.3% | 75.0% | 100.0% | 58.3% | 41.7% | 2.17 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中16.7%（無作為10.0%、差+6.7）／P2 平均1.0頭 的中8.3%（無作為10.0%、差-1.7）／P3 平均1.0頭 的中8.3%（無作為10.0%、差-1.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.3%（無作為30.0%、差+28.3）／P2 平均6.0頭 的中75.0%（無作為60.1%、差+14.9）／P3 平均10.17頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.5/40（選択性補正込み）・能力順位 14.35/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.37/40（選択性補正込み）・能力順位 15.2/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（11.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 5R のうち的中赤字 4R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 18.6%（同じ12Rの実績 28.0%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 60点 PFS 36.3%／WIDE 18点 PFS 24.4%／WIN 1点 PFS 260.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 50.0% 的中赤字 2/2／SOLID 10R PFS 24.2% 的中赤字 2/3／市場ミラーとの差 12R：実績 28.0% − ミラー 61.1% = Δ -33.1pt（95%区間 -95.6〜20.9、最高1R除き -47.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）3R・着順まで的中 5R／的中 5R のうち的中赤字 1R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 31.3%（同じ12Rの実績 188.3%）／券種別 EXACTA 180点 PFS 181.7%／TRIFECTA 540点 PFS 190.5%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 23.6% 的中赤字 1/1／SOLID 10R PFS 221.2% 的中赤字 0/4／市場ミラーとの差 12R：実績 188.3% − ミラー 104.7% = Δ 83.6pt（95%区間 -144.0〜313.4、最高1R除き 24.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 4／予算で削除 0／予想で除外 13／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 10／予算で削除 0／予想で除外 14／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 87, 'BUDGET_COMPRESSED': 35}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 10R、2着が P2 役割 0R）：STATIC 0/2（平均5.5位）／STYLE_COND 0/2（平均5.5位） 救済0・喪失0／MARKET_COND 1/2（平均4.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 5R、2着が P2 役割 5R）：STATIC 6/7（平均3.29位）／STYLE_COND 6/7（平均3.29位） 救済0・喪失0／MARKET_COND 6/7（平均4.29位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 7 | 0 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 12,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 18,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
