# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 40／PAPER PFS 79.3%／正式推薦 PFS 35.2%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 2, 'TICKET_SELECTION': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 5 | 10.5 | 41.1 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 2} |
| KSM | 11 | 24.8 | 18.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 12 | 154.0 | 41.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 90.5 | 41.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 1, 'TICKET_SELECTION': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 42／正式試行 42・発走前送信 42（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 42／Signed FINAL 42／KRS5000 42／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 79.3%／正式推薦 35.2%／実購入なし
5. Learning：RESULT署名検証 40／学習状態保存 40／前Raceの学習状態を結合した正式Race 42（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 40 | 42.5% | 57.5% | 42.5% | 20.0% | 10.0% | 10.0% | 30.0% | 1.5 |
| 正式推薦 | 40 | 32.5% | 65.0% | 65.0% | 82.5% | 100.0% | 65.0% | 15.0% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.5%（無作為10.3%、差+32.2）／P2 平均1.0頭 的中20.0%（無作為10.3%、差+9.7）／P3 平均1.0頭 的中10.0%（無作為10.3%、差-0.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.0%（無作為31.0%、差+34.0）／P2 平均6.0頭 的中82.5%（無作為61.9%、差+20.6）／P3 平均9.97頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.38/40（選択性補正込み）・能力順位 14.22/20（40R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.44/40（選択性補正込み）・能力順位 13.85/20（40R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）12R・着順まで的中 0R／的中 21R のうち的中赤字 15R／損益分岐の倍率 平均 7.4倍／同じ点数を無作為に選んだ場合の期待PFS 35.8%（同じ40Rの実績 78.5%）／券種別 EXACTA 17点 PFS 116.5%／TRIFECTA 8点 PFS 0.0%／TRIO 202点 PFS 75.8%（返還 300円・1R、返還後の有効投資 19,900円で PFS 77.0%）／WIDE 64点 PFS 80.9%／WIN 7点 PFS 131.4%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 148.8% 的中赤字 4/9／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 19R PFS 23.9% 的中赤字 10/11／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 38R：実績 80.2% − ミラー 62.2% = Δ 18.0pt（95%区間 -42.4〜106.2、最高1R除き -18.4pt）／市場ミラー対象外 2/40R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）1R：PARTIAL 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_TRIO 1R、NO_PRE_RACE_ODDS_WIDE 1R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（40R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 22R のうち的中赤字 18R／損益分岐の倍率 平均 29.6倍／同じ点数を無作為に選んだ場合の期待PFS 36.8%（同じ40Rの実績 34.8%）／券種別 EXACTA 480点 PFS 62.5%（返還 500円・1R、返還後の有効投資 47,500円で PFS 63.1%）／TRIFECTA 720点 PFS 16.3%（返還 1,000円・1R、返還後の有効投資 71,000円で PFS 16.6%）／荒れ度（発走前・1番人気オッズ）MID 18R PFS 25.2% 的中赤字 8/9／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 19R PFS 44.7% 的中赤字 8/11／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 38R：実績 34.0% − ミラー 61.2% = Δ -27.2pt（95%区間 -73.1〜7.1、最高1R除き -33.0pt）／市場ミラー対象外 2/40R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）1R：PARTIAL 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIFECTA 1R）
- PAPER 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 14／予算で削除 0／予想で除外 35／未生成・券種なし 71／役割馬の行き先 {'PURCHASED': 120}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 28／予算で削除 21／予想で除外 32／未生成・券種なし 39／役割馬の行き先 {'BUDGET_COMPRESSED': 159, 'PURCHASED': 240}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 23R、2着が P2 役割 5R）：STATIC 5/17（平均2.76位）／STYLE_COND 5/17（平均2.88位） 救済1・喪失1／MARKET_COND 6/16（平均2.25位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 26R／W外 14R、2着が P2 役割 24R）：STATIC 25/26（平均2.81位）／STYLE_COND 24/26（平均2.77位） 救済0・喪失1／MARKET_COND 23/24（平均1.96位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 18 | 34,530 | RECURRING |
| P1:ROLE_W_MISS | P1 | 14 | 40,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 40 | 87,030 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
