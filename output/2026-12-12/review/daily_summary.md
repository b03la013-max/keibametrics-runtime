# 地方版 2026-12-12 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 10／PAPER PFS 15.1%／正式推薦 PFS 74.1%
- 第一失敗：{'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 5 | 15.9 | 113.3 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SAG | 5 | 14.1 | 34.9 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 14／正式試行 14・発走前送信 14（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 14／Signed FINAL 14／KRS5000 14／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 15.1%／正式推薦 74.1%／実購入なし
5. Learning：RESULT署名検証 10／学習状態保存 10／前Raceの学習状態を結合した正式Race 14（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 10 | 10.0% | 30.0% | 10.0% | 30.0% | 30.0% | 10.0% | 20.0% | 1.4 |
| 正式推薦 | 10 | 10.0% | 50.0% | 50.0% | 70.0% | 100.0% | 50.0% | 30.0% | 1.7 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中10.0%（無作為10.8%、差-0.8）／P2 平均1.0頭 的中30.0%（無作為10.8%、差+19.2）／P3 平均1.0頭 的中30.0%（無作為10.8%、差+19.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為32.5%、差+17.5）／P2 平均6.0頭 的中70.0%（無作為65.0%、差+5.0）／P3 平均9.5頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.1/40（選択性補正込み）・能力順位 12.84/20（10R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.65/40（選択性補正込み）・能力順位 12.62/20（10R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（17.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 10.2倍／同じ点数を無作為に選んだ場合の期待PFS 147.8%（同じ10Rの実績 15.1%）／券種別 EXACTA 11点 PFS 45.5%／TRIFECTA 24点 PFS 0.0%／TRIO 54点 PFS 16.3%／WIDE 12点 PFS 13.3%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 14.1% 的中赤字 1/1／SOLID 4R PFS 15.9% 的中赤字 2/2／市場ミラーとの差 10R：実績 15.1% − ミラー 354.5% = Δ -339.4pt（95%区間 -941.5〜0.9、最高1R除き -371.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（10R）／組だけ的中（三連単は外れ）0R・着順まで的中 3R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 396.8%（同じ10Rの実績 74.1%）／券種別 EXACTA 120点 PFS 63.2%／TRIFECTA 180点 PFS 81.4%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 11.2% 的中赤字 1/1／SOLID 4R PFS 168.5% 的中赤字 1/3／市場ミラーとの差 10R：実績 74.1% − ミラー 111.8% = Δ -37.6pt（95%区間 -158.2〜122.0、最高1R除き -102.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 3／予算で削除 0／予想で除外 14／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 30}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 7／予算で削除 2／予想で除外 12／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 60, 'BUDGET_COMPRESSED': 35}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 9R、2着が P2 役割 1R）：STATIC 1/1（平均1.0位）／STYLE_COND 1/1（平均1.0位） 救済0・喪失0／MARKET_COND 0/1（平均2.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 5R、2着が P2 役割 4R）：STATIC 4/5（平均2.8位）／STYLE_COND 4/5（平均2.6位） 救済0・喪失0／MARKET_COND 5/5（平均2.4位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 5 | 15,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 2 | 3,480 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 10 | 21,480 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
