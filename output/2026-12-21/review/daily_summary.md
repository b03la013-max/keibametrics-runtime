# 地方版 2026-12-21 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 36／PAPER PFS 26.9%／正式推薦 PFS 51.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 6, 'NONE': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 12 | 12.8 | 13.2 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| NGY | 7 | 21.2 | 5.0 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2} |
| SAG | 6 | 4.9 | 188.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 3} |
| URW | 11 | 62.4 | 49.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 42／正式試行 41・発走前送信 41（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 41／Signed FINAL 41／KRS5000 41／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 26.9%／正式推薦 51.9%／実購入なし
5. Learning：RESULT署名検証 37／学習状態保存 37／前Raceの学習状態を結合した正式Race 41（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 36 | 27.8% | 61.1% | 27.8% | 25.0% | 5.6% | 0.0% | 13.9% | 1.5 |
| 正式推薦 | 36 | 33.3% | 61.1% | 61.1% | 75.0% | 100.0% | 63.9% | 30.6% | 1.44 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.8%（無作為9.5%、差+18.2）／P2 平均1.0頭 的中25.0%（無作為9.5%、差+15.5）／P3 平均1.0頭 的中5.6%（無作為9.5%、差-4.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.1%（無作為28.6%、差+32.5）／P2 平均6.0頭 的中75.0%（無作為57.2%、差+17.8）／P3 平均10.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.75/40（選択性補正込み）・能力順位 13.44/20（36R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.94/40（選択性補正込み）・能力順位 13.46/20（36R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 10R のうち的中赤字 7R／損益分岐の倍率 平均 7.2倍／同じ点数を無作為に選んだ場合の期待PFS 39.4%（同じ36Rの実績 26.5%）／券種別 EXACTA 7点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 182点 PFS 22.7%（返還 300円・1R、返還後の有効投資 17,900円で PFS 23.1%）／WIDE 66点 PFS 43.5%（返還 100円・1R、返還後の有効投資 6,500円で PFS 44.2%）／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 18.0% 的中赤字 4/5／SOLID 16R PFS 37.6% 的中赤字 2/4／UNKNOWN 1R PFS 15.7% 的中赤字 1/1／市場ミラーとの差 35R：実績 26.7% − ミラー 26.0% = Δ 0.7pt（95%区間 -22.3〜26.1、最高1R除き -8.0pt）／市場ミラー対象外 1/36R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）36R：PARTIAL 34R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 36R、NO_PRE_RACE_ODDS_WIDE 33R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（36R）／組だけ的中（三連単は外れ）9R・着順まで的中 11R／的中 17R のうち的中赤字 14R／損益分岐の倍率 平均 58.9倍／同じ点数を無作為に選んだ場合の期待PFS 37.3%（同じ36Rの実績 50.9%）／券種別 EXACTA 566点 PFS 51.5%（返還 700円・1R、返還後の有効投資 55,900円で PFS 52.2%）／TRIFECTA 1594点 PFS 50.7%（返還 3,400円・1R、返還後の有効投資 156,000円で PFS 51.8%）／荒れ度（発走前・1番人気オッズ）MID 19R PFS 21.5% 的中赤字 3/4／SOLID 16R PFS 92.5% 的中赤字 10/12／UNKNOWN 1R PFS 9.5% 的中赤字 1/1／市場ミラーとの差 35R：実績 52.1% − ミラー 61.1% = Δ -9.0pt（95%区間 -74.7〜60.1、最高1R除き -33.2pt）／市場ミラー対象外 1/36R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）36R：PARTIAL 34R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 36R、NO_PRE_RACE_ODDS_TRIFECTA 36R）
- PAPER 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 5／予算で削除 0／予想で除外 35／未生成・券種なし 68／役割馬の行き先 {'PURCHASED': 108}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 28／予算で削除 6／予想で除外 39／未生成・券種なし 35／役割馬の行き先 {'PURCHASED': 271, 'BUDGET_COMPRESSED': 113}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 26R、2着が P2 役割 2R）：STATIC 2/10（平均5.4位）／STYLE_COND 0/10（平均5.3位） 救済0・喪失2／MARKET_COND 3/9（平均3.22位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 14R、2着が P2 役割 16R）：STATIC 17/22（平均4.05位）／STYLE_COND 16/22（平均4.14位） 救済0・喪失1／MARKET_COND 17/21（平均3.05位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 14 | 83,370 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 14 | 44,010 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 36 | 158,010 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 8,790 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
