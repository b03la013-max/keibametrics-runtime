# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 25／PAPER PFS 79.1%／正式推薦 PFS 80.2%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 7, 'NONE': 4, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 6 | 30.7 | 46.9 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1} |
| KNZ | 7 | 39.7 | 93.3 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2} |
| MIZ | 12 | 117.1 | 89.2 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 16／正式試行 29・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 79.1%／正式推薦 80.2%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KAW_06': 'DELIVERY_SUBMITTED', 'KAW_07': 'DELIVERY_SUBMITTED', 'KAW_08': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'KNZ_06': 'DELIVERY_SUBMITTED', 'KNZ_07': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／正式停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KAW_06': 'DELIVERY_SUBMITTED', 'KAW_07': 'DELIVERY_SUBMITTED', 'KAW_08': 'DELIVERY_SUBMITTED', 'KAW_09': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'KNZ_06': 'DELIVERY_SUBMITTED', 'KNZ_07': 'DELIVERY_SUBMITTED', 'KNZ_08': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 44.0% | 72.0% | 44.0% | 24.0% | 20.0% | 16.0% | 28.0% | 1.6 |
| 正式推薦 | 25 | 40.0% | 56.0% | 56.0% | 84.0% | 100.0% | 56.0% | 12.0% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中44.0%（無作為10.0%、差+34.0）／P2 平均1.0頭 的中24.0%（無作為10.0%、差+14.0）／P3 平均1.0頭 的中20.0%（無作為10.0%、差+10.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中56.0%（無作為30.1%、差+25.9）／P2 平均6.0頭 的中84.0%（無作為60.3%、差+23.7）／P3 平均10.16頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.84/40（選択性補正込み）・能力順位 13.97/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.87/40（選択性補正込み）・能力順位 13.62/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（11.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 2R／的中 8R のうち的中赤字 1R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 31.8%（同じ25Rの実績 79.1%）／券種別 EXACTA 14点 PFS 179.3%／TRIFECTA 32点 PFS 189.7%／TRIO 129点 PFS 55.4%／WIDE 40点 PFS 34.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 0.0% 的中赤字 0/0／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 13R PFS 134.6% 的中赤字 1/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 23R：実績 77.4% − ミラー 45.8% = Δ 31.6pt（95%区間 -21.8〜81.2、最高1R除き 11.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 25.3%（同じ25Rの実績 80.2%）／券種別 EXACTA 332点 PFS 70.2%／TRIFECTA 418点 PFS 88.2%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 112.4% 的中赤字 2/3／OPEN 2R PFS 41.7% 的中赤字 1/1／SOLID 13R PFS 70.0% 的中赤字 4/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 23R：実績 87.2% − ミラー 33.4% = Δ 53.8pt（95%区間 -20.5〜151.0、最高1R除き 15.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 11／予算で削除 0／予想で除外 23／未生成・券種なし 41／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 14／予算で削除 9／予想で除外 28／未生成・券種なし 24／役割馬の行き先 {'PURCHASED': 150, 'BUDGET_COMPRESSED': 104}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 14R、2着が P2 役割 3R）：STATIC 3/11（平均3.55位）／STYLE_COND 1/11（平均3.73位） 救済0・喪失2／MARKET_COND 1/10（平均3.6位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 11R、2着が P2 役割 11R）：STATIC 11/14（平均3.79位）／STYLE_COND 11/14（平均3.64位） 救済0・喪失0／MARKET_COND 12/13（平均3.38位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 33,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 11,490 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 53,490 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
