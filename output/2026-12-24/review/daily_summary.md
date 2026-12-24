# 地方版 2026-12-24 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 40／PAPER PFS 52.2%／正式推薦 PFS 66.5%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 14, 'NONE': 7, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 6}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| NGY | 9 | 103.5 | 111.5 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 6, 'NONE': 1} |
| OHI | 7 | 38.4 | 106.0 | {'PREDICTION_ROLE_W': 2, 'NONE': 3, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 12 | 53.6 | 46.9 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| URW | 12 | 23.2 | 28.1 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 44／正式試行 44・発走前送信 44（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 44／Signed FINAL 44／KRS5000 44／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 52.2%／正式推薦 66.5%／実購入なし
5. Learning：RESULT署名検証 41／学習状態保存 41／前Raceの学習状態を結合した正式Race 44（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 40 | 27.5% | 65.0% | 27.5% | 20.0% | 15.0% | 5.0% | 40.0% | 1.75 |
| 正式推薦 | 40 | 32.5% | 70.0% | 70.0% | 80.0% | 100.0% | 70.0% | 22.5% | 1.85 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.5%（無作為9.8%、差+17.7）／P2 平均1.0頭 的中20.0%（無作為9.8%、差+10.2）／P3 平均1.0頭 的中15.0%（無作為9.8%、差+5.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中70.0%（無作為29.3%、差+40.7）／P2 平均6.0頭 的中80.0%（無作為58.7%、差+21.3）／P3 平均10.6頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.28/40（選択性補正込み）・能力順位 14.93/20（40R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.28/40（選択性補正込み）・能力順位 14.79/20（40R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）16R・着順まで的中 0R／的中 21R のうち的中赤字 14R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 26.2%（同じ40Rの実績 50.5%）／券種別 EXACTA 7点 PFS 0.0%（返還 100円・1R、返還後の有効投資 600円で PFS 0.0%）／TRIFECTA 8点 PFS 0.0%／TRIO 212点 PFS 52.4%（返還 700円・2R、返還後の有効投資 20,500円で PFS 54.1%）／WIDE 74点 PFS 55.0%（返還 200円・1R、返還後の有効投資 7,200円で PFS 56.5%）／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 61.2% 的中赤字 7/9／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 58.5% 的中赤字 7/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 39R：実績 51.7% − ミラー 56.0% = Δ -4.4pt（95%区間 -45.8〜39.5、最高1R除き -20.0pt）／市場ミラー対象外 1/40R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）40R：PARTIAL 39R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 40R、NO_PRE_RACE_ODDS_WIDE 37R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 8,200円（6.8%）／保護層の資金比率 0.0（40R）／組だけ的中（三連単は外れ）4R・着順まで的中 9R／的中 21R のうち的中赤字 14R／損益分岐の倍率 平均 29.7倍／同じ点数を無作為に選んだ場合の期待PFS 26.1%（同じ40Rの実績 65.8%）／券種別 EXACTA 491点 PFS 75.8%（返還 400円・2R、返還後の有効投資 48,700円で PFS 76.4%）／TRIFECTA 667点 PFS 60.6%（返還 800円・1R、返還後の有効投資 65,900円で PFS 61.3%）／TRIO 42点 PFS 33.6%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 69.5% 的中赤字 4/7／OPEN 5R PFS 33.0% 的中赤字 3/3／SOLID 14R PFS 73.7% 的中赤字 6/10／UNKNOWN 1R PFS 61.7% 的中赤字 1/1／市場ミラーとの差 39R：実績 66.0% − ミラー 51.4% = Δ 14.6pt（95%区間 -25.5〜64.9、最高1R除き -5.1pt）／市場ミラー対象外 1/40R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）40R：PARTIAL 34R・UNKNOWN 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 40R、NO_PRE_RACE_ODDS_TRIFECTA 40R、NO_PRE_RACE_ODDS_TRIO 7R）
- PAPER 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 16／予算で削除 0／予想で除外 28／未生成・券種なし 76／役割馬の行き先 {'PURCHASED': 120}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 32／予算で削除 16／予想で除外 36／未生成・券種なし 36／役割馬の行き先 {'BUDGET_COMPRESSED': 184, 'PURCHASED': 240}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 29R、2着が P2 役割 3R）：STATIC 3/11（平均3.91位）／STYLE_COND 1/11（平均4.0位） 救済0・喪失2／MARKET_COND 2/11（平均3.36位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 28R／W外 12R、2着が P2 役割 22R）：STATIC 24/28（平均3.29位）／STYLE_COND 24/28（平均3.25位） 救済0・喪失0／MARKET_COND 25/27（平均2.48位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 25,420 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 34,900 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 17,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 40 | 81,220 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
