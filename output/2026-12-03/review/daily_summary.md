# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 9／PAPER PFS 113.3%／正式推薦 PFS 56.1%
- 第一失敗：{'NONE': 3, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 5 | 168.4 | 92.7 | {'NONE': 3, 'CAPITAL_EFFICIENCY': 2} |
| SON | 4 | 24.6 | 10.3 | {'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 13／正式試行 13・発走前送信 13（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 13／Signed FINAL 13／KRS5000 13／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 113.3%／正式推薦 56.1%／実購入なし
5. Learning：RESULT署名検証 9／学習状態保存 9／前Raceの学習状態を結合した正式Race 13（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 9 | 55.6% | 77.8% | 55.6% | 33.3% | 22.2% | 22.2% | 44.4% | 2.0 |
| 正式推薦 | 9 | 55.6% | 66.7% | 66.7% | 88.9% | 100.0% | 88.9% | 55.6% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中55.6%（無作為10.6%、差+45.0）／P2 平均1.0頭 的中33.3%（無作為10.6%、差+22.7）／P3 平均1.0頭 的中22.2%（無作為10.6%、差+11.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為31.8%、差+34.9）／P2 平均6.0頭 的中88.9%（無作為63.5%、差+25.3）／P3 平均9.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 20.56/40（選択性補正込み）・能力順位 15.27/20（9R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.4/40（選択性補正込み）・能力順位 14.38/20（9R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（8.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 21.4%（同じ9Rの実績 113.3%）／券種別 EXACTA 5点 PFS 68.0%／TRIFECTA 8点 PFS 0.0%／TRIO 45点 PFS 162.7%／WIDE 14点 PFS 32.1%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 105.0% 的中赤字 0/1／SOLID 4R PFS 157.6% 的中赤字 2/4／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 5R：実績 132.5% − ミラー 99.5% = Δ 33.0pt（95%区間 -146.1〜352.3、最高1R除き -71.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（9R）／組だけ的中（三連単は外れ）1R・着順まで的中 5R／的中 7R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 14.0%（同じ9Rの実績 56.1%）／券種別 EXACTA 165点 PFS 33.8%／TRIFECTA 375点 PFS 65.9%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 31.8% 的中赤字 2/2／SOLID 4R PFS 72.6% 的中赤字 2/4／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 5R：実績 58.1% − ミラー 32.4% = Δ 25.7pt（95%区間 0.0〜72.2、最高1R除き 32.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 5／予算で削除 0／予想で除外 7／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 27}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 11／予算で削除 1／予想で除外 6／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 71, 'BUDGET_COMPRESSED': 16}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 4R、2着が P2 役割 2R）：STATIC 2/5（平均2.0位）／STYLE_COND 2/5（平均2.0位） 救済0・喪失0／MARKET_COND 1/4（平均1.75位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 3R、2着が P2 役割 5R）：STATIC 5/6（平均2.83位）／STYLE_COND 5/6（平均2.83位） 救済0・喪失0／MARKET_COND 3/3（平均1.67位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 4 | 16,130 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 15,530 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 9 | 28,130 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
