# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 65.9%／正式推薦 PFS 73.8%
- 第一失敗：{'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 9, 'NONE': 5, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 10 | 31.1 | 55.1 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2} |
| KNZ | 9 | 28.4 | 74.0 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3} |
| MIZ | 12 | 117.1 | 89.2 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 16／正式試行 35・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 65.9%／正式推薦 73.8%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KAW_06': 'DELIVERY_SUBMITTED', 'KAW_07': 'DELIVERY_SUBMITTED', 'KAW_08': 'DELIVERY_SUBMITTED', 'KAW_09': 'DELIVERY_SUBMITTED', 'KAW_10': 'DELIVERY_SUBMITTED', 'KAW_11': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'KNZ_06': 'DELIVERY_SUBMITTED', 'KNZ_07': 'DELIVERY_SUBMITTED', 'KNZ_08': 'DELIVERY_SUBMITTED', 'KNZ_09': 'DELIVERY_SUBMITTED', 'KNZ_10': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／正式停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KAW_06': 'DELIVERY_SUBMITTED', 'KAW_07': 'DELIVERY_SUBMITTED', 'KAW_08': 'DELIVERY_SUBMITTED', 'KAW_09': 'DELIVERY_SUBMITTED', 'KAW_10': 'DELIVERY_SUBMITTED', 'KAW_11': 'DELIVERY_SUBMITTED', 'KAW_12': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'KNZ_06': 'DELIVERY_SUBMITTED', 'KNZ_07': 'DELIVERY_SUBMITTED', 'KNZ_08': 'DELIVERY_SUBMITTED', 'KNZ_09': 'DELIVERY_SUBMITTED', 'KNZ_10': 'DELIVERY_SUBMITTED', 'KNZ_11': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 38.7% | 64.5% | 38.7% | 25.8% | 19.4% | 16.1% | 25.8% | 1.55 |
| 正式推薦 | 31 | 41.9% | 54.8% | 54.8% | 87.1% | 100.0% | 54.8% | 12.9% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.7%（無作為9.9%、差+28.8）／P2 平均1.0頭 的中25.8%（無作為9.9%、差+15.9）／P3 平均1.0頭 的中19.4%（無作為9.9%、差+9.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中54.8%（無作為29.7%、差+25.1）／P2 平均6.0頭 的中87.1%（無作為59.4%、差+27.7）／P3 平均10.29頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.13/40（選択性補正込み）・能力順位 13.84/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.05/40（選択性補正込み）・能力順位 13.71/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（12.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 2R／的中 9R のうち的中赤字 2R／損益分岐の倍率 平均 9.0倍／同じ点数を無作為に選んだ場合の期待PFS 44.8%（同じ31Rの実績 65.9%）／券種別 EXACTA 20点 PFS 146.0%／TRIFECTA 48点 PFS 126.5%／TRIO 161点 PFS 49.5%／WIDE 48点 PFS 28.3%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 0.0% 的中赤字 0/0／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 16R PFS 110.4% 的中赤字 2/9／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 29R：実績 63.9% − ミラー 45.9% = Δ 18.0pt（95%区間 -24.9〜61.3、最高1R除き 1.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）2R・着順まで的中 4R／的中 14R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 37.8%（同じ31Rの実績 73.8%）／券種別 EXACTA 408点 PFS 73.8%／TRIFECTA 522点 PFS 73.8%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 101.0% 的中赤字 2/4／OPEN 2R PFS 41.7% 的中赤字 1/1／SOLID 16R PFS 62.0% 的中赤字 6/9／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 29R：実績 78.9% − ミラー 36.8% = Δ 42.1pt（95%区間 -21.3〜122.0、最高1R除き 11.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 13／予算で削除 0／予想で除外 31／未生成・券種なし 49／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 18／予算で削除 11／予想で除外 34／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 186, 'BUDGET_COMPRESSED': 133}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 19R、2着が P2 役割 3R）：STATIC 3/12（平均3.5位）／STYLE_COND 1/12（平均3.67位） 救済0・喪失2／MARKET_COND 1/11（平均3.55位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 14R、2着が P2 役割 14R）：STATIC 14/17（平均3.53位）／STYLE_COND 14/17（平均3.41位） 救済0・喪失0／MARKET_COND 15/16（平均3.31位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 14 | 42,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 15,050 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 66,050 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
