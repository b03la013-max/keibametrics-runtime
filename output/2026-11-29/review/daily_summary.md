# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 14／PAPER PFS 18.8%／正式推薦 PFS 50.0%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 4 | 17.6 | 0.0 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2} |
| KOC | 2 | 18.5 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 7 | 3.7 | 80.9 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2} |
| SAG | 1 | 134.3 | 133.8 | {'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 20／正式試行 20・発走前送信 20／本人確認 0
2. 計算完走：Full29 20／Signed FINAL 20／KRS5000 20／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 18.8%／正式推薦 50.0%／実購入なし
5. Learning：RESULT署名検証 14／学習状態保存 14／前Raceの学習状態を結合した正式Race 20（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '100R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 14 | 14.3% | 64.3% | 14.3% | 0.0% | 14.3% | 0.0% | 14.3% | 1.43 |
| 正式推薦 | 14 | 21.4% | 35.7% | 35.7% | 64.3% | 100.0% | 85.7% | 21.4% | 1.21 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中14.3%（無作為10.6%、差+3.7）／P2 平均1.0頭 的中0.0%（無作為10.6%、差-10.6）／P3 平均1.0頭 的中14.3%（無作為10.6%、差+3.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中35.7%（無作為31.8%、差+3.9）／P2 平均5.93頭 的中64.3%（無作為62.2%、差+2.1）／P3 平均9.86頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 9.79/40（選択性補正込み）・能力順位 12.96/20（14R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.58/40（選択性補正込み）・能力順位 11.07/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 4R のうち的中赤字 3R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 28.5%（同じ14Rの実績 18.8%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 72点 PFS 18.3%／WIDE 25点 PFS 22.4%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 23.1% 的中赤字 1/2／OPEN 1R PFS 63.8% 的中赤字 1/1／SOLID 6R PFS 4.6% 的中赤字 1/1／市場ミラーとの差 14R：実績 18.8% − ミラー 44.9% = Δ -26.1pt（95%区間 -54.6〜1.2、最高1R除き -33.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）4R・着順まで的中 3R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 59.9倍／同じ点数を無作為に選んだ場合の期待PFS 29.6%（同じ14Rの実績 50.0%）／券種別 EXACTA 252点 PFS 23.4%／TRIFECTA 587点 PFS 61.5%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 33.3% 的中赤字 2/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 6R PFS 78.1% 的中赤字 1/2／市場ミラーとの差 14R：実績 50.0% − ミラー 19.5% = Δ 30.5pt（95%区間 -19.1〜107.3、最高1R除き -2.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 2／予算で削除 0／予想で除外 13／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 42}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 7／予算で削除 2／予想で除外 20／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 109, 'BUDGET_COMPRESSED': 29}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 12R、2着が P2 役割 0R）：STATIC 0/2（平均5.5位）／STYLE_COND 0/2（平均5.5位） 救済0・喪失0／MARKET_COND 1/2（平均4.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 9R、2着が P2 役割 2R）：STATIC 4/5（平均5.4位）／STYLE_COND 3/5（平均5.6位） 救済0・喪失1／MARKET_COND 4/5（平均4.2位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 41,540 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 11,700 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 14 | 65,600 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
