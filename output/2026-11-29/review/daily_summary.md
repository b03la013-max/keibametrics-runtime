# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 38／PAPER PFS 41.6%／正式推薦 PFS 45.7%
- 第一失敗：{'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 7, 'CAPITAL_EFFICIENCY': 13, 'NONE': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 76.6 | 29.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2} |
| KOC | 9 | 41.1 | 12.0 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 4} |
| MIZ | 12 | 4.1 | 79.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 8 | 59.0 | 50.3 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 42／正式試行 42・発走前送信 42／本人確認 0
2. 計算完走：Full29 42／Signed FINAL 42／KRS5000 42／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 41.6%／正式推薦 45.7%／実購入なし
5. Learning：RESULT署名検証 38／学習状態保存 38／前Raceの学習状態を結合した正式Race 42（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 38 | 26.3% | 65.8% | 26.3% | 5.3% | 13.2% | 0.0% | 23.7% | 1.5 |
| 正式推薦 | 38 | 36.8% | 60.5% | 60.5% | 73.7% | 100.0% | 92.1% | 31.6% | 1.45 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.3%（無作為10.1%、差+16.2）／P2 平均1.0頭 的中5.3%（無作為10.1%、差-4.9）／P3 平均1.0頭 的中13.2%（無作為10.1%、差+3.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.5%（無作為30.4%、差+30.1）／P2 平均5.97頭 的中73.7%（無作為60.4%、差+13.3）／P3 平均10.13頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.37/40（選択性補正込み）・能力順位 13.64/20（38R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.4/40（選択性補正込み）・能力順位 13.09/20（38R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 0R／的中 17R のうち的中赤字 10R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 72.3%（同じ38Rの実績 41.6%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 194点 PFS 38.8%／WIDE 73点 PFS 50.7%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 17.3% 的中赤字 3/4／OPEN 2R PFS 34.0% 的中赤字 1/1／SOLID 19R PFS 65.0% 的中赤字 6/12／市場ミラーとの差 38R：実績 41.6% − ミラー 36.3% = Δ 5.3pt（95%区間 -14.5〜25.8、最高1R除き 5.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（38R）／組だけ的中（三連単は外れ）8R・着順まで的中 12R／的中 24R のうち的中赤字 17R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 130.6%（同じ38Rの実績 45.7%）／券種別 EXACTA 672点 PFS 65.6%／TRIFECTA 1607点 PFS 37.3%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 41.5% 的中赤字 6/10／OPEN 2R PFS 76.0% 的中赤字 0/1／SOLID 19R PFS 46.3% 的中赤字 11/13／市場ミラーとの差 38R：実績 45.7% − ミラー 56.4% = Δ -10.8pt（95%区間 -81.9〜39.2、最高1R除き -23.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、38R×3券種）：購入 9／予算で削除 0／予想で除外 30／未生成・券種なし 75／役割馬の行き先 {'PURCHASED': 114}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、38R×3券種）：購入 35／予算で削除 10／予想で除外 33／未生成・券種なし 36／役割馬の行き先 {'PURCHASED': 294, 'BUDGET_COMPRESSED': 91}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 28R、2着が P2 役割 2R）：STATIC 2/10（平均3.7位）／STYLE_COND 1/10（平均3.8位） 救済0・喪失1／MARKET_COND 4/10（平均2.9位） 救済4・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 15R、2着が P2 役割 16R）：STATIC 19/23（平均4.04位）／STYLE_COND 18/23（平均3.91位） 救済0・喪失1／MARKET_COND 20/23（平均3.74位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 17 | 70,270 | RECURRING |
| P1:ROLE_W_MISS | P1 | 15 | 62,980 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 38 | 154,170 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
