# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 18／PAPER PFS 50.1%／正式推薦 PFS 39.2%
- 第一失敗：{'PREDICTION_ROLE_P2': 5, 'NONE': 2, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 8.3 | 78.9 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1} |
| MIZ | 10 | 77.7 | 39.6 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| NGY | 3 | 0.0 | 10.3 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 2} |
| SAG | 2 | 40.9 | 21.5 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 26／正式試行 26・発走前送信 26（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 26／Signed FINAL 26／KRS5000 26／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 50.1%／正式推薦 39.2%／実購入なし
5. Learning：RESULT署名検証 18／学習状態保存 18／前Raceの学習状態を結合した正式Race 26（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 27.8% | 72.2% | 27.8% | 11.1% | 16.7% | 11.1% | 22.2% | 1.72 |
| 正式推薦 | 18 | 44.4% | 72.2% | 72.2% | 72.2% | 100.0% | 83.3% | 33.3% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.8%（無作為9.4%、差+18.4）／P2 平均1.0頭 的中11.1%（無作為9.4%、差+1.7）／P3 平均1.0頭 的中16.7%（無作為9.4%、差+7.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中72.2%（無作為28.2%、差+44.0）／P2 平均6.0頭 的中72.2%（無作為56.4%、差+15.8）／P3 平均10.72頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.5/40（選択性補正込み）・能力順位 14.58/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.33/40（選択性補正込み）・能力順位 14.12/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（8.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 7R のうち的中赤字 4R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 71.8%（同じ18Rの実績 50.1%）／券種別 EXACTA 10点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 92点 PFS 59.9%／WIDE 28点 PFS 61.4%／WIN 2点 PFS 95.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 32.9% 的中赤字 2/3／SOLID 9R PFS 66.8% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 17R：実績 52.6% − ミラー 159.7% = Δ -107.1pt（95%区間 -332.2〜42.6、最高1R除き -153.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）4R・着順まで的中 6R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 54.7%（同じ18Rの実績 39.2%）／券種別 EXACTA 297点 PFS 39.3%／TRIFECTA 783点 PFS 39.2%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 36.3% 的中赤字 3/4／SOLID 9R PFS 46.3% 的中赤字 5/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 17R：実績 41.6% − ミラー 64.9% = Δ -23.3pt（95%区間 -79.8〜15.2、最高1R除き -24.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 4／予算で削除 0／予想で除外 20／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 15／予算で削除 4／予想で除外 18／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 134, 'BUDGET_COMPRESSED': 59}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 13R、2着が P2 役割 0R）：STATIC 0/5（平均3.0位）／STYLE_COND 0/5（平均3.2位） 救済0・喪失0／MARKET_COND 3/5（平均3.0位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 5R、2着が P2 役割 8R）：STATIC 11/13（平均3.77位）／STYLE_COND 10/13（平均3.69位） 救済0・喪失1／MARKET_COND 11/12（平均2.5位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 8 | 27,270 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 20,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 75,270 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
