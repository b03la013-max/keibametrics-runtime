# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 54.0%／正式推薦 PFS 39.7%
- 第一失敗：{'PREDICTION_ROLE_P2': 4, 'NONE': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 2 | 12.7 | 118.3 | {'PREDICTION_ROLE_P2': 1, 'NONE': 1} |
| MIZ | 9 | 81.8 | 36.1 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| NGY | 3 | 0.0 | 10.3 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 2} |
| SAG | 2 | 40.9 | 21.5 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 24／正式試行 24・発走前送信 24（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 54.0%／正式推薦 39.7%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 31.2% | 75.0% | 31.2% | 12.5% | 18.8% | 12.5% | 25.0% | 1.75 |
| 正式推薦 | 16 | 43.8% | 75.0% | 75.0% | 75.0% | 100.0% | 81.2% | 37.5% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.2%（無作為9.4%、差+21.8）／P2 平均1.0頭 的中12.5%（無作為9.4%、差+3.1）／P3 平均1.0頭 的中18.8%（無作為9.4%、差+9.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中75.0%（無作為28.3%、差+46.7）／P2 平均6.0頭 的中75.0%（無作為56.6%、差+18.4）／P3 平均10.69頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.94/40（選択性補正込み）・能力順位 14.75/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.78/40（選択性補正込み）・能力順位 14.33/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（9.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 78.1%（同じ16Rの実績 54.0%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 82点 PFS 67.2%／WIDE 26点 PFS 56.9%／WIN 1点 PFS 190.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 38.6% 的中赤字 1/2／SOLID 9R PFS 66.8% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 15R：実績 57.0% − ミラー 175.6% = Δ -118.7pt（95%区間 -360.2〜45.9、最高1R除き -172.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 9R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 59.1%（同じ16Rの実績 39.7%）／券種別 EXACTA 264点 PFS 28.1%／TRIFECTA 696点 PFS 44.2%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 36.6% 的中赤字 2/3／SOLID 9R PFS 46.3% 的中赤字 5/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 15R：実績 42.4% − ミラー 59.2% = Δ -16.8pt（95%区間 -77.0〜21.7、最高1R除き -18.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 4／予算で削除 0／予想で除外 17／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 14／予算で削除 3／予想で除外 15／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 118, 'BUDGET_COMPRESSED': 53}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 11R、2着が P2 役割 0R）：STATIC 0/5（平均3.0位）／STYLE_COND 0/5（平均3.2位） 救済0・喪失0／MARKET_COND 3/5（平均3.0位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 4R、2着が P2 役割 8R）：STATIC 10/12（平均3.58位）／STYLE_COND 9/12（平均3.58位） 救済0・喪失1／MARKET_COND 10/11（平均2.36位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 25,510 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 18,240 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 67,510 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
