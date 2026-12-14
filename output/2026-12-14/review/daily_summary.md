# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 111.1%／正式推薦 PFS 83.1%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 3, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 3 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 3} |
| KNZ | 3 | 109.5 | 114.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1, 'NONE': 1} |
| MIZ | 10 | 136.1 | 98.7 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 16／正式試行 22・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 111.1%／正式推薦 83.1%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED'}／正式停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 43.8% | 62.5% | 43.8% | 37.5% | 25.0% | 18.8% | 37.5% | 1.69 |
| 正式推薦 | 16 | 31.2% | 50.0% | 50.0% | 75.0% | 100.0% | 50.0% | 12.5% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中43.8%（無作為10.1%、差+33.6）／P2 平均1.0頭 的中37.5%（無作為10.1%、差+27.4）／P3 平均1.0頭 的中25.0%（無作為10.1%、差+14.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為30.4%、差+19.6）／P2 平均6.0頭 的中75.0%（無作為60.8%、差+14.2）／P3 平均10.06頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.62/40（選択性補正込み）・能力順位 14.33/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.84/40（選択性補正込み）・能力順位 13.09/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（12.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 7R のうち的中赤字 1R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 20.7%（同じ16Rの実績 111.1%）／券種別 EXACTA 11点 PFS 228.2%／TRIFECTA 24点 PFS 252.9%／TRIO 82点 PFS 75.1%／WIDE 24点 PFS 42.9%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 0.0% 的中赤字 0/0／SOLID 9R PFS 175.2% 的中赤字 1/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 14R：実績 111.9% − ミラー 62.8% = Δ 49.1pt（95%区間 -34.5〜116.8、最高1R除き 17.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）1R・着順まで的中 2R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 18.2%（同じ16Rの実績 83.1%）／券種別 EXACTA 218点 PFS 39.8%／TRIFECTA 262点 PFS 119.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 151.2% 的中赤字 0/1／SOLID 9R PFS 46.9% 的中赤字 3/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 14R：実績 94.9% − ミラー 42.7% = Δ 52.2pt（95%区間 -59.9〜209.1、最高1R除き -13.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 10／予算で削除 0／予想で除外 13／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 7／予算で削除 4／予想で除外 22／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 96, 'BUDGET_COMPRESSED': 65}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 9R、2着が P2 役割 3R）：STATIC 3/7（平均3.14位）／STYLE_COND 1/7（平均3.57位） 救済0・喪失2／MARKET_COND 0/6（平均3.17位） 救済0・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 8R、2着が P2 役割 5R）：STATIC 5/8（平均4.5位）／STYLE_COND 5/8（平均4.62位） 救済0・喪失0／MARKET_COND 7/7（平均3.14位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 24,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 6,610 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 39,610 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
