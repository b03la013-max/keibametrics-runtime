# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 33／PAPER PFS 63.3%／正式推薦 PFS 75.1%
- 第一失敗：{'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 9, 'NONE': 6, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 11 | 30.3 | 67.5 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2, 'NONE': 3} |
| KNZ | 10 | 26.1 | 66.6 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3} |
| MIZ | 12 | 117.1 | 89.2 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 17／正式試行 35・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 63.3%／正式推薦 75.1%／実購入なし
5. Learning：RESULT署名検証 33／学習状態保存 33／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KAW_06': 'DELIVERY_SUBMITTED', 'KAW_07': 'DELIVERY_SUBMITTED', 'KAW_08': 'DELIVERY_SUBMITTED', 'KAW_09': 'DELIVERY_SUBMITTED', 'KAW_10': 'DELIVERY_SUBMITTED', 'KAW_11': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'KNZ_06': 'DELIVERY_SUBMITTED', 'KNZ_07': 'DELIVERY_SUBMITTED', 'KNZ_08': 'DELIVERY_SUBMITTED', 'KNZ_09': 'DELIVERY_SUBMITTED', 'KNZ_10': 'DELIVERY_SUBMITTED', 'KNZ_11': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／正式停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KAW_06': 'DELIVERY_SUBMITTED', 'KAW_07': 'DELIVERY_SUBMITTED', 'KAW_08': 'DELIVERY_SUBMITTED', 'KAW_09': 'DELIVERY_SUBMITTED', 'KAW_10': 'DELIVERY_SUBMITTED', 'KAW_11': 'DELIVERY_SUBMITTED', 'KAW_12': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'KNZ_06': 'DELIVERY_SUBMITTED', 'KNZ_07': 'DELIVERY_SUBMITTED', 'KNZ_08': 'DELIVERY_SUBMITTED', 'KNZ_09': 'DELIVERY_SUBMITTED', 'KNZ_10': 'DELIVERY_SUBMITTED', 'KNZ_11': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 33 | 36.4% | 63.6% | 36.4% | 24.2% | 18.2% | 15.2% | 24.2% | 1.55 |
| 正式推薦 | 33 | 39.4% | 54.5% | 54.5% | 84.8% | 100.0% | 54.5% | 12.1% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.4%（無作為9.9%、差+26.5）／P2 平均1.0頭 的中24.2%（無作為9.9%、差+14.4）／P3 平均1.0頭 的中18.2%（無作為9.9%、差+8.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中54.5%（無作為29.6%、差+24.9）／P2 平均6.0頭 的中84.8%（無作為59.3%、差+25.6）／P3 平均10.3頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.64/40（選択性補正込み）・能力順位 13.81/20（33R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.0/40（選択性補正込み）・能力順位 13.69/20（33R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（12.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 2R／的中 10R のうち的中赤字 3R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 43.5%（同じ33Rの実績 63.3%）／券種別 EXACTA 20点 PFS 146.0%／TRIFECTA 48点 PFS 126.5%／TRIO 171点 PFS 46.6%／WIDE 52点 PFS 29.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 0.0% 的中赤字 0/0／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 18R PFS 102.6% 的中赤字 3/10／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 31R：実績 61.2% − ミラー 51.3% = Δ 10.0pt（95%区間 -35.5〜51.4、最高1R除き -5.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（33R）／組だけ的中（三連単は外れ）3R・着順まで的中 4R／的中 15R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 36.8%（同じ33Rの実績 75.1%）／券種別 EXACTA 435点 PFS 82.4%／TRIFECTA 555点 PFS 69.4%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 101.0% 的中赤字 2/4／OPEN 2R PFS 41.7% 的中赤字 1/1／SOLID 18R PFS 65.7% 的中赤字 6/10／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 31R：実績 80.0% − ミラー 43.7% = Δ 36.3pt（95%区間 -28.9〜113.8、最高1R除き 7.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 13／予算で削除 0／予想で除外 33／未生成・券種なし 53／役割馬の行き先 {'PURCHASED': 99}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 19／予算で削除 12／予想で除外 36／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 199, 'BUDGET_COMPRESSED': 141}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 21R、2着が P2 役割 3R）：STATIC 3/12（平均3.5位）／STYLE_COND 1/12（平均3.67位） 救済0・喪失2／MARKET_COND 1/11（平均3.55位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 15R、2着が P2 役割 15R）：STATIC 15/18（平均3.61位）／STYLE_COND 15/18（平均3.5位） 救済0・喪失0／MARKET_COND 16/17（平均3.47位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 15 | 45,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 15,050 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 33 | 69,050 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
