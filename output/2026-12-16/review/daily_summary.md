# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 36／PAPER PFS 81.1%／正式推薦 PFS 35.3%
- 第一失敗：{'NONE': 3, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 13, 'PREDICTION_ROLE_P2': 2, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 4 | 12.9 | 51.4 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 1} |
| KSM | 11 | 24.8 | 18.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 10 | 159.7 | 36.2 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 11 | 99.7 | 45.1 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 41／正式試行 41・発走前送信 41（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 41／Signed FINAL 41／KRS5000 41／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 81.1%／正式推薦 35.3%／実購入なし
5. Learning：RESULT署名検証 37／学習状態保存 37／前Raceの学習状態を結合した正式Race 41（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 36 | 44.4% | 58.3% | 44.4% | 22.2% | 5.6% | 11.1% | 27.8% | 1.47 |
| 正式推薦 | 36 | 33.3% | 63.9% | 63.9% | 83.3% | 100.0% | 63.9% | 13.9% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中44.4%（無作為10.5%、差+33.9）／P2 平均1.0頭 的中22.2%（無作為10.5%、差+11.7）／P3 平均1.0頭 的中5.6%（無作為10.5%、差-5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.9%（無作為31.6%、差+32.3）／P2 平均6.0頭 的中83.3%（無作為63.1%、差+20.2）／P3 平均9.78頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.33/40（選択性補正込み）・能力順位 14.03/20（36R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.02/40（選択性補正込み）・能力順位 13.62/20（36R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 19R のうち的中赤字 14R／損益分岐の倍率 平均 7.4倍／同じ点数を無作為に選んだ場合の期待PFS 34.3%（同じ36Rの実績 80.2%）／券種別 EXACTA 13点 PFS 152.3%／TRIFECTA 8点 PFS 0.0%／TRIO 182点 PFS 74.3%（返還 300円・1R、返還後の有効投資 17,900円で PFS 75.6%）／WIDE 60点 PFS 84.3%／WIN 5点 PFS 184.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 162.9% 的中赤字 3/7／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 18R PFS 25.1% 的中赤字 10/11／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 34R：実績 82.2% − ミラー 62.0% = Δ 20.1pt（95%区間 -46.0〜118.2、最高1R除き -20.7pt）／市場ミラー対象外 2/36R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（36R）／組だけ的中（三連単は外れ）2R・着順まで的中 5R／的中 20R のうち的中赤字 17R／損益分岐の倍率 平均 29.6倍／同じ点数を無作為に選んだ場合の期待PFS 28.6%（同じ36Rの実績 34.8%）／券種別 EXACTA 432点 PFS 64.3%（返還 500円・1R、返還後の有効投資 42,700円で PFS 65.1%）／TRIFECTA 648点 PFS 15.1%（返還 1,000円・1R、返還後の有効投資 63,800円で PFS 15.3%）／荒れ度（発走前・1番人気オッズ）MID 15R PFS 20.9% 的中赤字 7/7／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 18R PFS 47.2% 的中赤字 8/11／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 34R：実績 33.9% − ミラー 62.6% = Δ -28.7pt（95%区間 -74.7〜8.8、最高1R除き -35.3pt）／市場ミラー対象外 2/36R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 12／予算で削除 0／予想で除外 31／未生成・券種なし 65／役割馬の行き先 {'PURCHASED': 108}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 25／予算で削除 17／予想で除外 30／未生成・券種なし 36／役割馬の行き先 {'BUDGET_COMPRESSED': 136, 'PURCHASED': 216}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 20R、2着が P2 役割 5R）：STATIC 5/16（平均2.75位）／STYLE_COND 5/16（平均2.94位） 救済1・喪失1／MARKET_COND 6/15（平均2.2位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 13R、2着が P2 役割 21R）：STATIC 22/23（平均2.83位）／STYLE_COND 21/23（平均2.78位） 救済0・喪失1／MARKET_COND 20/21（平均1.95位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 17 | 32,610 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 37,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 36 | 79,110 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
