# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 44／PAPER PFS 180.0%／正式推薦 PFS 37.8%
- 第一失敗：{'NONE': 5, 'CAPITAL_EFFICIENCY': 19, 'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 3, 'TICKET_SELECTION': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 9 | 482.2 | 51.1 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1} |
| KSM | 11 | 24.8 | 18.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 12 | 154.0 | 41.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 90.5 | 41.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 1, 'TICKET_SELECTION': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 45／正式試行 45・発走前送信 45（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 45／Signed FINAL 45／KRS5000 45／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 180.0%／正式推薦 37.8%／実購入なし
5. Learning：RESULT署名検証 44／学習状態保存 44／前Raceの学習状態を結合した正式Race 45（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 44 | 40.9% | 61.4% | 40.9% | 18.2% | 9.1% | 11.4% | 31.8% | 1.52 |
| 正式推薦 | 44 | 34.1% | 65.9% | 65.9% | 81.8% | 100.0% | 65.9% | 13.6% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.9%（無作為10.2%、差+30.8）／P2 平均1.0頭 的中18.2%（無作為10.2%、差+8.0）／P3 平均1.0頭 的中9.1%（無作為10.2%、差-1.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.9%（無作為30.5%、差+35.5）／P2 平均6.0頭 的中81.8%（無作為60.9%、差+20.9）／P3 平均10.16頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.36/40（選択性補正込み）・能力順位 14.41/20（44R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.63/40（選択性補正込み）・能力順位 13.85/20（44R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）14R・着順まで的中 0R／的中 23R のうち的中赤字 15R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 39.1%（同じ44Rの実績 178.4%）／券種別 EXACTA 20点 PFS 99.0%／TRIFECTA 16点 PFS 0.0%／TRIO 224点 PFS 220.9%（返還 300円・1R、返還後の有効投資 22,100円で PFS 223.9%）／WIDE 70点 PFS 110.6%／WIN 7点 PFS 131.4%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 358.3% 的中赤字 4/10／OPEN 2R PFS 447.9% 的中赤字 0/1／SOLID 21R PFS 20.6% 的中赤字 10/11／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 42R：実績 184.2% − ミラー 80.7% = Δ 103.5pt（95%区間 -58.9〜344.1、最高1R除き 9.5pt）／市場ミラー対象外 2/44R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）5R：PARTIAL 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 5R、NO_PRE_RACE_ODDS_WIDE 4R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（44R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 24R のうち的中赤字 19R／損益分岐の倍率 平均 29.7倍／同じ点数を無作為に選んだ場合の期待PFS 38.8%（同じ44Rの実績 37.4%）／券種別 EXACTA 528点 PFS 71.2%（返還 500円・1R、返還後の有効投資 52,300円で PFS 71.9%）／TRIFECTA 792点 PFS 14.9%（返還 1,000円・1R、返還後の有効投資 78,200円で PFS 15.1%）／荒れ度（発走前・1番人気オッズ）MID 19R PFS 23.9% 的中赤字 8/9／OPEN 2R PFS 117.3% 的中赤字 0/1／SOLID 21R PFS 41.4% 的中赤字 9/12／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 42R：実績 36.8% − ミラー 70.5% = Δ -33.8pt（95%区間 -85.5〜8.6、最高1R除き -39.2pt）／市場ミラー対象外 2/44R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）5R：PARTIAL 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 5R）
- PAPER 実着順の組の行き先（B1・証拠のみ、44R×3券種）：購入 16／予算で削除 0／予想で除外 39／未生成・券種なし 77／役割馬の行き先 {'PURCHASED': 132}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、44R×3券種）：購入 30／予算で削除 24／予想で除外 36／未生成・券種なし 42／役割馬の行き先 {'BUDGET_COMPRESSED': 183, 'PURCHASED': 264}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 26R、2着が P2 役割 5R）：STATIC 5/18（平均2.83位）／STYLE_COND 5/18（平均2.89位） 救済1・喪失1／MARKET_COND 6/17（平均2.29位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 29R／W外 15R、2着が P2 役割 26R）：STATIC 27/29（平均2.9位）／STYLE_COND 26/29（平均2.86位） 救済0・喪失1／MARKET_COND 26/27（平均2.04位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 19 | 36,930 | RECURRING |
| P1:ROLE_W_MISS | P1 | 15 | 43,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 44 | 95,430 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
