# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 15／PAPER PFS 75.9%／正式推薦 PFS 134.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 7, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 5 | 35.7 | 55.9 | {'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| MIZ | 7 | 4.7 | 239.9 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| OHI | 3 | 332.6 | 19.9 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 21／正式試行 21・発走前送信 21／本人確認 0
2. 計算完走：Full29 21／Signed FINAL 21／KRS5000 21／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 75.9%／正式推薦 134.6%／実購入なし
5. Learning：RESULT署名検証 15／学習状態保存 15／前Raceの学習状態を結合した正式Race 21（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 15 | 66.7% | 86.7% | 66.7% | 6.7% | 26.7% | 13.3% | 26.7% | 1.8 |
| 正式推薦 | 15 | 40.0% | 73.3% | 73.3% | 73.3% | 100.0% | 93.3% | 40.0% | 1.73 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中66.7%（無作為10.6%、差+56.0）／P2 平均1.0頭 的中6.7%（無作為10.6%、差-4.0）／P3 平均1.0頭 的中26.7%（無作為10.6%、差+16.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中73.3%（無作為31.9%、差+41.4）／P2 平均6.0頭 的中73.3%（無作為63.8%、差+9.5）／P3 平均9.93頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.07/40（選択性補正込み）・能力順位 14.78/20（15R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.28/40（選択性補正込み）・能力順位 14.05/20（15R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（9.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 22.8%（同じ15Rの実績 75.9%）／券種別 EXACTA 6点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 77点 PFS 110.9%／WIDE 26点 PFS 36.5%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 37.6% 的中赤字 2/3／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 5R PFS 12.1% 的中赤字 1/1／市場ミラーとの差 15R：実績 75.9% − ミラー 55.4% = Δ 20.6pt（95%区間 -70.7〜143.8、最高1R除き -29.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（15R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 25.2%（同じ15Rの実績 134.6%）／券種別 EXACTA 285点 PFS 93.0%／TRIFECTA 615点 PFS 153.8%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 273.1% 的中赤字 2/4／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 5R PFS 12.6% 的中赤字 4/4／市場ミラーとの差 15R：実績 134.6% − ミラー 38.2% = Δ 96.4pt（95%区間 -38.7〜330.5、最高1R除き -14.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 4／予算で削除 0／予想で除外 15／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 45}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 15／予算で削除 4／予想で除外 11／未生成・券種なし 15／役割馬の行き先 {'BUDGET_COMPRESSED': 36, 'PURCHASED': 113}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 5R、2着が P2 役割 1R）：STATIC 1/10（平均3.7位）／STYLE_COND 1/10（平均3.5位） 救済0・喪失0／MARKET_COND 2/10（平均3.1位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 4R、2着が P2 役割 9R）：STATIC 9/11（平均3.45位）／STYLE_COND 9/11（平均3.45位） 救済0・喪失0／MARKET_COND 10/11（平均2.55位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 8 | 38,380 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 22,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 15 | 68,380 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
