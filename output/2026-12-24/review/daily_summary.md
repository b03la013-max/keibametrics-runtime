# 地方版 2026-12-24 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 38／PAPER PFS 52.7%／正式推薦 PFS 68.7%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 13, 'NONE': 7, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 6}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| NGY | 8 | 105.7 | 119.1 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| OHI | 6 | 44.8 | 123.7 | {'PREDICTION_ROLE_W': 1, 'NONE': 3, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 12 | 53.6 | 46.9 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| URW | 12 | 23.2 | 28.1 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 42／正式試行 42・発走前送信 42（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 42／Signed FINAL 42／KRS5000 42／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 52.7%／正式推薦 68.7%／実購入なし
5. Learning：RESULT署名検証 39／学習状態保存 39／前Raceの学習状態を結合した正式Race 42（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 38 | 28.9% | 63.2% | 28.9% | 21.1% | 15.8% | 5.3% | 39.5% | 1.74 |
| 正式推薦 | 38 | 31.6% | 71.1% | 71.1% | 81.6% | 100.0% | 71.1% | 23.7% | 1.87 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.9%（無作為9.8%、差+19.1）／P2 平均1.0頭 的中21.1%（無作為9.8%、差+11.2）／P3 平均1.0頭 的中15.8%（無作為9.8%、差+5.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中71.1%（無作為29.5%、差+41.5）／P2 平均6.0頭 的中81.6%（無作為59.1%、差+22.5）／P3 平均10.53頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.58/40（選択性補正込み）・能力順位 14.9/20（38R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.49/40（選択性補正込み）・能力順位 14.79/20（38R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）15R・着順まで的中 0R／的中 20R のうち的中赤字 13R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 23.3%（同じ38Rの実績 50.9%）／券種別 EXACTA 7点 PFS 0.0%（返還 100円・1R、返還後の有効投資 600円で PFS 0.0%）／TRIFECTA 8点 PFS 0.0%／TRIO 202点 PFS 53.2%（返還 700円・2R、返還後の有効投資 19,500円で PFS 55.1%）／WIDE 70点 PFS 54.7%（返還 200円・1R、返還後の有効投資 6,800円で PFS 56.3%）／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 63.2% 的中赤字 6/8／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 58.5% 的中赤字 7/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 37R：実績 52.1% − ミラー 58.8% = Δ -6.7pt（95%区間 -49.8〜39.7、最高1R除き -23.2pt）／市場ミラー対象外 1/38R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）38R：PARTIAL 37R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 38R、NO_PRE_RACE_ODDS_WIDE 35R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 7,000円（6.1%）／保護層の資金比率 0.0（38R）／組だけ的中（三連単は外れ）3R・着順まで的中 9R／的中 20R のうち的中赤字 13R／損益分岐の倍率 平均 29.7倍／同じ点数を無作為に選んだ場合の期待PFS 22.0%（同じ38Rの実績 68.0%）／券種別 EXACTA 465点 PFS 76.8%（返還 400円・2R、返還後の有効投資 46,100円で PFS 77.4%）／TRIFECTA 639点 PFS 63.2%（返還 800円・1R、返還後の有効投資 63,100円で PFS 64.0%）／TRIO 36点 PFS 39.2%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 74.4% 的中赤字 3/6／OPEN 5R PFS 33.0% 的中赤字 3/3／SOLID 14R PFS 73.7% 的中赤字 6/10／UNKNOWN 1R PFS 61.7% 的中赤字 1/1／市場ミラーとの差 37R：実績 68.2% − ミラー 49.7% = Δ 18.5pt（95%区間 -23.7〜71.8、最高1R除き -2.2pt）／市場ミラー対象外 1/38R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）38R：PARTIAL 33R・UNKNOWN 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 38R、NO_PRE_RACE_ODDS_TRIFECTA 38R、NO_PRE_RACE_ODDS_TRIO 6R）
- PAPER 実着順の組の行き先（B1・証拠のみ、38R×3券種）：購入 15／予算で削除 0／予想で除外 27／未生成・券種なし 72／役割馬の行き先 {'PURCHASED': 114}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、38R×3券種）：購入 31／予算で削除 15／予想で除外 34／未生成・券種なし 34／役割馬の行き先 {'BUDGET_COMPRESSED': 172, 'PURCHASED': 228}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 27R、2着が P2 役割 3R）：STATIC 3/11（平均3.91位）／STYLE_COND 1/11（平均4.0位） 救済0・喪失2／MARKET_COND 2/11（平均3.36位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 27R／W外 11R、2着が P2 役割 21R）：STATIC 23/27（平均3.3位）／STYLE_COND 23/27（平均3.26位） 救済0・喪失0／MARKET_COND 24/26（平均2.5位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 23,940 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 31,900 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 17,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 38 | 76,740 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
