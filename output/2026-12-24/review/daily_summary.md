# 地方版 2026-12-24 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 45／PAPER PFS 47.4%／正式推薦 PFS 60.6%
- 第一失敗：{'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 16, 'NONE': 7, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 6}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| NGY | 11 | 84.7 | 91.2 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 6, 'NONE': 1} |
| OHI | 10 | 30.4 | 81.3 | {'PREDICTION_ROLE_W': 3, 'NONE': 3, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 3} |
| SON | 12 | 53.6 | 46.9 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| URW | 12 | 23.2 | 28.1 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 47.4%／正式推薦 60.6%／実購入なし
5. Learning：RESULT署名検証 45／学習状態保存 45／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 45 | 26.7% | 62.2% | 26.7% | 20.0% | 15.6% | 4.4% | 35.6% | 1.73 |
| 正式推薦 | 45 | 28.9% | 66.7% | 66.7% | 82.2% | 100.0% | 66.7% | 24.4% | 1.84 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.7%（無作為9.7%、差+17.0）／P2 平均1.0頭 的中20.0%（無作為9.7%、差+10.3）／P3 平均1.0頭 的中15.6%（無作為9.7%、差+5.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為29.1%、差+37.5）／P2 平均6.0頭 的中82.2%（無作為58.3%、差+23.9）／P3 平均10.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.09/40（選択性補正込み）・能力順位 14.84/20（45R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.2/40（選択性補正込み）・能力順位 14.84/20（45R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（1.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）16R・着順まで的中 0R／的中 23R のうち的中赤字 16R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 24.6%（同じ45Rの実績 46.0%）／券種別 EXACTA 7点 PFS 0.0%（返還 100円・1R、返還後の有効投資 600円で PFS 0.0%）／TRIFECTA 8点 PFS 0.0%／TRIO 237点 PFS 46.8%（返還 700円・2R、返還後の有効投資 23,000円で PFS 48.3%）／WIDE 84点 PFS 51.4%（返還 200円・1R、返還後の有効投資 8,200円で PFS 52.7%）／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 23R PFS 54.2% 的中赤字 8/10／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 16R PFS 52.9% 的中赤字 8/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 44R：実績 47.0% − ミラー 65.9% = Δ -18.9pt（95%区間 -59.5〜25.4、最高1R除き -33.2pt）／市場ミラー対象外 1/45R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）45R：PARTIAL 44R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 45R、NO_PRE_RACE_ODDS_WIDE 42R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 11,800円（8.7%）／保護層の資金比率 0.0（45R）／組だけ的中（三連単は外れ）7R・着順まで的中 9R／的中 24R のうち的中赤字 17R／損益分岐の倍率 平均 29.7倍／同じ点数を無作為に選んだ場合の期待PFS 24.0%（同じ45Rの実績 60.1%）／券種別 EXACTA 555点 PFS 67.5%（返還 400円・2R、返還後の有効投資 55,100円で PFS 68.0%）／TRIFECTA 735点 PFS 55.0%（返還 800円・1R、返還後の有効投資 72,700円で PFS 55.6%）／TRIO 60点 PFS 54.3%／荒れ度（発走前・1番人気オッズ）MID 23R PFS 63.1% 的中赤字 6/9／OPEN 5R PFS 33.0% 的中赤字 3/3／SOLID 16R PFS 65.1% 的中赤字 7/11／UNKNOWN 1R PFS 61.7% 的中赤字 1/1／市場ミラーとの差 44R：実績 60.1% − ミラー 56.4% = Δ 3.7pt（95%区間 -35.3〜49.4、最高1R除き -14.0pt）／市場ミラー対象外 1/45R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）45R：PARTIAL 37R・UNKNOWN 8R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 45R、NO_PRE_RACE_ODDS_TRIFECTA 45R、NO_PRE_RACE_ODDS_TRIO 10R）
- PAPER 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 16／予算で削除 0／予想で除外 33／未生成・券種なし 86／役割馬の行き先 {'PURCHASED': 135}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 35／予算で削除 19／予想で除外 42／未生成・券種なし 39／役割馬の行き先 {'BUDGET_COMPRESSED': 209, 'PURCHASED': 271}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 33R、2着が P2 役割 4R）：STATIC 4/12（平均3.67位）／STYLE_COND 2/12（平均3.75位） 救済0・喪失2／MARKET_COND 3/12（平均3.17位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 30R／W外 15R、2着が P2 役割 24R）：STATIC 26/30（平均3.27位）／STYLE_COND 26/30（平均3.27位） 救済0・喪失0／MARKET_COND 26/29（平均2.59位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 17 | 32,300 | RECURRING |
| P1:ROLE_W_MISS | P1 | 15 | 42,990 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 17,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 5,060 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 45 | 94,100 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
