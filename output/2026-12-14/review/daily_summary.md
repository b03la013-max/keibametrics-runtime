# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 18／PAPER PFS 94.4%／正式推薦 PFS 89.2%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 3, 'NONE': 3, 'CAPITAL_EFFICIENCY': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 3 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 3} |
| KNZ | 4 | 62.2 | 133.7 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| MIZ | 11 | 124.7 | 97.3 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 16／正式試行 22・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 94.4%／正式推薦 89.2%／実購入なし
5. Learning：RESULT署名検証 18／学習状態保存 18／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED'}／正式停止 {'KAW_04': 'DELIVERY_SUBMITTED', 'KAW_05': 'DELIVERY_SUBMITTED', 'KNZ_04': 'DELIVERY_SUBMITTED', 'KNZ_05': 'DELIVERY_SUBMITTED', 'MIZ_11': 'DELIVERY_SUBMITTED', 'MIZ_12': 'DELIVERY_SUBMITTED'}／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 44.4% | 66.7% | 44.4% | 33.3% | 22.2% | 22.2% | 33.3% | 1.61 |
| 正式推薦 | 18 | 38.9% | 55.6% | 55.6% | 77.8% | 100.0% | 55.6% | 11.1% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中44.4%（無作為10.1%、差+34.4）／P2 平均1.0頭 的中33.3%（無作為10.1%、差+23.3）／P3 平均1.0頭 的中22.2%（無作為10.1%、差+12.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.6%（無作為30.2%、差+25.3）／P2 平均6.0頭 的中77.8%（無作為60.5%、差+17.3）／P3 平均10.11頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.0/40（選択性補正込み）・能力順位 14.27/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.48/40（選択性補正込み）・能力順位 13.22/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（14.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 7R のうち的中赤字 1R／損益分岐の倍率 平均 9.3倍／同じ点数を無作為に選んだ場合の期待PFS 27.0%（同じ18Rの実績 94.4%）／券種別 EXACTA 14点 PFS 179.3%／TRIFECTA 32点 PFS 189.7%／TRIO 94点 PFS 65.5%／WIDE 26点 PFS 39.6%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 148.8% 的中赤字 1/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 16R：実績 93.6% − ミラー 52.5% = Δ 41.0pt（95%区間 -27.3〜104.6、最高1R除き 14.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）2R・着順まで的中 2R／的中 7R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 21.5%（同じ18Rの実績 89.2%）／券種別 EXACTA 242点 PFS 70.1%／TRIFECTA 298点 PFS 104.7%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 151.2% 的中赤字 0/1／OPEN 1R PFS 83.3% 的中赤字 1/1／SOLID 10R PFS 61.4% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 16R：実績 100.3% − ミラー 42.6% = Δ 57.7pt（95%区間 -46.9〜195.9、最高1R除き 1.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 10／予算で削除 0／予想で除外 17／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 9／予算で削除 6／予想で除外 22／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 108, 'BUDGET_COMPRESSED': 74}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 10R、2着が P2 役割 3R）：STATIC 3/8（平均3.25位）／STYLE_COND 1/8（平均3.5位） 救済0・喪失2／MARKET_COND 0/7（平均3.57位） 救済0・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 8R、2着が P2 役割 7R）：STATIC 7/10（平均4.4位）／STYLE_COND 7/10（平均4.3位） 救済0・喪失0／MARKET_COND 9/9（平均3.33位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 24,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 7,110 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 40,110 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
