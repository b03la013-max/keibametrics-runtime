# 地方版 2026-12-21 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 41／PAPER PFS 39.3%／正式推薦 PFS 46.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 17, 'PREDICTION_ROLE_P2': 7, 'NONE': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 12 | 12.8 | 13.2 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| NGY | 9 | 47.1 | 3.9 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |
| SAG | 8 | 44.2 | 145.2 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 1} |
| URW | 12 | 56.3 | 44.9 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 45／正式試行 45・発走前送信 45（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 45／Signed FINAL 45／KRS5000 45／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 39.3%／正式推薦 46.2%／実購入なし
5. Learning：RESULT署名検証 41／学習状態保存 41／前Raceの学習状態を結合した正式Race 45（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 41 | 29.3% | 58.5% | 29.3% | 26.8% | 4.9% | 2.4% | 19.5% | 1.51 |
| 正式推薦 | 41 | 34.1% | 58.5% | 58.5% | 75.6% | 100.0% | 61.0% | 29.3% | 1.44 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.3%（無作為9.5%、差+19.7）／P2 平均1.0頭 的中26.8%（無作為9.5%、差+17.3）／P3 平均1.0頭 的中4.9%（無作為9.5%、差-4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.5%（無作為28.6%、差+29.9）／P2 平均6.0頭 的中75.6%（無作為57.2%、差+18.4）／P3 平均10.66頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.02/40（選択性補正込み）・能力順位 13.57/20（41R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.89/40（選択性補正込み）・能力順位 13.54/20（41R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 1R／的中 13R のうち的中赤字 8R／損益分岐の倍率 平均 7.5倍／同じ点数を無作為に選んだ場合の期待PFS 52.5%（同じ41Rの実績 38.8%）／券種別 EXACTA 12点 PFS 20.0%／TRIFECTA 16点 PFS 95.0%／TRIO 207点 PFS 32.4%（返還 300円・1R、返還後の有効投資 20,400円で PFS 32.8%）／WIDE 72点 PFS 49.7%（返還 100円・1R、返還後の有効投資 7,100円で PFS 50.4%）／WIN 3点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 29.3% 的中赤字 4/6／SOLID 19R PFS 50.5% 的中赤字 3/6／UNKNOWN 1R PFS 15.7% 的中赤字 1/1／市場ミラーとの差 40R：実績 39.4% − ミラー 35.5% = Δ 3.9pt（95%区間 -16.0〜25.6、最高1R除き 4.1pt）／市場ミラー対象外 1/41R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）41R：PARTIAL 39R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 41R、NO_PRE_RACE_ODDS_WIDE 36R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（41R）／組だけ的中（三連単は外れ）11R・着順まで的中 12R／的中 18R のうち的中赤字 15R／損益分岐の倍率 平均 59.0倍／同じ点数を無作為に選んだ場合の期待PFS 49.2%（同じ41Rの実績 45.4%）／券種別 EXACTA 643点 PFS 45.7%（返還 700円・1R、返還後の有効投資 63,600円で PFS 46.2%）／TRIFECTA 1817点 PFS 45.3%（返還 3,400円・1R、返還後の有効投資 178,300円で PFS 46.2%）／荒れ度（発走前・1番人気オッズ）MID 21R PFS 19.4% 的中赤字 3/4／SOLID 19R PFS 78.9% 的中赤字 11/13／UNKNOWN 1R PFS 9.5% 的中赤字 1/1／市場ミラーとの差 40R：実績 46.3% − ミラー 56.1% = Δ -9.7pt（95%区間 -66.8〜48.9、最高1R除き -30.8pt）／市場ミラー対象外 1/41R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）41R：PARTIAL 38R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 41R、NO_PRE_RACE_ODDS_TRIFECTA 41R）
- PAPER 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 10／予算で削除 0／予想で除外 38／未生成・券種なし 75／役割馬の行き先 {'PURCHASED': 123}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 30／予算で削除 6／予想で除外 47／未生成・券種なし 40／役割馬の行き先 {'PURCHASED': 308, 'BUDGET_COMPRESSED': 129}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 29R、2着が P2 役割 2R）：STATIC 2/12（平均5.17位）／STYLE_COND 0/12（平均5.08位） 救済0・喪失2／MARKET_COND 4/11（平均3.36位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 24R／W外 17R、2着が P2 役割 17R）：STATIC 18/24（平均4.08位）／STYLE_COND 17/24（平均4.17位） 救済0・喪失1／MARKET_COND 18/23（平均3.13位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 17 | 101,370 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 15 | 48,250 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 41 | 186,250 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 8,790 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
