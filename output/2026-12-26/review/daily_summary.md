# 地方版 2026-12-26 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 24／PAPER PFS 24.7%／正式推薦 PFS 175.3%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'NONE': 2, 'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 4}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 6 | 14.1 | 31.6 | {'PREDICTION_ROLE_W': 4, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 12 | 37.8 | 10.8 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 5} |
| SAG | 6 | 3.2 | 630.4 | {'NONE': 1, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 28／正式試行 28・発走前送信 28（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 28／Signed FINAL 28／KRS5000 28／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 24.7%／正式推薦 175.3%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 28（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 24 | 4.2% | 54.2% | 4.2% | 8.3% | 4.2% | 4.2% | 16.7% | 1.58 |
| 正式推薦 | 24 | 25.0% | 50.0% | 50.0% | 79.2% | 100.0% | 54.2% | 16.7% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中4.2%（無作為9.8%、差-5.7）／P2 平均1.0頭 的中8.3%（無作為9.8%、差-1.5）／P3 平均1.0頭 的中4.2%（無作為9.8%、差-5.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為29.5%、差+20.5）／P2 平均6.0頭 的中79.2%（無作為58.9%、差+20.3）／P3 平均10.38頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 9.75/40（選択性補正込み）・能力順位 13.38/20（24R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.3/40（選択性補正込み）・能力順位 13.58/20（24R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 1R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 44.9%（同じ24Rの実績 23.5%）／券種別 EXACTA 7点 PFS 24.3%／TRIFECTA 8点 PFS 105.0%／TRIO 126点 PFS 21.3%（返還 600円・2R、返還後の有効投資 12,000円で PFS 22.3%）／WIDE 42点 PFS 15.7%（返還 300円・2R、返還後の有効投資 3,900円で PFS 16.9%）／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 17.4% 的中赤字 2/3／SOLID 9R PFS 23.2% 的中赤字 1/1／UNKNOWN 1R PFS 147.1% 的中赤字 0/1／市場ミラーとの差 23R：実績 18.7% − ミラー 46.8% = Δ -28.1pt（95%区間 -82.0〜13.4、最高1R除き -39.3pt）／市場ミラー対象外 1/24R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）24R：PARTIAL 23R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 24R、NO_PRE_RACE_ODDS_WIDE 21R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（24R）／組だけ的中（三連単は外れ）6R・着順まで的中 3R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 58.2倍／同じ点数を無作為に選んだ場合の期待PFS 73.2%（同じ24Rの実績 169.9%）／券種別 EXACTA 374点 PFS 218.0%（返還 700円・1R、返還後の有効投資 36,700円で PFS 222.2%）／TRIFECTA 1043点 PFS 155.8%（返還 3,600円・1R、返還後の有効投資 100,700円で PFS 161.3%）／TRIO 23点 PFS 31.3%（返還 100円・1R、返還後の有効投資 2,200円で PFS 32.7%）／荒れ度（発走前・1番人気オッズ）MID 14R PFS 283.4% 的中赤字 4/6／SOLID 9R PFS 3.6% 的中赤字 3/3／UNKNOWN 1R PFS 81.3% 的中赤字 1/1／市場ミラーとの差 23R：実績 173.8% − ミラー 38.4% = Δ 135.4pt（95%区間 -52.3〜481.7、最高1R除き -29.6pt）／市場ミラー対象外 1/24R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）24R：PARTIAL 23R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 24R、NO_PRE_RACE_ODDS_TRIFECTA 24R）
- PAPER 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 6／予算で削除 0／予想で除外 22／未生成・券種なし 44／役割馬の行き先 {'PURCHASED': 72}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 13／予算で削除 6／予想で除外 31／未生成・券種なし 22／役割馬の行き先 {'BUDGET_COMPRESSED': 62, 'PURCHASED': 187}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 23R、2着が P2 役割 1R）：STATIC 1/1（平均1.0位）／STYLE_COND 1/1（平均1.0位） 救済0・喪失0／MARKET_COND 1/1（平均1.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 12R、2着が P2 役割 8R）：STATIC 9/12（平均3.92位）／STYLE_COND 8/12（平均4.17位） 救済0・喪失1／MARKET_COND 10/11（平均3.55位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 12 | 66,250 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 8 | 35,890 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 24 | 115,490 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
