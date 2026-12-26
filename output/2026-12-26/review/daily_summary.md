# 地方版 2026-12-26 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 20.6%／正式推薦 PFS 147.4%
- 第一失敗：{'PREDICTION_ROLE_W': 15, 'NONE': 4, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 5}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 9 | 14.0 | 52.1 | {'PREDICTION_ROLE_W': 5, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2} |
| MIZ | 12 | 37.8 | 10.8 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 5} |
| SAG | 10 | 1.9 | 390.0 | {'NONE': 2, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 35／正式試行 35・発走前送信 35（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 20.6%／正式推薦 147.4%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 9.7% | 48.4% | 9.7% | 6.5% | 3.2% | 3.2% | 16.1% | 1.45 |
| 正式推薦 | 31 | 25.8% | 51.6% | 51.6% | 80.6% | 100.0% | 54.8% | 19.4% | 1.48 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中9.7%（無作為9.8%、差-0.1）／P2 平均1.0頭 的中6.5%（無作為9.8%、差-3.4）／P3 平均1.0頭 的中3.2%（無作為9.8%、差-6.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中51.6%（無作為29.4%、差+22.2）／P2 平均6.0頭 的中80.6%（無作為58.9%、差+21.8）／P3 平均10.39頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 9.35/40（選択性補正込み）・能力順位 13.13/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.2/40（選択性補正込み）・能力順位 13.36/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 41.7%（同じ31Rの実績 19.8%）／券種別 EXACTA 7点 PFS 24.3%／TRIFECTA 8点 PFS 105.0%／TRIO 163点 PFS 18.4%（返還 600円・2R、返還後の有効投資 15,700円で PFS 19.1%）／WIDE 56点 PFS 11.8%（返還 300円・2R、返還後の有効投資 5,300円で PFS 12.5%）／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 12.8% 的中赤字 2/3／SOLID 11R PFS 23.1% 的中赤字 2/2／UNKNOWN 1R PFS 147.1% 的中赤字 0/1／市場ミラーとの差 30R：実績 15.9% − ミラー 55.9% = Δ -40.0pt（95%区間 -88.6〜-0.3、最高1R除き -49.4pt）／市場ミラー対象外 1/31R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）31R：PARTIAL 30R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 31R、NO_PRE_RACE_ODDS_WIDE 28R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）7R・着順まで的中 5R／的中 13R のうち的中赤字 9R／損益分岐の倍率 平均 58.6倍／同じ点数を無作為に選んだ場合の期待PFS 63.5%（同じ31Rの実績 143.9%）／券種別 EXACTA 478点 PFS 205.2%（返還 700円・1R、返還後の有効投資 47,100円で PFS 208.3%）／TRIFECTA 1359点 PFS 124.2%（返還 3,600円・1R、返還後の有効投資 132,300円で PFS 127.6%）／TRIO 23点 PFS 31.3%（返還 100円・1R、返還後の有効投資 2,200円で PFS 32.7%）／荒れ度（発走前・1番人気オッズ）MID 19R PFS 228.2% 的中赤字 4/8／SOLID 11R PFS 4.2% 的中赤字 4/4／UNKNOWN 1R PFS 81.3% 的中赤字 1/1／市場ミラーとの差 30R：実績 146.0% − ミラー 35.8% = Δ 110.1pt（95%区間 -36.5〜379.9、最高1R除き -15.9pt）／市場ミラー対象外 1/31R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）31R：PARTIAL 30R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 31R、NO_PRE_RACE_ODDS_TRIFECTA 31R）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 7／予算で削除 0／予想で除外 28／未生成・券種なし 58／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 18／予算で削除 8／予想で除外 39／未生成・券種なし 28／役割馬の行き先 {'BUDGET_COMPRESSED': 84, 'PURCHASED': 238}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 28R、2着が P2 役割 1R）：STATIC 1/3（平均2.33位）／STYLE_COND 1/3（平均2.67位） 救済0・喪失0／MARKET_COND 1/3（平均3.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 15R、2着が P2 役割 11R）：STATIC 13/16（平均3.94位）／STYLE_COND 12/16（平均4.12位） 救済0・喪失1／MARKET_COND 13/15（平均3.93位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 15 | 84,250 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 41,070 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 144,670 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
