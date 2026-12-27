# 地方版 2026-12-27 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 20／PAPER PFS 19.4%／正式推薦 PFS 76.3%
- 第一失敗：{'NONE': 4, 'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 4 | 68.2 | 200.5 | {'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 3.8 | 60.3 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| SAG | 4 | 19.7 | 0.0 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 33R／PAPER発走前送信 24／正式試行 24・発走前送信 24（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 19.4%／正式推薦 76.3%／実購入なし
5. Learning：RESULT署名検証 20／学習状態保存 20／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 20 | 20.0% | 60.0% | 20.0% | 15.0% | 10.0% | 0.0% | 10.0% | 1.3 |
| 正式推薦 | 20 | 45.0% | 60.0% | 60.0% | 55.0% | 100.0% | 65.0% | 30.0% | 1.4 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中20.0%（無作為9.3%、差+10.7）／P2 平均1.0頭 的中15.0%（無作為9.3%、差+5.7）／P3 平均1.0頭 的中10.0%（無作為9.3%、差+0.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為27.9%、差+32.1）／P2 平均6.0頭 的中55.0%（無作為55.7%、差-0.7）／P3 平均10.95頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.65/40（選択性補正込み）・能力順位 13.33/20（20R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.96/40（選択性補正込み）・能力順位 13.9/20（20R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 7.2倍／同じ点数を無作為に選んだ場合の期待PFS 60.5%（同じ20Rの実績 19.4%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 104点 PFS 14.8%／WIDE 38点 PFS 33.4%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 13.3% 的中赤字 0/1／OPEN 2R PFS 13.8% 的中赤字 1/1／SOLID 5R PFS 40.9% 的中赤字 2/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 19R：実績 20.4% − ミラー 62.2% = Δ -41.8pt（95%区間 -125.4〜13.6、最高1R除き -41.2pt）／市場ミラー対象外 1/20R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）20R：PARTIAL 19R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIO 20R、NO_PRE_RACE_ODDS_WIDE 19R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 11,600円（9.7%）／保護層の資金比率 0.0（20R）／組だけ的中（三連単は外れ）4R・着順まで的中 6R／的中 8R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 41.4%（同じ20Rの実績 76.3%）／券種別 EXACTA 324点 PFS 44.4%／TRIFECTA 828点 PFS 79.5%／TRIO 48点 PFS 236.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 23.1% 的中赤字 2/3／OPEN 2R PFS 51.7% 的中赤字 0/1／SOLID 5R PFS 226.1% 的中赤字 1/3／UNKNOWN 1R PFS 14.5% 的中赤字 1/1／市場ミラーとの差 19R：実績 79.5% − ミラー 74.2% = Δ 5.4pt（95%区間 -140.7〜113.9、最高1R除き -27.3pt）／市場ミラー対象外 1/20R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）20R：PARTIAL 15R・UNKNOWN 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 20R、NO_PRE_RACE_ODDS_TRIFECTA 20R、NO_PRE_RACE_ODDS_TRIO 4R）
- PAPER 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 2／予算で削除 0／予想で除外 19／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 60}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 16／予算で削除 3／予想で除外 25／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 147, 'BUDGET_COMPRESSED': 72}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 16R、2着が P2 役割 1R）：STATIC 1/4（平均6.25位）／STYLE_COND 1/4（平均6.0位） 救済0・喪失0／MARKET_COND 2/4（平均2.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 8R、2着が P2 役割 7R）：STATIC 7/12（平均4.5位）／STYLE_COND 8/12（平均4.58位） 救済1・喪失0／MARKET_COND 8/11（平均4.36位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 46,160 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 12,910 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 20 | 84,910 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
