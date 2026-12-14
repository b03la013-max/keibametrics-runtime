# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 26／PAPER PFS 76.0%／正式推薦 PFS 77.1%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 7, 'NONE': 4, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 7 | 25.4 | 40.2 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1} |
| KNZ | 7 | 39.7 | 93.3 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2} |
| MIZ | 12 | 117.1 | 89.2 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 16／正式試行 29・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 76.0%／正式推薦 77.1%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KAW_06': 'DELIVERY_SUBMITTED', 'KAW_07': 'DELIVERY_SUBMITTED', 'KAW_08': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'KNZ_06': 'DELIVERY_SUBMITTED', 'KNZ_07': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／正式停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KAW_06': 'DELIVERY_SUBMITTED', 'KAW_07': 'DELIVERY_SUBMITTED', 'KAW_08': 'DELIVERY_SUBMITTED', 'KAW_09': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'KNZ_06': 'DELIVERY_SUBMITTED', 'KNZ_07': 'DELIVERY_SUBMITTED', 'KNZ_08': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 26 | 42.3% | 69.2% | 42.3% | 23.1% | 23.1% | 15.4% | 26.9% | 1.58 |
| 正式推薦 | 26 | 38.5% | 53.8% | 53.8% | 84.6% | 100.0% | 53.8% | 11.5% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.3%（無作為10.0%、差+32.3）／P2 平均1.0頭 的中23.1%（無作為10.0%、差+13.1）／P3 平均1.0頭 的中23.1%（無作為10.0%、差+13.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中53.8%（無作為29.9%、差+23.9）／P2 平均6.0頭 的中84.6%（無作為59.9%、差+24.7）／P3 平均10.23頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.65/40（選択性補正込み）・能力順位 13.79/20（26R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.7/40（選択性補正込み）・能力順位 13.6/20（26R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（10.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 2R／的中 8R のうち的中赤字 1R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 30.9%（同じ26Rの実績 76.0%）／券種別 EXACTA 14点 PFS 179.3%／TRIFECTA 32点 PFS 189.7%／TRIO 136点 PFS 52.6%／WIDE 42点 PFS 32.4%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 0.0% 的中赤字 0/0／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 13R PFS 134.6% 的中赤字 1/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 24R：実績 74.1% − ミラー 43.9% = Δ 30.2pt（95%区間 -21.3〜78.5、最高1R除き 10.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（26R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 24.5%（同じ26Rの実績 77.1%）／券種別 EXACTA 345点 PFS 67.5%／TRIFECTA 435点 PFS 84.7%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 101.1% 的中赤字 2/3／OPEN 2R PFS 41.7% 的中赤字 1/1／SOLID 13R PFS 70.0% 的中赤字 4/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 24R：実績 83.5% − ミラー 32.0% = Δ 51.6pt（95%区間 -21.5〜142.4、最高1R除き 14.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 11／予算で削除 0／予想で除外 24／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 78}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 14／予算で削除 9／予想で除外 30／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 156, 'BUDGET_COMPRESSED': 110}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 15R、2着が P2 役割 3R）：STATIC 3/11（平均3.55位）／STYLE_COND 1/11（平均3.73位） 救済0・喪失2／MARKET_COND 1/10（平均3.6位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 12R、2着が P2 役割 11R）：STATIC 11/14（平均3.79位）／STYLE_COND 11/14（平均3.64位） 救済0・喪失0／MARKET_COND 12/13（平均3.38位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 12 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 11,490 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 26 | 56,490 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
