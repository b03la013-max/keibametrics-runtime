# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 119.7%／正式推薦 PFS 58.0%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_P2': 7, 'PREDICTION_ROLE_W': 9}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 102.1 | 52.2 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 2} |
| OHI | 6 | 214.7 | 155.7 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 4} |
| SON | 12 | 94.4 | 15.1 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 119.7%／正式推薦 58.0%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 50.0% | 70.0% | 50.0% | 30.0% | 16.7% | 10.0% | 40.0% | 1.67 |
| 正式推薦 | 30 | 46.7% | 70.0% | 70.0% | 73.3% | 100.0% | 90.0% | 36.7% | 1.53 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為10.2%、差+39.8）／P2 平均1.0頭 的中30.0%（無作為10.2%、差+19.8）／P3 平均1.0頭 的中16.7%（無作為10.2%、差+6.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中70.0%（無作為30.7%、差+39.3）／P2 平均5.97頭 的中73.3%（無作為60.8%、差+12.6）／P3 平均10.2頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.57/40（選択性補正込み）・能力順位 14.17/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.23/40（選択性補正込み）・能力順位 13.75/20（30R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（5.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）12R・着順まで的中 0R／的中 19R のうち的中赤字 11R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 35.2%（同じ30Rの実績 119.7%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 156点 PFS 139.0%／WIDE 53点 PFS 90.0%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 195.4% 的中赤字 2/6／OPEN 2R PFS 115.0% 的中赤字 0/1／SOLID 15R PFS 82.6% 的中赤字 8/11／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 26R：実績 124.7% − ミラー 61.3% = Δ 63.4pt（95%区間 -31.4〜175.8、最高1R除き 29.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（30R）／組だけ的中（三連単は外れ）5R・着順まで的中 11R／的中 20R のうち的中赤字 15R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 19.2%（同じ30Rの実績 58.0%）／券種別 EXACTA 540点 PFS 48.0%／TRIFECTA 1259点 PFS 62.3%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 95.0% 的中赤字 6/7／OPEN 2R PFS 3.0% 的中赤字 1/1／SOLID 15R PFS 38.0% 的中赤字 8/11／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 26R：実績 58.7% − ミラー 36.6% = Δ 22.1pt（95%区間 -16.7〜85.8、最高1R除き -4.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 14／予算で削除 0／予想で除外 21／未生成・券種なし 55／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 30／予算で削除 8／予想で除外 25／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 229, 'BUDGET_COMPRESSED': 77}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 15R、2着が P2 役割 7R）：STATIC 7/15（平均2.93位）／STYLE_COND 6/15（平均2.93位） 救済0・喪失1／MARKET_COND 4/14（平均2.14位） 救済1・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 9R、2着が P2 役割 14R）：STATIC 17/21（平均3.86位）／STYLE_COND 17/21（平均3.86位） 救済0・喪失0／MARKET_COND 18/18（平均2.67位） 救済3・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 15 | 66,490 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 41,280 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 126,490 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 10,510 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
