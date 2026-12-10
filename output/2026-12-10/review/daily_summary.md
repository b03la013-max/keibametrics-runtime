# 地方版 2026-12-10 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 43.4%／正式推薦 PFS 68.2%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'NONE': 4, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 84.0 | 126.2 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| NGY | 4 | 39.6 | 71.5 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 10 | 29.5 | 49.4 | {'PREDICTION_ROLE_W': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 22／正式試行 22・発走前送信 22（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 43.4%／正式推薦 68.2%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 29.4% | 47.1% | 29.4% | 35.3% | 17.6% | 11.8% | 23.5% | 1.59 |
| 正式推薦 | 17 | 23.5% | 52.9% | 52.9% | 76.5% | 100.0% | 52.9% | 23.5% | 1.29 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.4%（無作為9.9%、差+19.5）／P2 平均1.0頭 的中35.3%（無作為9.9%、差+25.4）／P3 平均1.0頭 的中17.6%（無作為9.9%、差+7.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中52.9%（無作為29.8%、差+23.2）／P2 平均6.0頭 的中76.5%（無作為59.5%、差+17.0）／P3 平均10.35頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.24/40（選択性補正込み）・能力順位 13.88/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.65/40（選択性補正込み）・能力順位 12.59/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,100円（8.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 1R／的中 5R のうち的中赤字 1R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 84.8%（同じ17Rの実績 43.4%）／券種別 EXACTA 8点 PFS 32.5%／TRIFECTA 16点 PFS 38.1%／TRIO 85点 PFS 33.6%／WIDE 28点 PFS 80.7%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 105.3% 的中赤字 0/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 25.0% 的中赤字 1/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 16R：実績 45.7% − ミラー 38.5% = Δ 7.3pt（95%区間 -17.2〜40.2、最高1R除き -5.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）0R・着順まで的中 4R／的中 7R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 85.8%（同じ17Rの実績 68.2%）／券種別 EXACTA 206点 PFS 82.3%／TRIFECTA 304点 PFS 58.6%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 137.8% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 47.0% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 16R：実績 72.4% − ミラー 45.7% = Δ 26.7pt（95%区間 -4.5〜76.7、最高1R除き 28.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 6／予算で削除 0／予想で除外 16／未生成・券種なし 29／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 11／予算で削除 3／予想で除外 20／未生成・券種なし 17／役割馬の行き先 {'BUDGET_COMPRESSED': 74, 'PURCHASED': 102}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 12R、2着が P2 役割 2R）：STATIC 2/5（平均2.6位）／STYLE_COND 2/5（平均2.6位） 救済0・喪失0／MARKET_COND 2/5（平均2.6位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 8R、2着が P2 役割 7R）：STATIC 8/9（平均3.0位）／STYLE_COND 7/9（平均3.11位） 救済0・喪失1／MARKET_COND 8/9（平均2.89位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 24,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 6,020 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 36,020 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
