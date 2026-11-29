# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 35／PAPER PFS 44.5%／正式推薦 PFS 46.2%
- 第一失敗：{'PREDICTION_ROLE_W': 13, 'PREDICTION_ROLE_P2': 7, 'CAPITAL_EFFICIENCY': 12, 'NONE': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 76.6 | 29.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2} |
| KOC | 7 | 50.0 | 14.8 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 3} |
| MIZ | 12 | 4.1 | 79.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 7 | 67.1 | 41.0 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 39／正式試行 39・発走前送信 39／本人確認 0
2. 計算完走：Full29 39／Signed FINAL 39／KRS5000 39／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 44.5%／正式推薦 46.2%／実購入なし
5. Learning：RESULT署名検証 35／学習状態保存 35／前Raceの学習状態を結合した正式Race 39（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 35 | 25.7% | 68.6% | 25.7% | 2.9% | 14.3% | 0.0% | 25.7% | 1.51 |
| 正式推薦 | 35 | 40.0% | 62.9% | 62.9% | 74.3% | 100.0% | 94.3% | 31.4% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中25.7%（無作為10.1%、差+15.6）／P2 平均1.0頭 的中2.9%（無作為10.1%、差-7.3）／P3 平均1.0頭 的中14.3%（無作為10.1%、差+4.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.9%（無作為30.4%、差+32.5）／P2 平均5.97頭 的中74.3%（無作為60.1%、差+14.2）／P3 平均10.17頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.34/40（選択性補正込み）・能力順位 13.71/20（35R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.65/40（選択性補正込み）・能力順位 13.06/20（35R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 0R／的中 16R のうち的中赤字 9R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 76.5%（同じ35Rの実績 44.5%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 179点 PFS 42.0%／WIDE 67点 PFS 53.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 19.5% 的中赤字 3/4／OPEN 2R PFS 34.0% 的中赤字 1/1／SOLID 18R PFS 67.4% 的中赤字 5/11／市場ミラーとの差 35R：実績 44.5% − ミラー 36.9% = Δ 7.6pt（95%区間 -14.1〜30.8、最高1R除き 7.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（35R）／組だけ的中（三連単は外れ）8R・着順まで的中 11R／的中 22R のうち的中赤字 16R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 139.3%（同じ35Rの実績 46.2%）／券種別 EXACTA 621点 PFS 67.5%／TRIFECTA 1478点 PFS 37.2%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 39.3% 的中赤字 6/9／OPEN 2R PFS 76.0% 的中赤字 0/1／SOLID 18R PFS 48.6% 的中赤字 10/12／市場ミラーとの差 35R：実績 46.2% − ミラー 29.6% = Δ 16.5pt（95%区間 -7.8〜50.2、最高1R除き 3.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 9／予算で削除 0／予想で除外 27／未生成・券種なし 69／役割馬の行き先 {'PURCHASED': 105}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 32／予算で削除 9／予想で除外 31／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 271, 'BUDGET_COMPRESSED': 85}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 26R、2着が P2 役割 1R）：STATIC 1/9（平均4.0位）／STYLE_COND 1/9（平均4.0位） 救済0・喪失0／MARKET_COND 4/9（平均2.89位） 救済4・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 13R、2着が P2 役割 15R）：STATIC 18/22（平均4.14位）／STYLE_COND 17/22（平均4.0位） 救済0・喪失1／MARKET_COND 19/22（平均3.77位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 16 | 64,520 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 56,980 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 35 | 142,420 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
