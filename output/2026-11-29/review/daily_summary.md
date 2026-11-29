# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 24／PAPER PFS 29.9%／正式推薦 PFS 43.3%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 7, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 6 | 42.1 | 25.1 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1} |
| KOC | 4 | 41.1 | 10.9 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 10 | 4.9 | 67.9 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 5} |
| SAG | 4 | 62.3 | 41.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 32／正式試行 32・発走前送信 32／本人確認 0
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 29.9%／正式推薦 43.3%／実購入なし
5. Learning：RESULT署名検証 24／学習状態保存 24／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 24 | 16.7% | 62.5% | 16.7% | 0.0% | 12.5% | 0.0% | 20.8% | 1.38 |
| 正式推薦 | 24 | 29.2% | 54.2% | 54.2% | 70.8% | 100.0% | 91.7% | 29.2% | 1.33 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中16.7%（無作為10.3%、差+6.4）／P2 平均1.0頭 的中0.0%（無作為10.3%、差-10.3）／P3 平均1.0頭 的中12.5%（無作為10.3%、差+2.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中54.2%（無作為30.9%、差+23.3）／P2 平均5.96頭 的中70.8%（無作為60.9%、差+10.0）／P3 平均10.08頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.12/40（選択性補正込み）・能力順位 13.07/20（24R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.11/40（選択性補正込み）・能力順位 12.2/20（24R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 8R のうち的中赤字 4R／損益分岐の倍率 平均 7.2倍／同じ点数を無作為に選んだ場合の期待PFS 95.8%（同じ24Rの実績 29.9%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 124点 PFS 29.6%／WIDE 45点 PFS 32.7%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 13.4% 的中赤字 1/2／OPEN 1R PFS 63.8% 的中赤字 1/1／SOLID 11R PFS 45.4% 的中赤字 2/5／市場ミラーとの差 24R：実績 29.9% − ミラー 32.6% = Δ -2.7pt（95%区間 -26.8〜24.7、最高1R除き -9.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（24R）／組だけ的中（三連単は外れ）5R・着順まで的中 7R／的中 13R のうち的中赤字 10R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 196.4%（同じ24Rの実績 43.3%）／券種別 EXACTA 423点 PFS 47.8%／TRIFECTA 1016点 PFS 41.5%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 37.0% 的中赤字 4/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 11R PFS 54.2% 的中赤字 6/7／市場ミラーとの差 24R：実績 43.3% − ミラー 27.4% = Δ 16.0pt（95%区間 -17.5〜63.1、最高1R除き -3.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 5／予算で削除 0／予想で除外 20／未生成・券種なし 47／役割馬の行き先 {'PURCHASED': 72}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 19／予算で削除 5／予想で除外 25／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 184, 'BUDGET_COMPRESSED': 58}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 20R、2着が P2 役割 0R）：STATIC 0/4（平均4.5位）／STYLE_COND 0/4（平均4.75位） 救済0・喪失0／MARKET_COND 2/4（平均3.5位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 11R、2着が P2 役割 8R）：STATIC 10/13（平均4.46位）／STYLE_COND 9/13（平均4.54位） 救済0・喪失1／MARKET_COND 11/13（平均4.08位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 51,260 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 40,190 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 24 | 106,090 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
