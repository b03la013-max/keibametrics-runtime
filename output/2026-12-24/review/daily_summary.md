# 地方版 2026-12-24 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 25／PAPER PFS 41.5%／正式推薦 PFS 51.1%
- 第一失敗：{'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 9, 'NONE': 4, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 5}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| NGY | 4 | 28.6 | 22.2 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 3} |
| OHI | 3 | 30.0 | 115.8 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'TICKET_SELECTION': 1} |
| SON | 10 | 53.9 | 51.3 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| URW | 8 | 36.1 | 40.9 | {'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 33／正式試行 33・発走前送信 33（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 33／Signed FINAL 33／KRS5000 33／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 41.5%／正式推薦 51.1%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 33（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 28.0% | 60.0% | 28.0% | 20.0% | 16.0% | 4.0% | 40.0% | 1.8 |
| 正式推薦 | 25 | 24.0% | 76.0% | 76.0% | 80.0% | 100.0% | 76.0% | 12.0% | 1.84 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.0%（無作為9.8%、差+18.2）／P2 平均1.0頭 的中20.0%（無作為9.8%、差+10.2）／P3 平均1.0頭 的中16.0%（無作為9.8%、差+6.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中76.0%（無作為29.5%、差+46.5）／P2 平均6.0頭 的中80.0%（無作為58.9%、差+21.1）／P3 平均10.56頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.52/40（選択性補正込み）・能力順位 15.13/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.91/40（選択性補正込み）・能力順位 14.73/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 13R のうち的中赤字 9R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 20.6%（同じ25Rの実績 40.6%）／券種別 EXACTA 4点 PFS 0.0%（返還 100円・1R、返還後の有効投資 300円で PFS 0.0%）／TRIO 135点 PFS 37.9%（返還 300円・1R、返還後の有効投資 13,200円で PFS 38.8%）／WIDE 46点 PFS 51.1%／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 35.9% 的中赤字 5/6／OPEN 3R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 71.0% 的中赤字 4/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 24R：実績 42.2% − ミラー 69.3% = Δ -27.1pt（95%区間 -78.1〜13.0、最高1R除き -38.5pt）／市場ミラー対象外 1/25R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）25R：PARTIAL 24R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIO 25R、NO_PRE_RACE_ODDS_WIDE 23R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,400円（4.5%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）3R・着順まで的中 3R／的中 13R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 15.7%（同じ25Rの実績 51.0%）／券種別 EXACTA 306点 PFS 95.4%（返還 100円・1R、返還後の有効投資 30,500円で PFS 95.7%）／TRIFECTA 426点 PFS 21.2%／TRIO 18点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 40.7% 的中赤字 2/4／OPEN 3R PFS 51.0% 的中赤字 3/3／SOLID 8R PFS 66.6% 的中赤字 3/5／UNKNOWN 1R PFS 61.7% 的中赤字 1/1／市場ミラーとの差 24R：実績 50.5% − ミラー 49.6% = Δ 0.9pt（95%区間 -40.5〜47.3、最高1R除き -9.6pt）／市場ミラー対象外 1/25R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）25R：PARTIAL 23R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 25R、NO_PRE_RACE_ODDS_TRIFECTA 25R、NO_PRE_RACE_ODDS_TRIO 3R）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 10／予算で削除 0／予想で除外 17／未生成・券種なし 48／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 16／予算で削除 13／予想で除外 22／未生成・券種なし 24／役割馬の行き先 {'BUDGET_COMPRESSED': 114, 'PURCHASED': 150}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 18R、2着が P2 役割 1R）：STATIC 1/7（平均4.29位）／STYLE_COND 0/7（平均4.43位） 救済0・喪失1／MARKET_COND 1/7（平均3.43位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 6R、2着が P2 役割 14R）：STATIC 16/19（平均3.68位）／STYLE_COND 16/19（平均3.63位） 救済0・喪失0／MARKET_COND 17/18（平均2.67位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 16,950 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 14,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 52,850 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
