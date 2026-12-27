# 地方版 2026-12-27 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 24／PAPER PFS 17.7%／正式推薦 PFS 69.3%
- 第一失敗：{'NONE': 4, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 5}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 5 | 51.6 | 160.4 | {'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 3.8 | 60.3 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| SAG | 7 | 17.3 | 19.7 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 33R／PAPER発走前送信 28／正式試行 28・発走前送信 28（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 28／Signed FINAL 28／KRS5000 28／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 17.7%／正式推薦 69.3%／実購入なし
5. Learning：RESULT署名検証 24／学習状態保存 24／前Raceの学習状態を結合した正式Race 28（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 24 | 20.8% | 58.3% | 20.8% | 16.7% | 12.5% | 4.2% | 8.3% | 1.33 |
| 正式推薦 | 24 | 41.7% | 62.5% | 62.5% | 58.3% | 100.0% | 66.7% | 29.2% | 1.46 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中20.8%（無作為9.3%、差+11.5）／P2 平均1.0頭 的中16.7%（無作為9.3%、差+7.4）／P3 平均1.0頭 的中12.5%（無作為9.3%、差+3.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.5%（無作為27.9%、差+34.6）／P2 平均6.0頭 的中58.3%（無作為55.8%、差+2.5）／P3 平均10.96頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.38/40（選択性補正込み）・能力順位 13.48/20（24R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.29/40（選択性補正込み）・能力順位 13.98/20（24R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 7.7倍／同じ点数を無作為に選んだ場合の期待PFS 53.1%（同じ24Rの実績 17.7%）／券種別 EXACTA 7点 PFS 47.1%／TRIFECTA 8点 PFS 0.0%／TRIO 126点 PFS 12.2%／WIDE 42点 PFS 30.2%／WIN 2点 PFS 70.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 15.7% 的中赤字 1/2／OPEN 2R PFS 13.8% 的中赤字 1/1／SOLID 7R PFS 24.7% 的中赤字 2/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 23R：実績 18.4% − ミラー 60.5% = Δ -42.1pt（95%区間 -109.3〜4.9、最高1R除き -41.6pt）／市場ミラー対象外 1/24R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）24R：PARTIAL 23R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 24R、NO_PRE_RACE_ODDS_WIDE 21R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 14,200円（9.9%）／保護層の資金比率 0.0（24R）／組だけ的中（三連単は外れ）4R・着順まで的中 7R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 36.7%（同じ24Rの実績 69.3%）／券種別 EXACTA 387点 PFS 52.6%／TRIFECTA 993点 PFS 68.6%／TRIO 60点 PFS 188.8%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 22.9% 的中赤字 3/4／OPEN 2R PFS 51.7% 的中赤字 0/1／SOLID 7R PFS 174.9% 的中赤字 2/4／UNKNOWN 1R PFS 14.5% 的中赤字 1/1／市場ミラーとの差 23R：実績 71.7% − ミラー 77.8% = Δ -6.1pt（95%区間 -126.5〜92.2、最高1R除き -33.4pt）／市場ミラー対象外 1/24R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）24R：PARTIAL 18R・UNKNOWN 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 24R、NO_PRE_RACE_ODDS_TRIFECTA 24R、NO_PRE_RACE_ODDS_TRIO 5R）
- PAPER 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 3／予算で削除 0／予想で除外 25／未生成・券種なし 44／役割馬の行き先 {'PURCHASED': 72}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 19／予算で削除 5／予想で除外 29／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 176, 'BUDGET_COMPRESSED': 87}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 19R、2着が P2 役割 2R）：STATIC 2/5（平均5.2位）／STYLE_COND 2/5（平均5.0位） 救済0・喪失0／MARKET_COND 2/5（平均2.4位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 9R、2着が P2 役割 9R）：STATIC 9/15（平均4.67位）／STYLE_COND 10/15（平均4.6位） 救済1・喪失0／MARKET_COND 11/14（平均4.0位） 救済4・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 52,160 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 16,640 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 24 | 100,640 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
