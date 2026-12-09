# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 35／PAPER PFS 25.5%／正式推薦 PFS 93.8%
- 第一失敗：{'NONE': 8, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 13, 'PREDICTION_ROLE_P2': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 5 | 127.4 | 58.2 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 13.5 | 140.0 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 6 | 0.0 | 35.9 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 12 | 14.4 | 91.3 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 39／正式試行 39・発走前送信 39（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 39／Signed FINAL 39／KRS5000 39／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 25.5%／正式推薦 93.8%／実購入なし
5. Learning：RESULT署名検証 35／学習状態保存 35／前Raceの学習状態を結合した正式Race 39（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 35 | 28.6% | 54.3% | 28.6% | 14.3% | 20.0% | 8.6% | 17.1% | 1.37 |
| 正式推薦 | 35 | 20.0% | 62.9% | 62.9% | 77.1% | 100.0% | 62.9% | 34.3% | 1.54 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.6%（無作為9.5%、差+19.1）／P2 平均1.0頭 的中14.3%（無作為9.5%、差+4.8）／P3 平均1.0頭 的中20.0%（無作為9.5%、差+10.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.9%（無作為28.5%、差+34.4）／P2 平均6.0頭 的中77.1%（無作為56.9%、差+20.2）／P3 平均10.71頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.34/40（選択性補正込み）・能力順位 12.97/20（35R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.58/40（選択性補正込み）・能力順位 13.62/20（35R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（8.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 7R のうち的中赤字 4R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 49.7%（同じ35Rの実績 25.5%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 183点 PFS 29.5%／WIDE 56点 PFS 33.8%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 27R PFS 20.4% 的中赤字 3/5／SOLID 6R PFS 56.2% 的中赤字 1/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 33R：実績 28.7% − ミラー 33.2% = Δ -4.5pt（95%区間 -34.6〜29.4、最高1R除き -14.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（35R）／組だけ的中（三連単は外れ）4R・着順まで的中 12R／的中 15R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 42.1%（同じ35Rの実績 93.8%）／券種別 EXACTA 525点 PFS 100.3%／TRIFECTA 1575点 PFS 91.6%／荒れ度（発走前・1番人気オッズ）MID 27R PFS 85.6% 的中赤字 7/13／SOLID 6R PFS 162.1% 的中赤字 0/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 33R：実績 99.5% − ミラー 40.5% = Δ 58.9pt（95%区間 -15.4〜148.3、最高1R除き 34.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 6／予算で削除 0／予想で除外 40／未生成・券種なし 59／役割馬の行き先 {'PURCHASED': 105}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 27／予算で削除 4／予想で除外 40／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 260, 'BUDGET_COMPRESSED': 115}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 25R、2着が P2 役割 1R）：STATIC 1/10（平均4.2位）／STYLE_COND 1/10（平均4.1位） 救済0・喪失0／MARKET_COND 3/9（平均3.22位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 13R、2着が P2 役割 15R）：STATIC 18/22（平均3.86位）／STYLE_COND 19/22（平均3.91位） 救済1・喪失0／MARKET_COND 19/21（平均2.67位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 13 | 78,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 27,480 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 35 | 147,480 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
