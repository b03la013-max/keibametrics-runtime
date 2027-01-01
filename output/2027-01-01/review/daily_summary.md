# 地方版 2027-01-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 36.7%／正式推薦 PFS 45.3%
- 第一失敗：{'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 9, 'NONE': 4, 'TICKET_SELECTION': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 12 | 55.7 | 38.4 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| KOC | 9 | 36.0 | 44.2 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 3, 'NONE': 2} |
| NGY | 10 | 11.7 | 54.4 | {'TICKET_SELECTION': 2, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 35／正式試行 35・発走前送信 35（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 36.7%／正式推薦 45.3%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 22.6% | 64.5% | 22.6% | 9.7% | 9.7% | 6.5% | 19.4% | 1.42 |
| 正式推薦 | 31 | 29.0% | 64.5% | 64.5% | 71.0% | 100.0% | 71.0% | 32.3% | 1.48 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中22.6%（無作為9.3%、差+13.3）／P2 平均1.0頭 的中9.7%（無作為9.3%、差+0.4）／P3 平均1.0頭 的中9.7%（無作為9.3%、差+0.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.5%（無作為27.8%、差+36.7）／P2 平均6.0頭 的中71.0%（無作為55.6%、差+15.4）／P3 平均10.94頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.19/40（選択性補正込み）・能力順位 13.8/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.06/40（選択性補正込み）・能力順位 13.64/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 166.6%（同じ31Rの実績 36.7%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 163点 PFS 34.3%／WIDE 54点 PFS 63.5%／WIN 1点 PFS 270.0%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 51.8% 的中赤字 3/6／OPEN 1R PFS 57.1% 的中赤字 1/1／SOLID 13R PFS 19.2% 的中赤字 3/4／市場ミラーとの差 31R：実績 36.7% − ミラー 93.4% = Δ -56.6pt（95%区間 -117.8〜1.1、最高1R除き -70.5pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）31R：COMPUTED 4R・PARTIAL 27R、Q_min 平均 0.0・回収割れの決着を含む 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_TRIO 2R、NO_PRE_RACE_ODDS_WIDE 27R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）7R・着順まで的中 10R／的中 15R のうち的中赤字 10R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 122.2%（同じ31Rの実績 45.3%）／券種別 EXACTA 491点 PFS 49.8%／TRIFECTA 1357点 PFS 44.0%／TRIO 12点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 49.8% 的中赤字 4/7／OPEN 1R PFS 26.3% 的中赤字 1/1／SOLID 13R PFS 40.7% 的中赤字 5/7／市場ミラーとの差 31R：実績 45.3% − ミラー 47.4% = Δ -2.1pt（95%区間 -54.8〜45.5、最高1R除き -12.7pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）31R：COMPUTED 29R・PARTIAL 2R、Q_min 平均 0.0・回収割れの決着を含む 29R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 1R）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 6／予算で削除 0／予想で除外 32／未生成・券種なし 55／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 25／予算で削除 9／予想で除外 29／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 258, 'BUDGET_COMPRESSED': 81}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 24R、2着が P2 役割 3R）：STATIC 3/7（平均3.57位）／STYLE_COND 2/7（平均3.86位） 救済0・喪失1／MARKET_COND 3/7（平均2.86位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 11R、2着が P2 役割 15R）：STATIC 18/20（平均3.35位）／STYLE_COND 18/20（平均3.4位） 救済0・喪失0／MARKET_COND 19/20（平均3.25位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 60,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 40,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 29,570 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 136,440 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
