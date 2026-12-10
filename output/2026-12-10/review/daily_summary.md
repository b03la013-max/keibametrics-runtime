# 地方版 2026-12-10 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 45.0%／正式推薦 PFS 64.2%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 4 | 64.6 | 110.2 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| NGY | 4 | 39.6 | 71.5 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 11 | 37.9 | 44.9 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 24／正式試行 24・発走前送信 24（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 45.0%／正式推薦 64.2%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 26.3% | 52.6% | 26.3% | 31.6% | 15.8% | 10.5% | 26.3% | 1.58 |
| 正式推薦 | 19 | 21.1% | 52.6% | 52.6% | 78.9% | 100.0% | 52.6% | 21.1% | 1.37 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.3%（無作為9.8%、差+16.6）／P2 平均1.0頭 的中31.6%（無作為9.8%、差+21.8）／P3 平均1.0頭 的中15.8%（無作為9.8%、差+6.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中52.6%（無作為29.3%、差+23.4）／P2 平均6.0頭 的中78.9%（無作為58.5%、差+20.4）／P3 平均10.53頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.79/40（選択性補正込み）・能力順位 14.07/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.22/40（選択性補正込み）・能力順位 12.97/20（19R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,100円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 6R のうち的中赤字 1R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 76.9%（同じ19Rの実績 45.0%）／券種別 EXACTA 8点 PFS 32.5%／TRIFECTA 16点 PFS 38.1%／TRIO 97点 PFS 37.2%／WIDE 32点 PFS 76.6%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 91.0% 的中赤字 0/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 25.0% 的中赤字 1/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 18R：実績 47.1% − ミラー 52.6% = Δ -5.4pt（95%区間 -38.8〜32.3、最高1R除き -17.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（19R）／組だけ的中（三連単は外れ）1R・着順まで的中 4R／的中 8R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 77.4%（同じ19Rの実績 64.2%）／券種別 EXACTA 230点 PFS 81.8%／TRIFECTA 340点 PFS 52.4%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 107.3% 的中赤字 2/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 47.0% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 18R：実績 67.8% − ミラー 50.3% = Δ 17.5pt（95%区間 -14.8〜62.0、最高1R除き 18.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 7／予算で削除 0／予想で除外 17／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 12／予算で削除 4／予想で除外 22／未生成・券種なし 19／役割馬の行き先 {'BUDGET_COMPRESSED': 86, 'PURCHASED': 114}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 14R、2着が P2 役割 2R）：STATIC 2/5（平均2.6位）／STYLE_COND 2/5（平均2.6位） 救済0・喪失0／MARKET_COND 2/5（平均2.6位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 9R、2着が P2 役割 8R）：STATIC 9/10（平均2.9位）／STYLE_COND 8/10（平均3.0位） 救済0・喪失1／MARKET_COND 9/10（平均2.8位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 27,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 7,160 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 40,160 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
