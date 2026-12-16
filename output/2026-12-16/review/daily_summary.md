# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 34／PAPER PFS 85.2%／正式推薦 PFS 37.4%
- 第一失敗：{'NONE': 3, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 2, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 3 | 18.2 | 68.6 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| KSM | 10 | 22.7 | 19.9 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 10 | 159.7 | 36.2 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 11 | 99.7 | 45.1 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 40／正式試行 40・発走前送信 40（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 40／Signed FINAL 40／KRS5000 40／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 85.2%／正式推薦 37.4%／実購入なし
5. Learning：RESULT署名検証 35／学習状態保存 35／前Raceの学習状態を結合した正式Race 40（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 34 | 44.1% | 58.8% | 44.1% | 23.5% | 5.9% | 8.8% | 29.4% | 1.5 |
| 正式推薦 | 34 | 35.3% | 67.6% | 67.6% | 82.4% | 100.0% | 67.6% | 14.7% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中44.1%（無作為10.6%、差+33.5）／P2 平均1.0頭 的中23.5%（無作為10.6%、差+12.9）／P3 平均1.0頭 的中5.9%（無作為10.6%、差-4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.6%（無作為31.8%、差+35.9）／P2 平均6.0頭 的中82.4%（無作為63.5%、差+18.8）／P3 平均9.71頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.53/40（選択性補正込み）・能力順位 14.01/20（34R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.28/40（選択性補正込み）・能力順位 13.67/20（34R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 18R のうち的中赤字 13R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 34.0%（同じ34Rの実績 84.2%）／券種別 EXACTA 11点 PFS 180.0%／TRIFECTA 8点 PFS 0.0%／TRIO 170点 PFS 79.6%（返還 300円・1R、返還後の有効投資 16,700円で PFS 81.0%）／WIDE 58点 PFS 87.2%／WIN 4点 PFS 140.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 172.4% 的中赤字 2/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 17R PFS 26.9% 的中赤字 10/11／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 32R：実績 86.5% − ミラー 64.5% = Δ 22.1pt（95%区間 -49.3〜127.5、最高1R除き -21.7pt）／市場ミラー対象外 2/34R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（34R）／組だけ的中（三連単は外れ）2R・着順まで的中 5R／的中 20R のうち的中赤字 17R／損益分岐の倍率 平均 29.6倍／同じ点数を無作為に選んだ場合の期待PFS 28.2%（同じ34Rの実績 36.8%）／券種別 EXACTA 408点 PFS 68.1%（返還 500円・1R、返還後の有効投資 40,300円で PFS 69.0%）／TRIFECTA 612点 PFS 16.0%（返還 1,000円・1R、返還後の有効投資 60,200円で PFS 16.2%）／荒れ度（発走前・1番人気オッズ）MID 14R PFS 22.4% 的中赤字 7/7／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 17R PFS 49.9% 的中赤字 8/11／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 32R：実績 36.0% − ミラー 65.2% = Δ -29.2pt（95%区間 -79.1〜11.8、最高1R除き -36.2pt）／市場ミラー対象外 2/34R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、34R×3券種）：購入 12／予算で削除 0／予想で除外 28／未生成・券種なし 62／役割馬の行き先 {'PURCHASED': 102}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、34R×3券種）：購入 25／予算で削除 17／予想で除外 26／未生成・券種なし 34／役割馬の行き先 {'BUDGET_COMPRESSED': 126, 'PURCHASED': 204}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 19R、2着が P2 役割 5R）：STATIC 5/15（平均2.6位）／STYLE_COND 5/15（平均2.73位） 救済1・喪失1／MARKET_COND 6/14（平均1.86位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 11R、2着が P2 役割 21R）：STATIC 22/23（平均2.83位）／STYLE_COND 21/23（平均2.78位） 救済0・喪失1／MARKET_COND 20/21（平均1.95位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 17 | 32,610 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 31,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 34 | 73,110 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
