# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 11／PAPER PFS 100.6%／正式推薦 PFS 178.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 4 | 56.1 | 64.0 | {'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| MIZ | 6 | 5.3 | 278.2 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| OHI | 1 | 778.9 | 33.7 | {'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 16／正式試行 16・発走前送信 16／本人確認 0
2. 計算完走：Full29 16／Signed FINAL 16／KRS5000 16／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 100.6%／正式推薦 178.1%／実購入なし
5. Learning：RESULT署名検証 11／学習状態保存 11／前Raceの学習状態を結合した正式Race 16（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 11 | 72.7% | 81.8% | 72.7% | 9.1% | 18.2% | 9.1% | 27.3% | 1.82 |
| 正式推薦 | 11 | 45.5% | 81.8% | 81.8% | 63.6% | 100.0% | 90.9% | 36.4% | 1.82 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中72.7%（無作為10.8%、差+61.9）／P2 平均1.0頭 的中9.1%（無作為10.8%、差-1.7）／P3 平均1.0頭 的中18.2%（無作為10.8%、差+7.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中81.8%（無作為32.4%、差+49.5）／P2 平均6.0頭 的中63.6%（無作為64.7%、差-1.1）／P3 平均9.82頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.91/40（選択性補正込み）・能力順位 14.62/20（11R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.22/40（選択性補正込み）・能力順位 13.99/20（11R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（6.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 27.6%（同じ11Rの実績 100.6%）／券種別 EXACTA 3点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 57点 PFS 138.6%／WIDE 20点 PFS 47.5%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 43.8% 的中赤字 2/3／OPEN 2R PFS 438.1% 的中赤字 0/1／SOLID 3R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 11R：実績 100.6% − ミラー 62.7% = Δ 37.8pt（95%区間 -102.9〜204.2、最高1R除き -33.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（11R）／組だけ的中（三連単は外れ）2R・着順まで的中 4R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 29.8%（同じ11Rの実績 178.1%）／券種別 EXACTA 207点 PFS 123.2%／TRIFECTA 453点 PFS 203.2%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 318.6% 的中赤字 2/4／OPEN 2R PFS 16.8% 的中赤字 1/1／SOLID 3R PFS 4.6% 的中赤字 2/2／市場ミラーとの差 11R：実績 178.1% − ミラー 48.3% = Δ 129.8pt（95%区間 -53.5〜450.7、最高1R除き -22.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 3／予算で削除 0／予想で除外 10／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 33}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 11／予算で削除 3／予想で除外 8／未生成・券種なし 11／役割馬の行き先 {'BUDGET_COMPRESSED': 25, 'PURCHASED': 83}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 3R、2着が P2 役割 1R）：STATIC 1/8（平均3.75位）／STYLE_COND 1/8（平均3.62位） 救済0・喪失0／MARKET_COND 2/8（平均3.12位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 2R、2着が P2 役割 7R）：STATIC 7/9（平均3.56位）／STYLE_COND 7/9（平均3.44位） 救済0・喪失0／MARKET_COND 8/9（平均2.56位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 5 | 23,950 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_W_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 11 | 47,950 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
