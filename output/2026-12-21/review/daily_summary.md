# 地方版 2026-12-21 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 48／PAPER PFS 36.4%／正式推薦 PFS 39.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 22, 'PREDICTION_ROLE_P2': 7, 'NONE': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 12 | 12.8 | 13.2 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| NGY | 12 | 35.4 | 2.9 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |
| SAG | 12 | 40.9 | 98.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 3} |
| URW | 12 | 56.3 | 44.9 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 48／正式試行 48・発走前送信 48（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 48／Signed FINAL 48／KRS5000 48／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 36.4%／正式推薦 39.9%／実購入なし
5. Learning：RESULT署名検証 48／学習状態保存 48／前Raceの学習状態を結合した正式Race 48（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 48 | 29.2% | 62.5% | 29.2% | 22.9% | 4.2% | 2.1% | 18.8% | 1.5 |
| 正式推薦 | 48 | 31.2% | 54.2% | 54.2% | 75.0% | 100.0% | 56.2% | 27.1% | 1.42 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.2%（無作為9.6%、差+19.6）／P2 平均1.0頭 的中22.9%（無作為9.6%、差+13.4）／P3 平均1.0頭 的中4.2%（無作為9.6%、差-5.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中54.2%（無作為28.7%、差+25.5）／P2 平均6.0頭 的中75.0%（無作為57.3%、差+17.7）／P3 平均10.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.85/40（選択性補正込み）・能力順位 13.68/20（48R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.58/40（選択性補正込み）・能力順位 13.57/20（48R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 16R のうち的中赤字 11R／損益分岐の倍率 平均 7.4倍／同じ点数を無作為に選んだ場合の期待PFS 49.2%（同じ48Rの実績 36.0%）／券種別 EXACTA 12点 PFS 20.0%／TRIFECTA 16点 PFS 95.0%／TRIO 242点 PFS 28.6%（返還 300円・1R、返還後の有効投資 23,900円で PFS 29.0%）／WIDE 86点 PFS 49.3%（返還 100円・1R、返還後の有効投資 8,500円で PFS 49.9%）／WIN 3点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 29.3% 的中赤字 4/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 25R PFS 44.1% 的中赤字 6/9／UNKNOWN 1R PFS 15.7% 的中赤字 1/1／市場ミラーとの差 47R：実績 36.4% − ミラー 33.5% = Δ 3.0pt（95%区間 -13.7〜23.6、最高1R除き 3.1pt）／市場ミラー対象外 1/48R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）48R：PARTIAL 46R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 48R、NO_PRE_RACE_ODDS_WIDE 43R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（48R）／組だけ的中（三連単は外れ）12R・着順まで的中 13R／的中 20R のうち的中赤字 17R／損益分岐の倍率 平均 59.1倍／同じ点数を無作為に選んだ場合の期待PFS 44.6%（同じ48Rの実績 39.3%）／券種別 EXACTA 753点 PFS 40.0%（返還 700円・1R、返還後の有効投資 74,600円で PFS 40.4%）／TRIFECTA 2127点 PFS 39.0%（返還 3,400円・1R、返還後の有効投資 209,300円で PFS 39.7%）／荒れ度（発走前・1番人気オッズ）MID 21R PFS 19.4% 的中赤字 3/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 25R PFS 60.4% 的中赤字 13/15／UNKNOWN 1R PFS 9.5% 的中赤字 1/1／市場ミラーとの差 47R：実績 39.9% − ミラー 56.9% = Δ -16.9pt（95%区間 -66.0〜36.0、最高1R除き -35.0pt）／市場ミラー対象外 1/48R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）48R：PARTIAL 45R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 48R、NO_PRE_RACE_ODDS_TRIFECTA 48R）
- PAPER 実着順の組の行き先（B1・証拠のみ、48R×3券種）：購入 11／予算で削除 0／予想で除外 44／未生成・券種なし 89／役割馬の行き先 {'PURCHASED': 144}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、48R×3券種）：購入 33／予算で削除 7／予想で除外 57／未生成・券種なし 47／役割馬の行き先 {'PURCHASED': 363, 'BUDGET_COMPRESSED': 149}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 34R、2着が P2 役割 2R）：STATIC 2/14（平均5.29位）／STYLE_COND 0/14（平均5.14位） 救済0・喪失2／MARKET_COND 6/13（平均3.0位） 救済5・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 26R／W外 22R、2着が P2 役割 19R）：STATIC 20/26（平均3.92位）／STYLE_COND 19/26（平均4.0位） 救済0・喪失1／MARKET_COND 20/25（平均2.96位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 22 | 131,370 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 17 | 58,890 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 48 | 226,890 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 8,790 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
