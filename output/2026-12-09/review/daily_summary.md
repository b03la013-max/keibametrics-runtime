# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 24.8%／正式推薦 PFS 105.1%
- 第一失敗：{'NONE': 8, 'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 4 | 122.9 | 66.5 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 11 | 14.7 | 152.8 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 5 | 0.0 | 43.0 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 11 | 15.7 | 99.7 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 37／正式試行 37・発走前送信 37（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 37／Signed FINAL 37／KRS5000 37／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 24.8%／正式推薦 105.1%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 37（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 29.0% | 58.1% | 29.0% | 16.1% | 22.6% | 9.7% | 19.4% | 1.45 |
| 正式推薦 | 31 | 22.6% | 67.7% | 67.7% | 74.2% | 100.0% | 67.7% | 38.7% | 1.61 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.0%（無作為9.5%、差+19.5）／P2 平均1.0頭 的中16.1%（無作為9.5%、差+6.6）／P3 平均1.0頭 的中22.6%（無作為9.5%、差+13.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.7%（無作為28.6%、差+39.2）／P2 平均6.0頭 的中74.2%（無作為57.1%、差+17.1）／P3 平均10.68頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.03/40（選択性補正込み）・能力順位 13.42/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.18/40（選択性補正込み）・能力順位 13.96/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（9.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 48.7%（同じ31Rの実績 24.8%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 159点 PFS 34.0%／WIDE 48点 PFS 18.1%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 23R PFS 18.3% 的中赤字 3/4／SOLID 6R PFS 56.2% 的中赤字 1/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 29R：実績 28.2% − ミラー 30.4% = Δ -2.1pt（95%区間 -36.3〜32.6、最高1R除き -13.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）4R・着順まで的中 12R／的中 14R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 36.9%（同じ31Rの実績 105.1%）／券種別 EXACTA 465点 PFS 110.1%／TRIFECTA 1395点 PFS 103.4%／荒れ度（発走前・1番人気オッズ）MID 23R PFS 99.3% 的中赤字 6/12／SOLID 6R PFS 162.1% 的中赤字 0/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 29R：実績 112.3% − ミラー 45.3% = Δ 67.1pt（95%区間 -15.9〜165.5、最高1R除き 38.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 6／予算で削除 0／予想で除外 36／未生成・券種なし 51／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 26／予算で削除 3／予想で除外 34／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 231, 'BUDGET_COMPRESSED': 100}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 22R、2着が P2 役割 1R）：STATIC 1/9（平均4.11位）／STYLE_COND 1/9（平均3.89位） 救済0・喪失0／MARKET_COND 3/8（平均3.38位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 10R、2着が P2 役割 14R）：STATIC 17/21（平均3.81位）／STYLE_COND 18/21（平均3.86位） 救済1・喪失0／MARKET_COND 18/20（平均2.7位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 60,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 22,980 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 124,980 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
