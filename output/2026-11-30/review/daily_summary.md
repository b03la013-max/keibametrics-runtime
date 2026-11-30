# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 99.9%／正式推薦 PFS 165.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 4 | 56.1 | 64.0 | {'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| MIZ | 6 | 5.3 | 278.2 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| OHI | 2 | 478.1 | 29.8 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 18／正式試行 18・発走前送信 18／本人確認 0
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 99.9%／正式推薦 165.4%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 75.0% | 83.3% | 75.0% | 8.3% | 25.0% | 8.3% | 33.3% | 1.83 |
| 正式推薦 | 12 | 41.7% | 75.0% | 75.0% | 66.7% | 100.0% | 91.7% | 41.7% | 1.75 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中75.0%（無作為10.7%、差+64.3）／P2 平均1.0頭 的中8.3%（無作為10.7%、差-2.4）／P3 平均1.0頭 的中25.0%（無作為10.7%、差+14.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中75.0%（無作為32.2%、差+42.8）／P2 平均6.0頭 的中66.7%（無作為64.3%、差+2.3）／P3 平均9.83頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 19.58/40（選択性補正込み）・能力順位 14.81/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.95/40（選択性補正込み）・能力順位 14.02/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（6.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 26.1%（同じ12Rの実績 99.9%）／券種別 EXACTA 3点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 62点 PFS 137.7%／WIDE 22点 PFS 43.2%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 43.8% 的中赤字 2/3／OPEN 2R PFS 438.1% 的中赤字 0/1／SOLID 4R PFS 17.3% 的中赤字 1/1／市場ミラーとの差 12R：実績 99.9% − ミラー 66.4% = Δ 33.5pt（95%区間 -94.9〜188.0、最高1R除き -32.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）2R・着順まで的中 5R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 27.6%（同じ12Rの実績 165.4%）／券種別 EXACTA 228点 PFS 111.8%／TRIFECTA 492点 PFS 190.2%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 318.6% 的中赤字 2/4／OPEN 2R PFS 16.8% 的中赤字 1/1／SOLID 4R PFS 9.9% 的中赤字 3/3／市場ミラーとの差 12R：実績 165.4% − ミラー 44.9% = Δ 120.5pt（95%区間 -47.6〜412.3、最高1R除き -18.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 4／予算で削除 0／予想で除外 10／未生成・券種なし 22／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 12／予算で削除 3／予想で除外 9／未生成・券種なし 12／役割馬の行き先 {'BUDGET_COMPRESSED': 28, 'PURCHASED': 90}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 3R、2着が P2 役割 1R）：STATIC 1/9（平均3.67位）／STYLE_COND 1/9（平均3.44位） 救済0・喪失0／MARKET_COND 2/9（平均3.11位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 3R、2着が P2 役割 7R）：STATIC 7/9（平均3.56位）／STYLE_COND 7/9（平均3.44位） 救済0・喪失0／MARKET_COND 8/9（平均2.56位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 6 | 28,390 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 16,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 52,390 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
