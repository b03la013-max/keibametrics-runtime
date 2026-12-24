# 地方版 2026-12-24 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 28／PAPER PFS 38.4%／正式推薦 PFS 46.2%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 9, 'NONE': 4, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 5}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| NGY | 5 | 22.9 | 17.7 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 3} |
| OHI | 3 | 30.0 | 115.8 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'TICKET_SELECTION': 1} |
| SON | 11 | 49.3 | 46.6 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| URW | 9 | 35.5 | 37.9 | {'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 35／正式試行 35・発走前送信 35（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 38.4%／正式推薦 46.2%／実購入なし
5. Learning：RESULT署名検証 29／学習状態保存 29／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 28 | 25.0% | 53.6% | 25.0% | 21.4% | 17.9% | 3.6% | 35.7% | 1.71 |
| 正式推薦 | 28 | 21.4% | 67.9% | 67.9% | 78.6% | 100.0% | 67.9% | 10.7% | 1.75 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中25.0%（無作為9.7%、差+15.3）／P2 平均1.0頭 的中21.4%（無作為9.7%、差+11.8）／P3 平均1.0頭 的中17.9%（無作為9.7%、差+8.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.9%（無作為29.0%、差+38.9）／P2 平均6.0頭 的中78.6%（無作為58.0%、差+20.6）／P3 平均10.71頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.93/40（選択性補正込み）・能力順位 14.6/20（28R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.0/40（選択性補正込み）・能力順位 14.32/20（28R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 13R のうち的中赤字 9R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 26.1%（同じ28Rの実績 36.5%）／券種別 EXACTA 4点 PFS 0.0%（返還 100円・1R、返還後の有効投資 300円で PFS 0.0%）／TRIO 150点 PFS 34.1%（返還 700円・2R、返還後の有効投資 14,300円で PFS 35.8%）／WIDE 52点 PFS 45.2%（返還 200円・1R、返還後の有効投資 5,000円で PFS 47.0%）／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 31.2% 的中赤字 5/6／OPEN 4R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 71.0% 的中赤字 4/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 27R：実績 37.8% − ミラー 71.7% = Δ -33.9pt（95%区間 -82.3〜9.3、最高1R除き -44.4pt）／市場ミラー対象外 1/28R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）28R：PARTIAL 27R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIO 28R、NO_PRE_RACE_ODDS_WIDE 26R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,400円（4.0%）／保護層の資金比率 0.0（28R）／組だけ的中（三連単は外れ）3R・着順まで的中 3R／的中 13R のうち的中赤字 9R／損益分岐の倍率 平均 29.6倍／同じ点数を無作為に選んだ場合の期待PFS 25.3%（同じ28Rの実績 45.5%）／券種別 EXACTA 342点 PFS 85.4%（返還 400円・2R、返還後の有効投資 33,800円で PFS 86.4%）／TRIFECTA 480点 PFS 18.9%（返還 800円・1R、返還後の有効投資 47,200円で PFS 19.2%）／TRIO 18点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 35.2% 的中赤字 2/4／OPEN 4R PFS 42.1% 的中赤字 3/3／SOLID 8R PFS 66.6% 的中赤字 3/5／UNKNOWN 1R PFS 61.7% 的中赤字 1/1／市場ミラーとの差 27R：実績 44.9% − ミラー 48.3% = Δ -3.4pt（95%区間 -41.5〜36.3、最高1R除き -12.9pt）／市場ミラー対象外 1/28R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）28R：PARTIAL 26R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 28R、NO_PRE_RACE_ODDS_TRIFECTA 28R、NO_PRE_RACE_ODDS_TRIO 3R）
- PAPER 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 10／予算で削除 0／予想で除外 20／未生成・券種なし 54／役割馬の行き先 {'PURCHASED': 84}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 16／予算で削除 14／予想で除外 28／未生成・券種なし 26／役割馬の行き先 {'BUDGET_COMPRESSED': 132, 'PURCHASED': 168}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 21R、2着が P2 役割 1R）：STATIC 1/7（平均4.29位）／STYLE_COND 0/7（平均4.43位） 救済0・喪失1／MARKET_COND 1/7（平均3.43位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 9R、2着が P2 役割 14R）：STATIC 16/19（平均3.68位）／STYLE_COND 16/19（平均3.63位） 救済0・喪失0／MARKET_COND 17/18（平均2.67位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 25,900 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 16,950 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 14,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 28 | 60,750 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
