# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 42／PAPER PFS 44.4%／正式推薦 PFS 47.1%
- 第一失敗：{'PREDICTION_ROLE_W': 17, 'PREDICTION_ROLE_P2': 7, 'CAPITAL_EFFICIENCY': 14, 'NONE': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 76.6 | 29.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2} |
| KOC | 11 | 59.9 | 27.9 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| MIZ | 12 | 4.1 | 79.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 10 | 47.5 | 44.6 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 44／正式試行 44・発走前送信 44／本人確認 0
2. 計算完走：Full29 44／Signed FINAL 44／KRS5000 44／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 44.4%／正式推薦 47.1%／実購入なし
5. Learning：RESULT署名検証 42／学習状態保存 42／前Raceの学習状態を結合した正式Race 44（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 42 | 26.2% | 64.3% | 26.2% | 4.8% | 14.3% | 0.0% | 23.8% | 1.48 |
| 正式推薦 | 42 | 35.7% | 59.5% | 59.5% | 76.2% | 100.0% | 92.9% | 31.0% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.2%（無作為10.2%、差+16.0）／P2 平均1.0頭 的中4.8%（無作為10.2%、差-5.5）／P3 平均1.0頭 的中14.3%（無作為10.2%、差+4.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.5%（無作為30.7%、差+28.8）／P2 平均5.98頭 的中76.2%（無作為60.9%、差+15.3）／P3 平均10.07頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.17/40（選択性補正込み）・能力順位 13.49/20（42R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.25/40（選択性補正込み）・能力順位 13.02/20（42R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 18R のうち的中赤字 10R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 71.5%（同じ42Rの実績 44.4%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 214点 PFS 44.5%／WIDE 81点 PFS 45.7%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 15.5% 的中赤字 3/4／OPEN 2R PFS 34.0% 的中赤字 1/1／SOLID 21R PFS 72.5% 的中赤字 6/13／市場ミラーとの差 42R：実績 44.4% − ミラー 43.1% = Δ 1.3pt（95%区間 -17.8〜21.3、最高1R除き 2.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（42R）／組だけ的中（三連単は外れ）9R・着順まで的中 13R／的中 28R のうち的中赤字 20R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 120.1%（同じ42Rの実績 47.1%）／券種別 EXACTA 744点 PFS 65.2%／TRIFECTA 1775点 PFS 39.5%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 39.4% 的中赤字 8/12／OPEN 2R PFS 76.0% 的中赤字 0/1／SOLID 21R PFS 51.3% 的中赤字 12/15／市場ミラーとの差 42R：実績 47.1% − ミラー 57.4% = Δ -10.3pt（95%区間 -70.5〜38.2、最高1R除き -21.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、42R×3券種）：購入 10／予算で削除 0／予想で除外 33／未生成・券種なし 83／役割馬の行き先 {'PURCHASED': 126}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、42R×3券種）：購入 40／予算で削除 11／予想で除外 35／未生成・券種なし 40／役割馬の行き先 {'PURCHASED': 322, 'BUDGET_COMPRESSED': 101}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 31R、2着が P2 役割 2R）：STATIC 2/11（平均3.64位）／STYLE_COND 1/11（平均3.73位） 救済0・喪失1／MARKET_COND 5/11（平均2.73位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 25R／W外 17R、2着が P2 役割 18R）：STATIC 21/25（平均3.96位）／STYLE_COND 20/25（平均3.88位） 救済0・喪失1／MARKET_COND 22/25（平均3.52位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 20 | 84,980 | RECURRING |
| P1:ROLE_W_MISS | P1 | 17 | 72,380 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 42 | 168,880 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
