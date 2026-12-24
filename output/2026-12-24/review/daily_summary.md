# 地方版 2026-12-24 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 33／PAPER PFS 37.6%／正式推薦 PFS 47.6%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 12, 'NONE': 5, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 6}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| NGY | 6 | 28.3 | 22.3 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 4} |
| OHI | 5 | 28.9 | 106.3 | {'PREDICTION_ROLE_W': 1, 'NONE': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 12 | 53.6 | 46.9 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| URW | 10 | 28.0 | 34.0 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 37／正式試行 38・発走前送信 38（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 38／Signed FINAL 38／KRS5000 38／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 37.6%／正式推薦 47.6%／実購入なし
5. Learning：RESULT署名検証 33／学習状態保存 33／前Raceの学習状態を結合した正式Race 38（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 33 | 30.3% | 60.6% | 30.3% | 21.2% | 15.2% | 6.1% | 36.4% | 1.73 |
| 正式推薦 | 33 | 30.3% | 72.7% | 72.7% | 78.8% | 100.0% | 72.7% | 18.2% | 1.85 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.3%（無作為9.9%、差+20.4）／P2 平均1.0頭 的中21.2%（無作為9.9%、差+11.3）／P3 平均1.0頭 的中15.2%（無作為9.9%、差+5.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中72.7%（無作為29.7%、差+43.0）／P2 平均6.0頭 的中78.8%（無作為59.4%、差+19.3）／P3 平均10.48頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.45/40（選択性補正込み）・能力順位 14.71/20（33R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.36/40（選択性補正込み）・能力順位 14.63/20（33R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）12R・着順まで的中 0R／的中 17R のうち的中赤字 12R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 23.8%（同じ33Rの実績 36.1%）／券種別 EXACTA 7点 PFS 0.0%（返還 100円・1R、返還後の有効投資 600円で PFS 0.0%）／TRIFECTA 8点 PFS 0.0%／TRIO 175点 PFS 33.0%（返還 700円・2R、返還後の有効投資 16,800円で PFS 34.3%）／WIDE 60点 PFS 53.3%（返還 200円・1R、返還後の有効投資 5,800円で PFS 55.2%）／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 32.7% 的中赤字 6/7／OPEN 4R PFS 0.0% 的中赤字 0/0／SOLID 12R PFS 55.4% 的中赤字 6/10／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 32R：実績 37.1% − ミラー 63.2% = Δ -26.0pt（95%区間 -65.9〜8.0、最高1R除き -34.3pt）／市場ミラー対象外 1/33R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）33R：PARTIAL 32R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 33R、NO_PRE_RACE_ODDS_WIDE 30R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 5,800円（5.9%）／保護層の資金比率 0.0（33R）／組だけ的中（三連単は外れ）3R・着順まで的中 6R／的中 17R のうち的中赤字 12R／損益分岐の倍率 平均 29.6倍／同じ点数を無作為に選んだ場合の期待PFS 22.8%（同じ33Rの実績 47.1%）／券種別 EXACTA 404点 PFS 77.4%（返還 400円・2R、返還後の有効投資 40,000円で PFS 78.1%）／TRIFECTA 556点 PFS 26.4%（返還 800円・1R、返還後の有効投資 54,800円で PFS 26.8%）／TRIO 30点 PFS 22.7%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 35.8% 的中赤字 3/5／OPEN 4R PFS 42.1% 的中赤字 3/3／SOLID 12R PFS 63.9% 的中赤字 5/8／UNKNOWN 1R PFS 61.7% 的中赤字 1/1／市場ミラーとの差 32R：実績 46.6% − ミラー 46.3% = Δ 0.3pt（95%区間 -31.5〜35.1、最高1R除き -7.6pt）／市場ミラー対象外 1/33R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）33R：PARTIAL 29R・UNKNOWN 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 33R、NO_PRE_RACE_ODDS_TRIFECTA 33R、NO_PRE_RACE_ODDS_TRIO 5R）
- PAPER 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 12／予算で削除 0／予想で除外 25／未生成・券種なし 62／役割馬の行き先 {'PURCHASED': 99}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 24／予算で削除 15／予想で除外 30／未生成・券種なし 30／役割馬の行き先 {'BUDGET_COMPRESSED': 148, 'PURCHASED': 198}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 23R、2着が P2 役割 2R）：STATIC 2/10（平均4.2位）／STYLE_COND 0/10（平均4.3位） 救済0・喪失2／MARKET_COND 2/10（平均3.4位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 24R／W外 9R、2着が P2 役割 18R）：STATIC 20/24（平均3.5位）／STYLE_COND 20/24（平均3.5位） 救済0・喪失0／MARKET_COND 21/23（平均2.61位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 12 | 22,600 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 25,900 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 17,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 33 | 69,400 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
