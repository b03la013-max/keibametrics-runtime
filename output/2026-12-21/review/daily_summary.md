# 地方版 2026-12-21 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 45／PAPER PFS 38.4%／正式推薦 PFS 42.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_W': 20, 'PREDICTION_ROLE_P2': 7, 'NONE': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 12 | 12.8 | 13.2 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| NGY | 11 | 38.6 | 3.2 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |
| SAG | 10 | 46.0 | 117.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 2} |
| URW | 12 | 56.3 | 44.9 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 48／正式試行 48・発走前送信 48（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 48／Signed FINAL 48／KRS5000 48／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 38.4%／正式推薦 42.4%／実購入なし
5. Learning：RESULT署名検証 46／学習状態保存 46／前Raceの学習状態を結合した正式Race 48（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 45 | 31.1% | 62.2% | 31.1% | 24.4% | 4.4% | 2.2% | 20.0% | 1.51 |
| 正式推薦 | 45 | 33.3% | 55.6% | 55.6% | 75.6% | 100.0% | 57.8% | 28.9% | 1.42 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.1%（無作為9.6%、差+21.5）／P2 平均1.0頭 的中24.4%（無作為9.6%、差+14.8）／P3 平均1.0頭 的中4.4%（無作為9.6%、差-5.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.6%（無作為28.9%、差+26.6）／P2 平均6.0頭 的中75.6%（無作為57.9%、差+17.7）／P3 平均10.56頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.2/40（選択性補正込み）・能力順位 13.61/20（45R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.58/40（選択性補正込み）・能力順位 13.53/20（45R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 15R のうち的中赤字 10R／損益分岐の倍率 平均 7.4倍／同じ点数を無作為に選んだ場合の期待PFS 49.4%（同じ45Rの実績 37.9%）／券種別 EXACTA 12点 PFS 20.0%／TRIFECTA 16点 PFS 95.0%／TRIO 227点 PFS 30.5%（返還 300円・1R、返還後の有効投資 22,400円で PFS 30.9%）／WIDE 80点 PFS 51.6%（返還 100円・1R、返還後の有効投資 7,900円で PFS 52.3%）／WIN 3点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 29.3% 的中赤字 4/6／SOLID 23R PFS 46.9% 的中赤字 5/8／UNKNOWN 1R PFS 15.7% 的中赤字 1/1／市場ミラーとの差 44R：実績 38.4% − ミラー 35.3% = Δ 3.1pt（95%区間 -16.2〜23.5、最高1R除き 3.3pt）／市場ミラー対象外 1/45R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）45R：PARTIAL 43R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 45R、NO_PRE_RACE_ODDS_WIDE 40R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（45R）／組だけ的中（三連単は外れ）12R・着順まで的中 13R／的中 19R のうち的中赤字 16R／損益分岐の倍率 平均 59.1倍／同じ点数を無作為に選んだ場合の期待PFS 45.4%（同じ45Rの実績 41.8%）／券種別 EXACTA 706点 PFS 42.1%（返還 700円・1R、返還後の有効投資 69,900円で PFS 42.5%）／TRIFECTA 1994点 PFS 41.6%（返還 3,400円・1R、返還後の有効投資 196,000円で PFS 42.4%）／荒れ度（発走前・1番人気オッズ）MID 21R PFS 19.4% 的中赤字 3/4／SOLID 23R PFS 65.5% 的中赤字 12/14／UNKNOWN 1R PFS 9.5% 的中赤字 1/1／市場ミラーとの差 44R：実績 42.5% − ミラー 52.2% = Δ -9.7pt（95%区間 -61.7〜41.0、最高1R除き -28.9pt）／市場ミラー対象外 1/45R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）45R：PARTIAL 42R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 45R、NO_PRE_RACE_ODDS_TRIFECTA 45R）
- PAPER 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 11／予算で削除 0／予想で除外 41／未生成・券種なし 83／役割馬の行き先 {'PURCHASED': 135}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 32／予算で削除 6／予想で除外 53／未生成・券種なし 44／役割馬の行き先 {'PURCHASED': 338, 'BUDGET_COMPRESSED': 137}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 31R、2着が P2 役割 2R）：STATIC 2/14（平均5.29位）／STYLE_COND 0/14（平均5.14位） 救済0・喪失2／MARKET_COND 6/13（平均3.0位） 救済5・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 25R／W外 20R、2着が P2 役割 18R）：STATIC 19/25（平均4.04位）／STYLE_COND 18/25（平均4.12位） 救済0・喪失1／MARKET_COND 19/24（平均3.04位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 20 | 119,370 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 16 | 53,300 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 45 | 209,300 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 8,790 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
