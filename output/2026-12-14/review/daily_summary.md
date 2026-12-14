# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 13／PAPER PFS 126.6%／正式推薦 PFS 75.9%
- 第一失敗：{'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 2 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 2} |
| KNZ | 2 | 113.6 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 9 | 149.7 | 109.7 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 16／正式試行 19・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 19／Signed FINAL 19／KRS5000 19／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 126.6%／正式推薦 75.9%／実購入なし
5. Learning：RESULT署名検証 15／学習状態保存 15／前Raceの学習状態を結合した正式Race 19（Production変更なし）
6. 障害・改善：停止 なし／正式停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED'}／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 13 | 53.8% | 61.5% | 53.8% | 38.5% | 30.8% | 23.1% | 38.5% | 1.77 |
| 正式推薦 | 13 | 38.5% | 53.8% | 53.8% | 69.2% | 100.0% | 53.8% | 7.7% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中53.8%（無作為9.9%、差+43.9）／P2 平均1.0頭 的中38.5%（無作為9.9%、差+28.6）／P3 平均1.0頭 的中30.8%（無作為9.9%、差+20.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中53.8%（無作為29.7%、差+24.1）／P2 平均6.0頭 的中69.2%（無作為59.4%、差+9.8）／P3 平均10.23頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 20.0/40（選択性補正込み）・能力順位 14.92/20（13R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.06/40（選択性補正込み）・能力順位 13.46/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（15.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 6R のうち的中赤字 1R／損益分岐の倍率 平均 9.2倍／同じ点数を無作為に選んだ場合の期待PFS 18.4%（同じ13Rの実績 126.6%）／券種別 EXACTA 11点 PFS 228.2%／TRIFECTA 24点 PFS 252.9%／TRIO 65点 PFS 86.2%／WIDE 18点 PFS 48.9%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 198.2% 的中赤字 1/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 11R：実績 129.6% − ミラー 69.6% = Δ 60.0pt（95%区間 -39.9〜138.0、最高1R除き 22.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）1R・着順まで的中 1R／的中 4R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 15.3%（同じ13Rの実績 75.9%）／券種別 EXACTA 180点 PFS 31.1%／TRIFECTA 210点 PFS 114.4%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 181.5% 的中赤字 0/1／SOLID 7R PFS 11.4% 的中赤字 3/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 11R：実績 89.7% − ミラー 52.5% = Δ 37.2pt（95%区間 -95.8〜232.7、最高1R除き -49.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 9／予算で削除 0／予想で除外 11／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 39}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 5／予算で削除 4／予想で除外 18／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 78, 'BUDGET_COMPRESSED': 55}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 6R、2着が P2 役割 3R）：STATIC 3/7（平均3.14位）／STYLE_COND 1/7（平均3.57位） 救済0・喪失2／MARKET_COND 0/6（平均3.17位） 救済0・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 6R、2着が P2 役割 4R）：STATIC 4/7（平均4.86位）／STYLE_COND 4/7（平均4.86位） 救済0・喪失0／MARKET_COND 6/6（平均3.17位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 6,610 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 13 | 33,610 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
