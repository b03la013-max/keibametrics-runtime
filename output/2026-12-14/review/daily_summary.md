# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 22／PAPER PFS 87.6%／正式推薦 PFS 88.9%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 6, 'NONE': 4, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 5 | 36.7 | 56.3 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1} |
| KNZ | 5 | 52.3 | 120.6 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1, 'NONE': 2, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 12 | 117.1 | 89.2 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 16／正式試行 25・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 25／Signed FINAL 25／KRS5000 25／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 87.6%／正式推薦 88.9%／実購入なし
5. Learning：RESULT署名検証 22／学習状態保存 22／前Raceの学習状態を結合した正式Race 25（Production変更なし）
6. 障害・改善：停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KAW_06': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'KNZ_06': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／正式停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KAW_06': 'DELIVERY_SUBMITTED', 'KAW_07': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'KNZ_06': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 22 | 50.0% | 68.2% | 50.0% | 27.3% | 22.7% | 18.2% | 31.8% | 1.64 |
| 正式推薦 | 22 | 45.5% | 59.1% | 59.1% | 81.8% | 100.0% | 59.1% | 13.6% | 1.55 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為10.1%、差+39.9）／P2 平均1.0頭 的中27.3%（無作為10.1%、差+17.2）／P3 平均1.0頭 的中22.7%（無作為10.1%、差+12.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.1%（無作為30.2%、差+28.8）／P2 平均6.0頭 的中81.8%（無作為60.5%、差+21.3）／P3 平均10.14頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.32/40（選択性補正込み）・能力順位 14.16/20（22R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.97/40（選択性補正込み）・能力順位 13.59/20（22R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（12.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 2R／的中 8R のうち的中赤字 1R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 28.3%（同じ22Rの実績 87.6%）／券種別 EXACTA 14点 PFS 179.3%／TRIFECTA 32点 PFS 189.7%／TRIO 114点 PFS 62.7%／WIDE 34点 PFS 40.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 0.0% 的中赤字 0/0／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 11R PFS 151.2% 的中赤字 1/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 86.4% − ミラー 51.2% = Δ 35.2pt（95%区間 -23.1〜90.2、最高1R除き 12.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（22R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 21.5%（同じ22Rの実績 88.9%）／券種別 EXACTA 294点 PFS 74.1%／TRIFECTA 366点 PFS 100.7%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 126.4% 的中赤字 2/3／OPEN 2R PFS 41.7% 的中赤字 1/1／SOLID 11R PFS 78.2% 的中赤字 3/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 97.8% − ミラー 35.9% = Δ 61.9pt（95%区間 -25.9〜178.3、最高1R除き 17.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 11／予算で削除 0／予想で除外 20／未生成・券種なし 35／役割馬の行き先 {'PURCHASED': 66}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 13／予算で削除 8／予想で除外 24／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 133, 'BUDGET_COMPRESSED': 90}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 11R、2着が P2 役割 3R）：STATIC 3/11（平均3.55位）／STYLE_COND 1/11（平均3.73位） 救済0・喪失2／MARKET_COND 1/10（平均3.6位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 9R、2着が P2 役割 10R）：STATIC 10/13（平均3.92位）／STYLE_COND 10/13（平均3.77位） 救済0・喪失0／MARKET_COND 11/12（平均3.42位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 27,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 9,990 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 22 | 45,990 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
