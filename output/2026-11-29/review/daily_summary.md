# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 41／PAPER PFS 45.4%／正式推薦 PFS 43.7%
- 第一失敗：{'PREDICTION_ROLE_W': 17, 'PREDICTION_ROLE_P2': 7, 'CAPITAL_EFFICIENCY': 14, 'NONE': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 76.6 | 29.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2} |
| KOC | 10 | 65.9 | 11.9 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 5} |
| MIZ | 12 | 4.1 | 79.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 10 | 47.5 | 44.6 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 44／正式試行 44・発走前送信 44／本人確認 0
2. 計算完走：Full29 44／Signed FINAL 44／KRS5000 44／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 45.4%／正式推薦 43.7%／実購入なし
5. Learning：RESULT署名検証 41／学習状態保存 41／前Raceの学習状態を結合した正式Race 44（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 41 | 26.8% | 63.4% | 26.8% | 4.9% | 14.6% | 0.0% | 24.4% | 1.46 |
| 正式推薦 | 41 | 36.6% | 58.5% | 58.5% | 75.6% | 100.0% | 92.7% | 29.3% | 1.41 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.8%（無作為10.3%、差+16.5）／P2 平均1.0頭 的中4.9%（無作為10.3%、差-5.4）／P3 平均1.0頭 的中14.6%（無作為10.3%、差+4.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.5%（無作為30.8%、差+27.7）／P2 平均5.98頭 的中75.6%（無作為61.2%、差+14.4）／P3 平均10.02頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.24/40（選択性補正込み）・能力順位 13.44/20（41R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.1/40（選択性補正込み）・能力順位 12.95/20（41R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 18R のうち的中赤字 10R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 72.8%（同じ41Rの実績 45.4%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 209点 PFS 45.6%／WIDE 79点 PFS 46.8%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 15.5% 的中赤字 3/4／OPEN 2R PFS 34.0% 的中赤字 1/1／SOLID 20R PFS 76.1% 的中赤字 6/13／市場ミラーとの差 41R：実績 45.4% − ミラー 44.1% = Δ 1.3pt（95%区間 -18.2〜21.9、最高1R除き 2.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（41R）／組だけ的中（三連単は外れ）9R・着順まで的中 12R／的中 27R のうち的中赤字 20R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 122.8%（同じ41Rの実績 43.7%）／券種別 EXACTA 726点 PFS 65.3%／TRIFECTA 1733点 PFS 34.6%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 39.4% 的中赤字 8/12／OPEN 2R PFS 76.0% 的中赤字 0/1／SOLID 20R PFS 44.5% 的中赤字 12/14／市場ミラーとの差 41R：実績 43.7% − ミラー 58.4% = Δ -14.7pt（95%区間 -78.8〜33.3、最高1R除き -26.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 10／予算で削除 0／予想で除外 32／未生成・券種なし 81／役割馬の行き先 {'PURCHASED': 123}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 38／予算で削除 11／予想で除外 35／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 315, 'BUDGET_COMPRESSED': 96}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 30R、2着が P2 役割 2R）：STATIC 2/11（平均3.64位）／STYLE_COND 1/11（平均3.73位） 救済0・喪失1／MARKET_COND 5/11（平均2.73位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 24R／W外 17R、2着が P2 役割 17R）：STATIC 20/24（平均4.08位）／STYLE_COND 19/24（平均3.96位） 救済0・喪失1／MARKET_COND 21/24（平均3.62位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 20 | 84,980 | RECURRING |
| P1:ROLE_W_MISS | P1 | 17 | 72,380 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 41 | 168,880 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
