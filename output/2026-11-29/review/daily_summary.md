# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 29／PAPER PFS 36.4%／正式推薦 PFS 46.3%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 9, 'NONE': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 7 | 75.0 | 36.1 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2} |
| KOC | 6 | 38.0 | 11.6 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |
| MIZ | 11 | 4.4 | 75.6 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 5 | 50.5 | 37.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 36／正式試行 36・発走前送信 36／本人確認 0
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 36.4%／正式推薦 46.3%／実購入なし
5. Learning：RESULT署名検証 29／学習状態保存 29／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 29 | 17.2% | 65.5% | 17.2% | 3.4% | 13.8% | 0.0% | 20.7% | 1.48 |
| 正式推薦 | 29 | 31.0% | 58.6% | 58.6% | 75.9% | 100.0% | 93.1% | 31.0% | 1.38 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中17.2%（無作為10.1%、差+7.1）／P2 平均1.0頭 的中3.4%（無作為10.1%、差-6.7）／P3 平均1.0頭 的中13.8%（無作為10.1%、差+3.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.6%（無作為30.4%、差+28.2）／P2 平均5.97頭 的中75.9%（無作為60.2%、差+15.7）／P3 平均10.17頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.24/40（選択性補正込み）・能力順位 13.47/20（29R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.16/40（選択性補正込み）・能力順位 12.68/20（29R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 11R のうち的中赤字 6R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 86.1%（同じ29Rの実績 36.4%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 149点 PFS 35.4%／WIDE 55点 PFS 40.9%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 15.6% 的中赤字 2/3／OPEN 2R PFS 34.0% 的中赤字 1/1／SOLID 14R PFS 57.1% 的中赤字 3/7／市場ミラーとの差 29R：実績 36.4% − ミラー 36.5% = Δ -0.1pt（95%区間 -21.1〜21.3、最高1R除き -0.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（29R）／組だけ的中（三連単は外れ）6R・着順まで的中 9R／的中 18R のうち的中赤字 13R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 165.3%（同じ29Rの実績 46.3%）／券種別 EXACTA 516点 PFS 62.7%／TRIFECTA 1223点 PFS 39.4%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 34.6% 的中赤字 5/7／OPEN 2R PFS 76.0% 的中赤字 0/1／SOLID 14R PFS 53.0% 的中赤字 8/10／市場ミラーとの差 29R：実績 46.3% − ミラー 27.1% = Δ 19.2pt（95%区間 -9.5〜57.7、最高1R除き 3.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 6／予算で削除 0／予想で除外 24／未生成・券種なし 57／役割馬の行き先 {'PURCHASED': 87}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 26／予算で削除 7／予想で除外 26／未生成・券種なし 28／役割馬の行き先 {'PURCHASED': 225, 'BUDGET_COMPRESSED': 70}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 24R、2着が P2 役割 1R）：STATIC 1/5（平均3.8位）／STYLE_COND 1/5（平均4.0位） 救済0・喪失0／MARKET_COND 2/5（平均3.2位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 12R、2着が P2 役割 12R）：STATIC 14/17（平均4.06位）／STYLE_COND 13/17（平均4.0位） 救済0・喪失1／MARKET_COND 14/17（平均4.24位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 55,330 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 56,980 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 29 | 121,230 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
