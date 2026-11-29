# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 37.5%／正式推薦 PFS 44.7%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 9, 'NONE': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 8 | 74.6 | 31.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2} |
| KOC | 6 | 38.0 | 11.6 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |
| MIZ | 11 | 4.4 | 75.6 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 5 | 50.5 | 37.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 36／正式試行 36・発走前送信 36／本人確認 0
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 37.5%／正式推薦 44.7%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 20.0% | 66.7% | 20.0% | 3.3% | 16.7% | 0.0% | 23.3% | 1.5 |
| 正式推薦 | 30 | 33.3% | 60.0% | 60.0% | 73.3% | 100.0% | 93.3% | 30.0% | 1.37 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中20.0%（無作為10.2%、差+9.8）／P2 平均1.0頭 的中3.3%（無作為10.2%、差-6.8）／P3 平均1.0頭 的中16.7%（無作為10.2%、差+6.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為30.5%、差+29.5）／P2 平均5.97頭 的中73.3%（無作為60.4%、差+12.9）／P3 平均10.13頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.77/40（選択性補正込み）・能力順位 13.57/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.16/40（選択性補正込み）・能力順位 12.71/20（30R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 83.6%（同じ30Rの実績 37.5%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 154点 PFS 37.5%／WIDE 57点 PFS 39.5%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 15.6% 的中赤字 2/3／OPEN 2R PFS 34.0% 的中赤字 1/1／SOLID 15R PFS 58.1% 的中赤字 4/8／市場ミラーとの差 30R：実績 37.5% − ミラー 35.3% = Δ 2.2pt（95%区間 -19.0〜23.8、最高1R除き 2.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（30R）／組だけ的中（三連単は外れ）6R・着順まで的中 9R／的中 18R のうち的中赤字 13R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 159.9%（同じ30Rの実績 44.7%）／券種別 EXACTA 531点 PFS 60.9%／TRIFECTA 1268点 PFS 38.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 34.6% 的中赤字 5/7／OPEN 2R PFS 76.0% 的中赤字 0/1／SOLID 15R PFS 49.4% 的中赤字 8/10／市場ミラーとの差 30R：実績 44.7% − ミラー 27.3% = Δ 17.4pt（95%区間 -10.3〜56.1、最高1R除き 2.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 7／予算で削除 0／予想で除外 24／未生成・券種なし 59／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 26／予算で削除 7／予想で除外 28／未生成・券種なし 29／役割馬の行き先 {'PURCHASED': 232, 'BUDGET_COMPRESSED': 72}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 24R、2着が P2 役割 1R）：STATIC 1/6（平均3.67位）／STYLE_COND 1/6（平均3.83位） 救済0・喪失0／MARKET_COND 2/6（平均3.17位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 12R、2着が P2 役割 12R）：STATIC 15/18（平均4.17位）／STYLE_COND 14/18（平均4.06位） 救済0・喪失1／MARKET_COND 15/18（平均4.17位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 55,330 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 56,980 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 127,230 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
