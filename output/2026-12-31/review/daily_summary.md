# 地方版 2026-12-31 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 50／PAPER PFS 289.8%／正式推薦 PFS 83.9%
- 第一失敗：{'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 22, 'PREDICTION_ROLE_P2': 4, 'NONE': 10}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：4R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 6 | 39.5 | 22.4 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 4} |
| KSM | 11 | 47.4 | 34.2 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| MIZ | 11 | 60.1 | 118.2 | {'NONE': 5, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |
| OHI | 10 | 1356.2 | 211.0 | {'PREDICTION_ROLE_W': 2, 'NONE': 4, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 29.8 | 22.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 59R／PAPER発走前送信 55／正式試行 56・発走前送信 56（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 56／Signed FINAL 56／KRS5000 56／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 289.8%／正式推薦 83.9%／実購入なし
5. Learning：RESULT署名検証 53／学習状態保存 53／前Raceの学習状態を結合した正式Race 56（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 50 | 32.0% | 72.0% | 32.0% | 12.0% | 18.0% | 4.0% | 30.0% | 1.76 |
| 正式推薦 | 50 | 28.0% | 72.0% | 72.0% | 86.0% | 100.0% | 80.0% | 40.0% | 1.84 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.0%（無作為10.1%、差+21.9）／P2 平均1.0頭 的中12.0%（無作為10.1%、差+1.9）／P3 平均1.0頭 的中18.0%（無作為10.1%、差+7.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中72.0%（無作為30.4%、差+41.6）／P2 平均6.0頭 的中86.0%（無作為60.8%、差+25.2）／P3 平均10.22頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.16/40（選択性補正込み）・能力順位 14.04/20（50R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.53/40（選択性補正込み）・能力順位 14.58/20（50R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）14R・着順まで的中 1R／的中 19R のうち的中赤字 10R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 44.5%（同じ50Rの実績 289.1%）／券種別 EXACTA 14点 PFS 24.3%／TRIFECTA 16点 PFS 33.1%／TRIO 258点 PFS 351.8%（返還 100円・1R、返還後の有効投資 25,700円で PFS 353.2%）／WIDE 88点 PFS 206.9%／WIN 4点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 24R PFS 38.0% 的中赤字 5/8／OPEN 4R PFS 3371.1% 的中赤字 0/1／SOLID 19R PFS 49.6% 的中赤字 4/8／UNKNOWN 3R PFS 54.3% 的中赤字 1/2／市場ミラーとの差 45R：実績 309.1% − ミラー 64.5% = Δ 244.6pt（95%区間 -52.4〜832.4、最高1R除き -29.6pt）／市場ミラー対象外 5/50R（2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）50R：COMPUTED 3R・PARTIAL 45R・UNKNOWN 2R、Q_min 平均 0.0・回収割れの決着を含む 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 30R、NO_PRE_RACE_ODDS_WIDE 44R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 52,700円（17.6%）／保護層の資金比率 0.0（50R）／組だけ的中（三連単は外れ）13R・着順まで的中 19R／的中 36R のうち的中赤字 26R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 48.0%（同じ50Rの実績 83.9%）／券種別 EXACTA 900点 PFS 87.0%／TRIFECTA 1893点 PFS 83.0%／TRIO 207点 PFS 78.9%／荒れ度（発走前・1番人気オッズ）MID 24R PFS 43.4% 的中赤字 15/16／OPEN 4R PFS 76.9% 的中赤字 1/3／SOLID 19R PFS 135.2% 的中赤字 9/15／UNKNOWN 3R PFS 92.5% 的中赤字 1/2／市場ミラーとの差 45R：実績 82.4% − ミラー 61.7% = Δ 20.7pt（95%区間 -53.7〜113.7、最高1R除き -12.5pt）／市場ミラー対象外 5/50R（2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）50R：COMPUTED 16R・PARTIAL 14R・UNKNOWN 20R、Q_min 平均 0.126・回収割れの決着を含む 16R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 34R、NO_PRE_RACE_ODDS_TRIFECTA 23R、NO_PRE_RACE_ODDS_TRIO 14R）
- PAPER 実着順の組の行き先（B1・証拠のみ、50R×3券種）：購入 17／予算で削除 0／予想で除外 41／未生成・券種なし 92／役割馬の行き先 {'PURCHASED': 150}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、50R×3券種）：購入 66／予算で削除 15／予想で除外 31／未生成・券種なし 38／役割馬の行き先 {'PURCHASED': 378, 'BUDGET_COMPRESSED': 133}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 34R、2着が P2 役割 3R）：STATIC 3/16（平均3.75位）／STYLE_COND 3/16（平均3.94位） 救済0・喪失0／MARKET_COND 4/14（平均3.29位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 36R／W外 14R、2着が P2 役割 32R）：STATIC 34/36（平均3.06位）／STYLE_COND 35/36（平均3.06位） 救済1・喪失0／MARKET_COND 31/33（平均3.21位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 26 | 98,890 | RECURRING |
| P1:ROLE_W_MISS | P1 | 14 | 74,510 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 50 | 182,890 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 6,880 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
