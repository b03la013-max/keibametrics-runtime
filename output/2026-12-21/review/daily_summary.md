# 地方版 2026-12-21 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 47／PAPER PFS 37.2%／正式推薦 PFS 40.7%
- 第一失敗：{'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 21, 'PREDICTION_ROLE_P2': 7, 'NONE': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 12 | 12.8 | 13.2 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| NGY | 12 | 35.4 | 2.9 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |
| SAG | 11 | 43.8 | 107.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 2} |
| URW | 12 | 56.3 | 44.9 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 48／正式試行 48・発走前送信 48（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 48／Signed FINAL 48／KRS5000 48／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 37.2%／正式推薦 40.7%／実購入なし
5. Learning：RESULT署名検証 47／学習状態保存 47／前Raceの学習状態を結合した正式Race 48（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 47 | 29.8% | 61.7% | 29.8% | 23.4% | 4.3% | 2.1% | 19.1% | 1.49 |
| 正式推薦 | 47 | 31.9% | 55.3% | 55.3% | 74.5% | 100.0% | 57.4% | 27.7% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.8%（無作為9.6%、差+20.2）／P2 平均1.0頭 的中23.4%（無作為9.6%、差+13.8）／P3 平均1.0頭 的中4.3%（無作為9.6%、差-5.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.3%（無作為28.8%、差+26.5）／P2 平均6.0頭 的中74.5%（無作為57.7%、差+16.8）／P3 平均10.6頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.94/40（選択性補正込み）・能力順位 13.61/20（47R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.54/40（選択性補正込み）・能力順位 13.54/20（47R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 16R のうち的中赤字 11R／損益分岐の倍率 平均 7.4倍／同じ点数を無作為に選んだ場合の期待PFS 49.6%（同じ47Rの実績 36.7%）／券種別 EXACTA 12点 PFS 20.0%／TRIFECTA 16点 PFS 95.0%／TRIO 237点 PFS 29.2%（返還 300円・1R、返還後の有効投資 23,400円で PFS 29.6%）／WIDE 84点 PFS 50.5%（返還 100円・1R、返還後の有効投資 8,300円で PFS 51.1%）／WIN 3点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 29.3% 的中赤字 4/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 24R PFS 45.7% 的中赤字 6/9／UNKNOWN 1R PFS 15.7% 的中赤字 1/1／市場ミラーとの差 46R：実績 37.2% − ミラー 34.1% = Δ 3.0pt（95%区間 -15.4〜23.7、最高1R除き 3.2pt）／市場ミラー対象外 1/47R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）47R：PARTIAL 45R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 47R、NO_PRE_RACE_ODDS_WIDE 42R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（47R）／組だけ的中（三連単は外れ）12R・着順まで的中 13R／的中 20R のうち的中赤字 17R／損益分岐の倍率 平均 59.1倍／同じ点数を無作為に選んだ場合の期待PFS 45.4%（同じ47Rの実績 40.1%）／券種別 EXACTA 738点 PFS 40.8%（返還 700円・1R、返還後の有効投資 73,100円で PFS 41.2%）／TRIFECTA 2082点 PFS 39.9%（返還 3,400円・1R、返還後の有効投資 204,800円で PFS 40.6%）／荒れ度（発走前・1番人気オッズ）MID 21R PFS 19.4% 的中赤字 3/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 24R PFS 63.0% 的中赤字 13/15／UNKNOWN 1R PFS 9.5% 的中赤字 1/1／市場ミラーとの差 46R：実績 40.8% − ミラー 51.1% = Δ -10.3pt（95%区間 -59.5〜42.5、最高1R除き -28.6pt）／市場ミラー対象外 1/47R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）47R：PARTIAL 44R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 47R、NO_PRE_RACE_ODDS_TRIFECTA 47R）
- PAPER 実着順の組の行き先（B1・証拠のみ、47R×3券種）：購入 11／予算で削除 0／予想で除外 43／未生成・券種なし 87／役割馬の行き先 {'PURCHASED': 141}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、47R×3券種）：購入 33／予算で削除 7／予想で除外 55／未生成・券種なし 46／役割馬の行き先 {'PURCHASED': 355, 'BUDGET_COMPRESSED': 143}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 33R、2着が P2 役割 2R）：STATIC 2/14（平均5.29位）／STYLE_COND 0/14（平均5.14位） 救済0・喪失2／MARKET_COND 6/13（平均3.0位） 救済5・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 26R／W外 21R、2着が P2 役割 19R）：STATIC 20/26（平均3.92位）／STYLE_COND 19/26（平均4.0位） 救済0・喪失1／MARKET_COND 20/25（平均2.96位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 21 | 125,370 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 17 | 58,890 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 47 | 220,890 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 8,790 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
