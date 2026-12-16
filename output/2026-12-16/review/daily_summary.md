# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 42／PAPER PFS 93.3%／正式推薦 PFS 39.2%
- 第一失敗：{'NONE': 5, 'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 3, 'TICKET_SELECTION': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 7 | 109.3 | 62.9 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1} |
| KSM | 11 | 24.8 | 18.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 12 | 154.0 | 41.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 90.5 | 41.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 1, 'TICKET_SELECTION': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 44／正式試行 44・発走前送信 44（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 44／Signed FINAL 44／KRS5000 44／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 93.3%／正式推薦 39.2%／実購入なし
5. Learning：RESULT署名検証 42／学習状態保存 42／前Raceの学習状態を結合した正式Race 44（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 42 | 42.9% | 59.5% | 42.9% | 19.0% | 9.5% | 11.9% | 31.0% | 1.5 |
| 正式推薦 | 42 | 33.3% | 66.7% | 66.7% | 81.0% | 100.0% | 66.7% | 14.3% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.9%（無作為10.2%、差+32.7）／P2 平均1.0頭 的中19.0%（無作為10.2%、差+8.8）／P3 平均1.0頭 的中9.5%（無作為10.2%、差-0.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為30.6%、差+36.1）／P2 平均6.0頭 的中81.0%（無作為61.2%、差+19.8）／P3 平均10.12頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.4/40（選択性補正込み）・能力順位 14.37/20（42R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.7/40（選択性補正込み）・能力順位 13.93/20（42R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）13R・着順まで的中 0R／的中 22R のうち的中赤字 15R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 34.6%（同じ42Rの実績 92.4%）／券種別 EXACTA 20点 PFS 99.0%／TRIFECTA 16点 PFS 0.0%／TRIO 212点 PFS 97.5%（返還 300円・1R、返還後の有効投資 20,900円で PFS 98.9%）／WIDE 66点 PFS 92.4%／WIN 7点 PFS 131.4%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 148.8% 的中赤字 4/9／OPEN 2R PFS 447.9% 的中赤字 0/1／SOLID 20R PFS 21.5% 的中赤字 10/11／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 40R：実績 94.6% − ミラー 85.0% = Δ 9.7pt（95%区間 -82.4〜113.0、最高1R除き -24.2pt）／市場ミラー対象外 2/42R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）3R：PARTIAL 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 3R、NO_PRE_RACE_ODDS_WIDE 2R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（42R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 23R のうち的中赤字 18R／損益分岐の倍率 平均 29.6倍／同じ点数を無作為に選んだ場合の期待PFS 36.2%（同じ42Rの実績 38.7%）／券種別 EXACTA 504点 PFS 73.5%（返還 500円・1R、返還後の有効投資 49,900円で PFS 74.2%）／TRIFECTA 756点 PFS 15.6%（返還 1,000円・1R、返還後の有効投資 74,600円で PFS 15.8%）／荒れ度（発走前・1番人気オッズ）MID 18R PFS 25.2% 的中赤字 8/9／OPEN 2R PFS 117.3% 的中赤字 0/1／SOLID 20R PFS 42.5% 的中赤字 8/11／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 40R：実績 38.1% − ミラー 73.6% = Δ -35.4pt（95%区間 -90.0〜9.6、最高1R除き -41.2pt）／市場ミラー対象外 2/42R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）3R：PARTIAL 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 3R）
- PAPER 実着順の組の行き先（B1・証拠のみ、42R×3券種）：購入 15／予算で削除 0／予想で除外 38／未生成・券種なし 73／役割馬の行き先 {'PURCHASED': 126}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、42R×3券種）：購入 29／予算で削除 23／予想で除外 34／未生成・券種なし 40／役割馬の行き先 {'BUDGET_COMPRESSED': 173, 'PURCHASED': 252}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 24R、2着が P2 役割 5R）：STATIC 5/18（平均2.83位）／STYLE_COND 5/18（平均2.89位） 救済1・喪失1／MARKET_COND 6/17（平均2.29位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 28R／W外 14R、2着が P2 役割 25R）：STATIC 26/28（平均2.96位）／STYLE_COND 25/28（平均2.93位） 救済0・喪失1／MARKET_COND 25/26（平均2.0位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 18 | 34,530 | RECURRING |
| P1:ROLE_W_MISS | P1 | 14 | 40,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 42 | 90,030 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
