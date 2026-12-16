# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 46／PAPER PFS 201.4%／正式推薦 PFS 37.4%
- 第一失敗：{'NONE': 5, 'CAPITAL_EFFICIENCY': 20, 'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 3, 'TICKET_SELECTION': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 11 | 510.6 | 47.0 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| KSM | 11 | 24.8 | 18.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 12 | 154.0 | 41.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 90.5 | 41.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 1, 'TICKET_SELECTION': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 201.4%／正式推薦 37.4%／実購入なし
5. Learning：RESULT署名検証 46／学習状態保存 46／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 46 | 39.1% | 60.9% | 39.1% | 17.4% | 8.7% | 10.9% | 30.4% | 1.5 |
| 正式推薦 | 46 | 32.6% | 67.4% | 67.4% | 82.6% | 100.0% | 67.4% | 13.0% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中39.1%（無作為10.1%、差+29.0）／P2 平均1.0頭 的中17.4%（無作為10.1%、差+7.3）／P3 平均1.0頭 的中8.7%（無作為10.1%、差-1.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.4%（無作為30.3%、差+37.1）／P2 平均6.0頭 的中82.6%（無作為60.6%、差+22.0）／P3 平均10.22頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.04/40（選択性補正込み）・能力順位 14.43/20（46R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.84/40（選択性補正込み）・能力順位 13.9/20（46R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）14R・着順まで的中 0R／的中 24R のうち的中赤字 15R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 40.8%（同じ46Rの実績 199.7%）／券種別 EXACTA 20点 PFS 99.0%／TRIFECTA 16点 PFS 0.0%／TRIO 236点 PFS 209.7%（返還 300円・1R、返還後の有効投資 23,300円で PFS 212.4%）／WIDE 74点 PFS 244.6%／WIN 7点 PFS 131.4%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 358.3% 的中赤字 4/10／OPEN 3R PFS 298.6% 的中赤字 0/1／SOLID 22R PFS 78.4% 的中赤字 10/12／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 44R：実績 206.1% − ミラー 76.9% = Δ 129.2pt（95%区間 -37.0〜348.0、最高1R除き 40.4pt）／市場ミラー対象外 2/46R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 7R、NO_PRE_RACE_ODDS_WIDE 6R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（46R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 25R のうち的中赤字 20R／損益分岐の倍率 平均 29.7倍／同じ点数を無作為に選んだ場合の期待PFS 38.6%（同じ46Rの実績 37.0%）／券種別 EXACTA 552点 PFS 71.2%（返還 500円・1R、返還後の有効投資 54,700円で PFS 71.9%）／TRIFECTA 828点 PFS 14.2%（返還 1,000円・1R、返還後の有効投資 81,800円で PFS 14.4%）／荒れ度（発走前・1番人気オッズ）MID 19R PFS 23.9% 的中赤字 8/9／OPEN 3R PFS 78.2% 的中赤字 0/1／SOLID 22R PFS 42.1% 的中赤字 10/13／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 44R：実績 36.4% − ミラー 68.6% = Δ -32.2pt（95%区間 -77.4〜8.6、最高1R除き -37.3pt）／市場ミラー対象外 2/46R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 7R）
- PAPER 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 16／予算で削除 0／予想で除外 41／未生成・券種なし 81／役割馬の行き先 {'PURCHASED': 138}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 31／予算で削除 27／予想で除外 36／未生成・券種なし 44／役割馬の行き先 {'BUDGET_COMPRESSED': 194, 'PURCHASED': 276}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 28R、2着が P2 役割 5R）：STATIC 5/18（平均2.83位）／STYLE_COND 5/18（平均2.89位） 救済1・喪失1／MARKET_COND 6/17（平均2.29位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 31R／W外 15R、2着が P2 役割 28R）：STATIC 29/31（平均2.9位）／STYLE_COND 28/31（平均2.87位） 救済0・喪失1／MARKET_COND 28/29（平均2.21位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 20 | 38,240 | RECURRING |
| P1:ROLE_W_MISS | P1 | 15 | 43,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 46 | 99,740 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
