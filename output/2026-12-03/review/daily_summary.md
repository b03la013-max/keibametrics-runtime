# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 35／PAPER PFS 105.0%／正式推薦 PFS 53.4%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_P2': 7, 'PREDICTION_ROLE_W': 12}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 102.1 | 52.2 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 2} |
| OHI | 11 | 121.1 | 96.7 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 6} |
| SON | 12 | 94.4 | 15.1 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 105.0%／正式推薦 53.4%／実購入なし
5. Learning：RESULT署名検証 35／学習状態保存 35／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 35 | 45.7% | 65.7% | 45.7% | 31.4% | 14.3% | 8.6% | 34.3% | 1.6 |
| 正式推薦 | 35 | 42.9% | 65.7% | 65.7% | 74.3% | 100.0% | 88.6% | 34.3% | 1.54 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中45.7%（無作為9.9%、差+35.8）／P2 平均1.0頭 的中31.4%（無作為9.9%、差+21.5）／P3 平均1.0頭 的中14.3%（無作為9.9%、差+4.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.7%（無作為29.6%、差+36.1）／P2 平均5.97頭 的中74.3%（無作為58.7%、差+15.6）／P3 平均10.6頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.74/40（選択性補正込み）・能力順位 14.22/20（35R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.14/40（選択性補正込み）・能力順位 13.88/20（35R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（4.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）12R・着順まで的中 0R／的中 21R のうち的中赤字 13R／損益分岐の倍率 平均 7.7倍／同じ点数を無作為に選んだ場合の期待PFS 33.5%（同じ35Rの実績 105.0%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 183点 PFS 118.5%／WIDE 63点 PFS 83.0%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 155.7% 的中赤字 3/7／OPEN 2R PFS 115.0% 的中赤字 0/1／SOLID 17R PFS 75.1% 的中赤字 9/12／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 31R：実績 107.5% − ミラー 54.8% = Δ 52.7pt（95%区間 -28.7〜149.3、最高1R除き 23.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（35R）／組だけ的中（三連単は外れ）5R・着順まで的中 12R／的中 24R のうち的中赤字 19R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 26.6%（同じ35Rの実績 53.4%）／券種別 EXACTA 633点 PFS 51.5%／TRIFECTA 1466点 PFS 54.3%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 82.3% 的中赤字 9/10／OPEN 2R PFS 3.0% 的中赤字 1/1／SOLID 17R PFS 34.9% 的中赤字 9/12／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 31R：実績 53.4% − ミラー 37.8% = Δ 15.6pt（95%区間 -18.1〜70.3、最高1R除き -7.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 14／予算で削除 0／予想で除外 26／未生成・券種なし 65／役割馬の行き先 {'PURCHASED': 105}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 35／予算で削除 9／予想で除外 29／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 266, 'BUDGET_COMPRESSED': 105}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 19R、2着が P2 役割 8R）：STATIC 8/16（平均2.81位）／STYLE_COND 7/16（平均2.81位） 救済0・喪失1／MARKET_COND 5/15（平均2.07位） 救済1・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 12R、2着が P2 役割 16R）：STATIC 19/23（平均3.65位）／STYLE_COND 19/23（平均3.65位） 救済0・喪失0／MARKET_COND 20/20（平均2.55位） 救済3・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 19 | 82,680 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 53,870 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 35 | 148,680 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 10,510 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
