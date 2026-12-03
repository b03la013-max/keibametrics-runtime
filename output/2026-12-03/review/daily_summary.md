# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 116.2%／正式推薦 PFS 58.6%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_P2': 7, 'PREDICTION_ROLE_W': 10}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 102.1 | 52.2 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 2} |
| OHI | 7 | 184.6 | 144.2 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 4} |
| SON | 12 | 94.4 | 15.1 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 116.2%／正式推薦 58.6%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 48.4% | 67.7% | 48.4% | 29.0% | 16.1% | 9.7% | 38.7% | 1.61 |
| 正式推薦 | 31 | 45.2% | 67.7% | 67.7% | 74.2% | 100.0% | 90.3% | 35.5% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中48.4%（無作為10.2%、差+38.2）／P2 平均1.0頭 的中29.0%（無作為10.2%、差+18.8）／P3 平均1.0頭 的中16.1%（無作為10.2%、差+5.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.7%（無作為30.6%、差+37.1）／P2 平均5.97頭 的中74.2%（無作為60.6%、差+13.6）／P3 平均10.23頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.0/40（選択性補正込み）・能力順位 14.11/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.08/40（選択性補正込み）・能力順位 13.71/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（5.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）12R・着順まで的中 0R／的中 19R のうち的中赤字 11R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 35.2%（同じ31Rの実績 116.2%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 161点 PFS 134.7%／WIDE 55点 PFS 86.7%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 180.0% 的中赤字 2/6／OPEN 2R PFS 115.0% 的中赤字 0/1／SOLID 15R PFS 82.6% 的中赤字 8/11／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 27R：実績 120.6% − ミラー 59.2% = Δ 61.3pt（95%区間 -27.7〜172.1、最高1R除き 28.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）5R・着順まで的中 11R／的中 21R のうち的中赤字 16R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 19.6%（同じ31Rの実績 58.6%）／券種別 EXACTA 561点 PFS 54.2%／TRIFECTA 1298点 PFS 60.4%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 93.3% 的中赤字 7/8／OPEN 2R PFS 3.0% 的中赤字 1/1／SOLID 15R PFS 38.0% 的中赤字 8/11／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 27R：実績 59.3% − ミラー 38.0% = Δ 21.3pt（95%区間 -15.4〜79.0、最高1R除き -4.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 14／予算で削除 0／予想で除外 22／未生成・券種なし 57／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 31／予算で削除 8／予想で除外 26／未生成・券種なし 28／役割馬の行き先 {'PURCHASED': 237, 'BUDGET_COMPRESSED': 80}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 16R、2着が P2 役割 7R）：STATIC 7/15（平均2.93位）／STYLE_COND 6/15（平均2.93位） 救済0・喪失1／MARKET_COND 4/14（平均2.14位） 救済1・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 10R、2着が P2 役割 14R）：STATIC 17/21（平均3.86位）／STYLE_COND 17/21（平均3.86位） 救済0・喪失0／MARKET_COND 18/18（平均2.67位） 救済3・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 16 | 67,970 | RECURRING |
| P1:ROLE_W_MISS | P1 | 10 | 42,760 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 127,970 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 10,510 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
