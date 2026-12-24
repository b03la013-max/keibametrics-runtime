# 地方版 2026-12-24 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 36／PAPER PFS 38.9%／正式推薦 PFS 51.1%
- 第一失敗：{'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 13, 'NONE': 6, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 6}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| NGY | 7 | 29.4 | 27.0 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 5} |
| OHI | 6 | 44.8 | 123.7 | {'PREDICTION_ROLE_W': 1, 'NONE': 3, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 12 | 53.6 | 46.9 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| URW | 11 | 25.7 | 30.8 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 40／正式試行 40・発走前送信 40（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 40／Signed FINAL 40／KRS5000 40／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 38.9%／正式推薦 51.1%／実購入なし
5. Learning：RESULT署名検証 36／学習状態保存 36／前Raceの学習状態を結合した正式Race 40（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 36 | 27.8% | 63.9% | 27.8% | 19.4% | 16.7% | 5.6% | 38.9% | 1.75 |
| 正式推薦 | 36 | 30.6% | 72.2% | 72.2% | 80.6% | 100.0% | 72.2% | 22.2% | 1.89 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.8%（無作為9.9%、差+17.9）／P2 平均1.0頭 的中19.4%（無作為9.9%、差+9.6）／P3 平均1.0頭 的中16.7%（無作為9.9%、差+6.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中72.2%（無作為29.6%、差+42.6）／P2 平均6.0頭 的中80.6%（無作為59.3%、差+21.3）／P3 平均10.5頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.47/40（選択性補正込み）・能力順位 14.9/20（36R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.54/40（選択性補正込み）・能力順位 14.82/20（36R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）14R・着順まで的中 0R／的中 19R のうち的中赤字 13R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 22.7%（同じ36Rの実績 37.4%）／券種別 EXACTA 7点 PFS 0.0%（返還 100円・1R、返還後の有効投資 600円で PFS 0.0%）／TRIFECTA 8点 PFS 0.0%／TRIO 190点 PFS 34.8%（返還 700円・2R、返還後の有効投資 18,300円で PFS 36.2%）／WIDE 66点 PFS 52.6%（返還 200円・1R、返還後の有効投資 6,400円で PFS 54.2%）／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 32.7% 的中赤字 6/7／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 58.5% 的中赤字 7/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 35R：実績 38.4% − ミラー 62.4% = Δ -23.9pt（95%区間 -61.8〜6.9、最高1R除き -31.4pt）／市場ミラー対象外 1/36R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）36R：PARTIAL 35R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 36R、NO_PRE_RACE_ODDS_WIDE 33R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 7,000円（6.5%）／保護層の資金比率 0.0（36R）／組だけ的中（三連単は外れ）3R・着順まで的中 8R／的中 19R のうち的中赤字 13R／損益分岐の倍率 平均 29.7倍／同じ点数を無作為に選んだ場合の期待PFS 21.8%（同じ36Rの実績 50.5%）／券種別 EXACTA 440点 PFS 75.0%（返還 400円・2R、返還後の有効投資 43,600円で PFS 75.6%）／TRIFECTA 604点 PFS 33.4%（返還 800円・1R、返還後の有効投資 59,600円で PFS 33.9%）／TRIO 36点 PFS 39.2%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 35.8% 的中赤字 3/5／OPEN 5R PFS 33.0% 的中赤字 3/3／SOLID 14R PFS 73.7% 的中赤字 6/10／UNKNOWN 1R PFS 61.7% 的中赤字 1/1／市場ミラーとの差 35R：実績 50.2% − ミラー 49.9% = Δ 0.3pt（95%区間 -29.0〜31.6、最高1R除き -6.9pt）／市場ミラー対象外 1/36R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）36R：PARTIAL 31R・UNKNOWN 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 36R、NO_PRE_RACE_ODDS_TRIFECTA 36R、NO_PRE_RACE_ODDS_TRIO 6R）
- PAPER 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 14／予算で削除 0／予想で除外 26／未生成・券種なし 68／役割馬の行き先 {'PURCHASED': 108}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 29／予算で削除 15／予想で除外 32／未生成・券種なし 32／役割馬の行き先 {'BUDGET_COMPRESSED': 162, 'PURCHASED': 216}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 26R、2着が P2 役割 2R）：STATIC 2/10（平均4.2位）／STYLE_COND 0/10（平均4.3位） 救済0・喪失2／MARKET_COND 2/10（平均3.4位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 26R／W外 10R、2着が P2 役割 20R）：STATIC 22/26（平均3.31位）／STYLE_COND 22/26（平均3.31位） 救済0・喪失0／MARKET_COND 23/25（平均2.48位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 23,940 | RECURRING |
| P1:ROLE_W_MISS | P1 | 10 | 28,900 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 17,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 36 | 73,740 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
