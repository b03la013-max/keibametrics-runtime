# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 27／PAPER PFS 128.5%／正式推薦 PFS 45.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 11, 'NONE': 1, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 8 | 136.8 | 17.1 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4} |
| MIZ | 12 | 177.6 | 67.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |
| OHI | 7 | 31.7 | 37.7 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 30／正式試行 30・発走前送信 30／本人確認 0
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 128.5%／正式推薦 45.0%／実購入なし
5. Learning：RESULT署名検証 27／学習状態保存 27／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 27 | 33.3% | 63.0% | 33.3% | 14.8% | 14.8% | 11.1% | 33.3% | 1.52 |
| 正式推薦 | 27 | 33.3% | 59.3% | 59.3% | 85.2% | 100.0% | 81.5% | 22.2% | 1.41 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.7%、差+23.6）／P2 平均1.0頭 的中14.8%（無作為9.7%、差+5.1）／P3 平均1.0頭 的中14.8%（無作為9.7%、差+5.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.3%（無作為29.1%、差+30.2）／P2 平均6.0頭 的中85.2%（無作為58.2%、差+27.0）／P3 平均10.56頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.0/40（選択性補正込み）・能力順位 13.93/20（27R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.0/40（選択性補正込み）・能力順位 13.12/20（27R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（12.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 2R／的中 14R のうち的中赤字 9R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 49.5%（同じ27Rの実績 128.5%）／券種別 EXACTA 17点 PFS 82.9%／TRIFECTA 40点 PFS 123.0%／TRIO 137点 PFS 166.4%／WIDE 42点 PFS 31.9%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 220.7% 的中赤字 3/6／SOLID 16R PFS 73.1% 的中赤字 6/8／市場ミラーとの差 27R：実績 128.5% − ミラー 67.4% = Δ 61.1pt（95%区間 -49.2〜200.7、最高1R除き 6.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（27R）／組だけ的中（三連単は外れ）7R・着順まで的中 6R／的中 19R のうち的中赤字 17R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 81.3%（同じ27Rの実績 45.0%）／券種別 EXACTA 513点 PFS 60.5%／TRIFECTA 1107点 PFS 37.8%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 20.3% 的中赤字 8/8／SOLID 16R PFS 61.9% 的中赤字 9/11／市場ミラーとの差 27R：実績 45.0% − ミラー 33.1% = Δ 11.9pt（95%区間 -24.4〜54.7、最高1R除き -3.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 14／予算で削除 0／予想で除外 24／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 81}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 25／予算で削除 12／予想で除外 18／未生成・券種なし 26／役割馬の行き先 {'BUDGET_COMPRESSED': 72, 'PURCHASED': 213}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 18R、2着が P2 役割 3R）：STATIC 3/9（平均1.89位）／STYLE_COND 3/9（平均2.0位） 救済0・喪失0／MARKET_COND 4/9（平均2.67位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 11R、2着が P2 役割 15R）：STATIC 16/16（平均2.81位）／STYLE_COND 16/16（平均2.69位） 救済0・喪失0／MARKET_COND 15/16（平均2.56位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 17 | 71,850 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 53,670 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 27 | 119,850 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
