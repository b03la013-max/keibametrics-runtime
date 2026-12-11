# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 43／PAPER PFS 35.5%／正式推薦 PFS 152.5%
- 第一失敗：{'PREDICTION_ROLE_W': 18, 'CAPITAL_EFFICIENCY': 12, 'NONE': 9, 'PREDICTION_ROLE_P2': 3, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 10 | 26.1 | 43.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| KNZ | 9 | 69.1 | 145.6 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 5} |
| NGY | 12 | 17.4 | 91.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 7, 'TICKET_SELECTION': 1} |
| SON | 12 | 26.6 | 309.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 46／正式試行 46・発走前送信 46（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 46／Signed FINAL 46／KRS5000 46／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 35.5%／正式推薦 152.5%／実購入なし
5. Learning：RESULT署名検証 43／学習状態保存 43／前Raceの学習状態を結合した正式Race 46（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 43 | 32.6% | 65.1% | 32.6% | 27.9% | 14.0% | 14.0% | 25.6% | 1.74 |
| 正式推薦 | 43 | 37.2% | 58.1% | 58.1% | 90.7% | 100.0% | 58.1% | 32.6% | 1.74 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.6%（無作為10.2%、差+22.3）／P2 平均1.0頭 的中27.9%（無作為10.2%、差+17.7）／P3 平均1.0頭 的中14.0%（無作為10.2%、差+3.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.1%（無作為30.6%、差+27.5）／P2 平均6.0頭 的中90.7%（無作為61.3%、差+29.4）／P3 平均10.09頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.7/40（選択性補正込み）・能力順位 14.52/20（43R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.89/40（選択性補正込み）・能力順位 14.27/20（43R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（11.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 2R／的中 20R のうち的中赤字 16R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 30.4%（同じ43Rの実績 35.5%）／券種別 EXACTA 27点 PFS 56.3%／TRIFECTA 56点 PFS 53.0%／TRIO 226点 PFS 21.6%／WIDE 66点 PFS 59.4%／WIN 3点 PFS 40.0%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 17.7% 的中赤字 4/5／SOLID 21R PFS 52.2% 的中赤字 12/15／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 42R：実績 37.0% − ミラー 54.0% = Δ -16.9pt（95%区間 -57.4〜20.6、最高1R除き -29.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（43R）／組だけ的中（三連単は外れ）1R・着順まで的中 14R／的中 21R のうち的中赤字 12R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 44.3%（同じ43Rの実績 152.5%）／券種別 EXACTA 520点 PFS 110.9%／TRIFECTA 770点 PFS 180.6%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 48.3% 的中赤字 2/5／SOLID 21R PFS 264.0% 的中赤字 10/16／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 42R：実績 156.1% − ミラー 57.0% = Δ 99.2pt（95%区間 -30.4〜294.2、最高1R除き 19.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 18／予算で削除 0／予想で除外 42／未生成・券種なし 69／役割馬の行き先 {'PURCHASED': 129}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 35／予算で削除 12／予想で除外 42／未生成・券種なし 40／役割馬の行き先 {'BUDGET_COMPRESSED': 176, 'PURCHASED': 258}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 29R、2着が P2 役割 5R）：STATIC 5/14（平均3.14位）／STYLE_COND 5/14（平均3.07位） 救済0・喪失0／MARKET_COND 8/14（平均3.14位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 25R／W外 18R、2着が P2 役割 22R）：STATIC 23/25（平均2.96位）／STYLE_COND 23/25（平均3.08位） 救済0・喪失0／MARKET_COND 23/25（平均3.12位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 18 | 54,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 12 | 25,170 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 43 | 91,170 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
