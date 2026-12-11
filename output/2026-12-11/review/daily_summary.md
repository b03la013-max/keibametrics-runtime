# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 26.0%／正式推薦 PFS 178.3%
- 第一失敗：{'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 9, 'NONE': 6, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 5 | 29.2 | 85.1 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 2, 'NONE': 1} |
| KNZ | 5 | 36.0 | 60.7 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 4} |
| NGY | 9 | 15.0 | 120.9 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 5, 'TICKET_SELECTION': 1} |
| SON | 12 | 26.6 | 309.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 26.0%／正式推薦 178.3%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 29.0% | 61.3% | 29.0% | 29.0% | 6.5% | 9.7% | 22.6% | 1.68 |
| 正式推薦 | 31 | 35.5% | 58.1% | 58.1% | 90.3% | 100.0% | 58.1% | 32.3% | 1.71 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.0%（無作為10.5%、差+18.6）／P2 平均1.0頭 的中29.0%（無作為10.5%、差+18.6）／P3 平均1.0頭 的中6.5%（無作為10.5%、差-4.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.1%（無作為31.4%、差+26.6）／P2 平均6.0頭 的中90.3%（無作為62.9%、差+27.4）／P3 平均9.81頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.65/40（選択性補正込み）・能力順位 14.46/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.71/40（選択性補正込み）・能力順位 14.2/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（11.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 16R のうち的中赤字 14R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 33.5%（同じ31Rの実績 26.0%）／券種別 EXACTA 19点 PFS 29.5%／TRIFECTA 40点 PFS 0.0%／TRIO 164点 PFS 17.1%／WIDE 48点 PFS 77.7%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 21.3% 的中赤字 3/4／SOLID 16R PFS 32.1% 的中赤字 11/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 30R：実績 27.6% − ミラー 34.7% = Δ -7.1pt（95%区間 -35.6〜17.6、最高1R除き -12.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）1R・着順まで的中 10R／的中 15R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 54.8%（同じ31Rの実績 178.3%）／券種別 EXACTA 372点 PFS 144.2%／TRIFECTA 558点 PFS 201.1%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 43.1% 的中赤字 2/4／SOLID 16R PFS 307.8% 的中赤字 7/11／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 30R：実績 184.3% − ミラー 58.2% = Δ 126.1pt（95%区間 -34.9〜381.2、最高1R除き 14.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 9／予算で削除 0／予想で除外 34／未生成・券種なし 50／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 25／予算で削除 9／予想で除外 30／未生成・券種なし 29／役割馬の行き先 {'BUDGET_COMPRESSED': 118, 'PURCHASED': 186}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 22R、2着が P2 役割 4R）：STATIC 4/9（平均3.0位）／STYLE_COND 4/9（平均2.78位） 救済0・喪失0／MARKET_COND 5/9（平均2.89位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 13R、2着が P2 役割 16R）：STATIC 17/18（平均2.89位）／STYLE_COND 17/18（平均3.06位） 救済0・喪失0／MARKET_COND 17/18（平均2.78位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 13 | 39,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 17,420 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 65,420 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
