# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 36.9%／正式推薦 PFS 47.5%
- 第一失敗：{'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 5 | 50.3 | 7.2 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |
| KOC | 3 | 55.5 | 12.7 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 9 | 2.9 | 73.6 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4} |
| SAG | 2 | 133.6 | 83.2 | {'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 27／正式試行 27・発走前送信 27／本人確認 0
2. 計算完走：Full29 27／Signed FINAL 27／KRS5000 27／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 36.9%／正式推薦 47.5%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 27（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 15.8% | 68.4% | 15.8% | 0.0% | 10.5% | 0.0% | 26.3% | 1.47 |
| 正式推薦 | 19 | 26.3% | 47.4% | 47.4% | 73.7% | 100.0% | 89.5% | 31.6% | 1.37 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中15.8%（無作為10.5%、差+5.3）／P2 平均1.0頭 的中0.0%（無作為10.5%、差-10.5）／P3 平均1.0頭 的中10.5%（無作為10.5%、差+0.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中47.4%（無作為31.5%、差+15.9）／P2 平均5.95頭 的中73.7%（無作為61.8%、差+11.8）／P3 平均9.95頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.32/40（選択性補正込み）・能力順位 13.31/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.49/40（選択性補正込み）・能力順位 12.1/20（19R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 7R のうち的中赤字 3R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 26.3%（同じ19Rの実績 36.9%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 97点 PFS 37.8%／WIDE 35点 PFS 37.4%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 20.3% 的中赤字 1/2／OPEN 1R PFS 63.8% 的中赤字 1/1／SOLID 10R PFS 47.7% 的中赤字 1/4／市場ミラーとの差 19R：実績 36.9% − ミラー 36.3% = Δ 0.6pt（95%区間 -31.6〜33.4、最高1R除き -8.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（19R）／組だけ的中（三連単は外れ）4R・着順まで的中 6R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 59.9倍／同じ点数を無作為に選んだ場合の期待PFS 24.2%（同じ19Rの実績 47.5%）／券種別 EXACTA 339点 PFS 37.5%／TRIFECTA 800点 PFS 51.8%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 40.5% 的中赤字 3/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 57.9% 的中赤字 5/6／市場ミラーとの差 19R：実績 47.5% − ミラー 18.5% = Δ 29.0pt（95%区間 -8.2〜81.4、最高1R除き 5.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 5／予算で削除 0／予想で除外 15／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 15／予算で削除 4／予想で除外 20／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 147, 'BUDGET_COMPRESSED': 42}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 16R、2着が P2 役割 0R）：STATIC 0/3（平均4.67位）／STYLE_COND 0/3（平均5.0位） 救済0・喪失0／MARKET_COND 1/3（平均4.33位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 10R、2着が P2 役割 6R）：STATIC 8/9（平均3.89位）／STYLE_COND 7/9（平均3.89位） 救済0・喪失1／MARKET_COND 7/9（平均4.33位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 45,590 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 8 | 29,550 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 83,450 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
