# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 45／PAPER PFS 176.3%／正式推薦 PFS 37.0%
- 第一失敗：{'NONE': 5, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 3, 'TICKET_SELECTION': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 10 | 442.0 | 46.0 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| KSM | 11 | 24.8 | 18.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 12 | 154.0 | 41.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 90.5 | 41.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 1, 'TICKET_SELECTION': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 46／正式試行 46・発走前送信 46（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 46／Signed FINAL 46／KRS5000 46／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 176.3%／正式推薦 37.0%／実購入なし
5. Learning：RESULT署名検証 45／学習状態保存 45／前Raceの学習状態を結合した正式Race 46（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 45 | 40.0% | 62.2% | 40.0% | 17.8% | 8.9% | 11.1% | 31.1% | 1.51 |
| 正式推薦 | 45 | 33.3% | 66.7% | 66.7% | 82.2% | 100.0% | 66.7% | 13.3% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為10.2%、差+29.8）／P2 平均1.0頭 的中17.8%（無作為10.2%、差+7.6）／P3 平均1.0頭 的中8.9%（無作為10.2%、差-1.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為30.5%、差+36.1）／P2 平均6.0頭 的中82.2%（無作為61.0%、差+21.2）／P3 平均10.13頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.22/40（選択性補正込み）・能力順位 14.4/20（45R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.71/40（選択性補正込み）・能力順位 13.84/20（45R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）14R・着順まで的中 0R／的中 23R のうち的中赤字 15R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 39.8%（同じ45Rの実績 174.8%）／券種別 EXACTA 20点 PFS 99.0%／TRIFECTA 16点 PFS 0.0%／TRIO 229点 PFS 216.1%（返還 300円・1R、返還後の有効投資 22,600円で PFS 219.0%）／WIDE 72点 PFS 107.5%／WIN 7点 PFS 131.4%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 358.3% 的中赤字 4/10／OPEN 3R PFS 298.6% 的中赤字 0/1／SOLID 21R PFS 20.6% 的中赤字 10/11／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 43R：実績 180.3% − ミラー 79.0% = Δ 101.3pt（95%区間 -57.0〜335.1、最高1R除き 9.3pt）／市場ミラー対象外 2/45R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）6R：PARTIAL 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 6R、NO_PRE_RACE_ODDS_WIDE 5R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（45R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 24R のうち的中赤字 19R／損益分岐の倍率 平均 29.7倍／同じ点数を無作為に選んだ場合の期待PFS 39.0%（同じ45Rの実績 36.6%）／券種別 EXACTA 540点 PFS 69.7%（返還 500円・1R、返還後の有効投資 53,500円で PFS 70.3%）／TRIFECTA 810点 PFS 14.5%（返還 1,000円・1R、返還後の有効投資 80,000円で PFS 14.7%）／荒れ度（発走前・1番人気オッズ）MID 19R PFS 23.9% 的中赤字 8/9／OPEN 3R PFS 78.2% 的中赤字 0/1／SOLID 21R PFS 41.4% 的中赤字 9/12／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 43R：実績 35.9% − ミラー 68.9% = Δ -33.0pt（95%区間 -82.4〜7.1、最高1R除き -38.2pt）／市場ミラー対象外 2/45R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）6R：PARTIAL 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 6R）
- PAPER 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 16／予算で削除 0／予想で除外 40／未生成・券種なし 79／役割馬の行き先 {'PURCHASED': 135}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 30／予算で削除 26／予想で除外 36／未生成・券種なし 43／役割馬の行き先 {'BUDGET_COMPRESSED': 186, 'PURCHASED': 270}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 27R、2着が P2 役割 5R）：STATIC 5/18（平均2.83位）／STYLE_COND 5/18（平均2.89位） 救済1・喪失1／MARKET_COND 6/17（平均2.29位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 30R／W外 15R、2着が P2 役割 27R）：STATIC 28/30（平均2.97位）／STYLE_COND 27/30（平均2.93位） 救済0・喪失1／MARKET_COND 27/28（平均2.14位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 19 | 36,930 | RECURRING |
| P1:ROLE_W_MISS | P1 | 15 | 43,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 45 | 98,430 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
