# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 15／PAPER PFS 116.8%／正式推薦 PFS 88.6%
- 第一失敗：{'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 3, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 2 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 2} |
| KNZ | 3 | 109.5 | 114.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1, 'NONE': 1} |
| MIZ | 10 | 136.1 | 98.7 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 16／正式試行 20・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 20／Signed FINAL 20／KRS5000 20／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 116.8%／正式推薦 88.6%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 20（Production変更なし）
6. 障害・改善：停止 {'KNZ_04': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED'}／正式停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 15 | 46.7% | 66.7% | 46.7% | 40.0% | 26.7% | 20.0% | 40.0% | 1.8 |
| 正式推薦 | 15 | 33.3% | 53.3% | 53.3% | 73.3% | 100.0% | 53.3% | 13.3% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中46.7%（無作為10.0%、差+36.7）／P2 平均1.0頭 的中40.0%（無作為10.0%、差+30.0）／P3 平均1.0頭 的中26.7%（無作為10.0%、差+16.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中53.3%（無作為29.9%、差+23.4）／P2 平均6.0頭 的中73.3%（無作為59.8%、差+13.5）／P3 平均10.2頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.8/40（選択性補正込み）・能力順位 14.89/20（15R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.36/40（選択性補正込み）・能力順位 13.62/20（15R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（13.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 7R のうち的中赤字 1R／損益分岐の倍率 平均 9.0倍／同じ点数を無作為に選んだ場合の期待PFS 18.7%（同じ15Rの実績 116.8%）／券種別 EXACTA 11点 PFS 228.2%／TRIFECTA 24点 PFS 252.9%／TRIO 77点 PFS 80.0%／WIDE 22点 PFS 46.8%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 190.0% 的中赤字 1/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 13R：実績 118.3% − ミラー 60.4% = Δ 57.9pt（95%区間 -24.3〜127.1、最高1R除き 25.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（15R）／組だけ的中（三連単は外れ）1R・着順まで的中 2R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 18.3%（同じ15Rの実績 88.6%）／券種別 EXACTA 205点 PFS 42.3%／TRIFECTA 245点 PFS 127.3%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 151.2% 的中赤字 0/1／SOLID 8R PFS 52.7% 的中赤字 3/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 13R：実績 102.2% − ミラー 44.4% = Δ 57.8pt（95%区間 -63.2〜220.9、最高1R除き -13.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 10／予算で削除 0／予想で除外 12／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 45}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 7／予算で削除 4／予想で除外 20／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 90, 'BUDGET_COMPRESSED': 63}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 8R、2着が P2 役割 3R）：STATIC 3/7（平均3.14位）／STYLE_COND 1/7（平均3.57位） 救済0・喪失2／MARKET_COND 0/6（平均3.17位） 救済0・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 7R、2着が P2 役割 5R）：STATIC 5/8（平均4.5位）／STYLE_COND 5/8（平均4.62位） 救済0・喪失0／MARKET_COND 7/7（平均3.14位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 21,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 6,610 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 15 | 36,610 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
