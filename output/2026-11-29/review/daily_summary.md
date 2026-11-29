# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 34.0%／正式推薦 PFS 45.5%
- 第一失敗：{'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 5 | 50.3 | 7.2 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |
| KOC | 2 | 18.5 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 8 | 3.3 | 71.3 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3} |
| SAG | 2 | 133.6 | 83.2 | {'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 24／正式試行 24・発走前送信 24／本人確認 0
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 34.0%／正式推薦 45.5%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 11.8% | 70.6% | 11.8% | 0.0% | 11.8% | 0.0% | 23.5% | 1.47 |
| 正式推薦 | 17 | 23.5% | 41.2% | 41.2% | 70.6% | 100.0% | 88.2% | 29.4% | 1.35 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中11.8%（無作為10.7%、差+1.1）／P2 平均1.0頭 的中0.0%（無作為10.7%、差-10.7）／P3 平均1.0頭 的中11.8%（無作為10.7%、差+1.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中41.2%（無作為32.1%、差+9.1）／P2 平均5.94頭 的中70.6%（無作為63.0%、差+7.6）／P3 平均9.76頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 9.88/40（選択性補正込み）・能力順位 13.16/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.27/40（選択性補正込み）・能力順位 11.68/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 27.8%（同じ17Rの実績 34.0%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 87点 PFS 34.1%／WIDE 31点 PFS 36.8%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 23.1% 的中赤字 1/2／OPEN 1R PFS 63.8% 的中赤字 1/1／SOLID 9R PFS 39.0% 的中赤字 1/3／市場ミラーとの差 17R：実績 34.0% − ミラー 39.4% = Δ -5.5pt（95%区間 -39.8〜28.7、最高1R除き -16.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）4R・着順まで的中 5R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 59.9倍／同じ点数を無作為に選んだ場合の期待PFS 25.3%（同じ17Rの実績 45.5%）／券種別 EXACTA 303点 PFS 22.8%／TRIFECTA 716点 PFS 55.1%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 33.3% 的中赤字 2/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 9R PFS 60.1% 的中赤字 4/5／市場ミラーとの差 17R：実績 45.5% − ミラー 20.4% = Δ 25.1pt（95%区間 -14.8〜85.0、最高1R除き -2.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 4／予算で削除 0／予想で除外 14／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 12／予算で削除 3／予想で除外 20／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 131, 'BUDGET_COMPRESSED': 35}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 15R、2着が P2 役割 0R）：STATIC 0/2（平均5.5位）／STYLE_COND 0/2（平均5.5位） 救済0・喪失0／MARKET_COND 1/2（平均4.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 10R、2着が P2 役割 4R）：STATIC 6/7（平均4.14位）／STYLE_COND 5/7（平均4.29位） 救済0・喪失1／MARKET_COND 6/7（平均3.57位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 45,590 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 25,310 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 79,210 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
