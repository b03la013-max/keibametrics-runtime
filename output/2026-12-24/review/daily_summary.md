# 地方版 2026-12-24 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 39／PAPER PFS 51.4%／正式推薦 PFS 66.9%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 13, 'NONE': 7, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 6}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| NGY | 8 | 105.7 | 119.1 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| OHI | 7 | 38.4 | 106.0 | {'PREDICTION_ROLE_W': 2, 'NONE': 3, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 12 | 53.6 | 46.9 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| URW | 12 | 23.2 | 28.1 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 43／正式試行 43・発走前送信 43（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 43／Signed FINAL 43／KRS5000 43／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 51.4%／正式推薦 66.9%／実購入なし
5. Learning：RESULT署名検証 39／学習状態保存 39／前Raceの学習状態を結合した正式Race 43（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 39 | 28.2% | 64.1% | 28.2% | 20.5% | 15.4% | 5.1% | 38.5% | 1.72 |
| 正式推薦 | 39 | 30.8% | 69.2% | 69.2% | 79.5% | 100.0% | 69.2% | 23.1% | 1.85 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.2%（無作為9.8%、差+18.4）／P2 平均1.0頭 的中20.5%（無作為9.8%、差+10.7）／P3 平均1.0頭 的中15.4%（無作為9.8%、差+5.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中69.2%（無作為29.3%、差+39.9）／P2 平均6.0頭 的中79.5%（無作為58.6%、差+20.8）／P3 平均10.62頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.26/40（選択性補正込み）・能力順位 14.85/20（39R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.17/40（選択性補正込み）・能力順位 14.72/20（39R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）15R・着順まで的中 0R／的中 20R のうち的中赤字 13R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 26.6%（同じ39Rの実績 49.7%）／券種別 EXACTA 7点 PFS 0.0%（返還 100円・1R、返還後の有効投資 600円で PFS 0.0%）／TRIFECTA 8点 PFS 0.0%／TRIO 207点 PFS 51.9%（返還 700円・2R、返還後の有効投資 20,000円で PFS 53.7%）／WIDE 72点 PFS 53.2%（返還 200円・1R、返還後の有効投資 7,000円で PFS 54.7%）／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 59.9% 的中赤字 6/8／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 58.5% 的中赤字 7/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 38R：実績 50.9% − ミラー 57.4% = Δ -6.5pt（95%区間 -50.0〜38.2、最高1R除き -22.6pt）／市場ミラー対象外 1/39R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）39R：PARTIAL 38R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 39R、NO_PRE_RACE_ODDS_WIDE 36R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 8,200円（7.0%）／保護層の資金比率 0.0（39R）／組だけ的中（三連単は外れ）3R・着順まで的中 9R／的中 20R のうち的中赤字 13R／損益分岐の倍率 平均 29.7倍／同じ点数を無作為に選んだ場合の期待PFS 26.5%（同じ39Rの実績 66.2%）／券種別 EXACTA 477点 PFS 74.8%（返還 400円・2R、返還後の有効投資 47,300円で PFS 75.5%）／TRIFECTA 651点 PFS 62.1%（返還 800円・1R、返還後の有効投資 64,300円で PFS 62.8%）／TRIO 42点 PFS 33.6%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 70.5% 的中赤字 3/6／OPEN 5R PFS 33.0% 的中赤字 3/3／SOLID 14R PFS 73.7% 的中赤字 6/10／UNKNOWN 1R PFS 61.7% 的中赤字 1/1／市場ミラーとの差 38R：実績 66.4% − ミラー 48.4% = Δ 18.0pt（95%区間 -25.8〜71.1、最高1R除き -2.2pt）／市場ミラー対象外 1/39R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）39R：PARTIAL 33R・UNKNOWN 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 39R、NO_PRE_RACE_ODDS_TRIFECTA 39R、NO_PRE_RACE_ODDS_TRIO 7R）
- PAPER 実着順の組の行き先（B1・証拠のみ、39R×3券種）：購入 15／予算で削除 0／予想で除外 28／未生成・券種なし 74／役割馬の行き先 {'PURCHASED': 117}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、39R×3券種）：購入 31／予算で削除 15／予想で除外 36／未生成・券種なし 35／役割馬の行き先 {'BUDGET_COMPRESSED': 180, 'PURCHASED': 234}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 28R、2着が P2 役割 3R）：STATIC 3/11（平均3.91位）／STYLE_COND 1/11（平均4.0位） 救済0・喪失2／MARKET_COND 2/11（平均3.36位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 27R／W外 12R、2着が P2 役割 21R）：STATIC 23/27（平均3.3位）／STYLE_COND 23/27（平均3.26位） 救済0・喪失0／MARKET_COND 24/26（平均2.5位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 23,940 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 34,900 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 17,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 39 | 79,740 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
