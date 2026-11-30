# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 59.3%／正式推薦 PFS 97.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 8, 'NONE': 2, 'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 7 | 27.1 | 39.9 | {'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 9 | 6.7 | 188.6 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| OHI | 5 | 208.2 | 11.9 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 4} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 27／正式試行 27・発走前送信 27／本人確認 0
2. 計算完走：Full29 27／Signed FINAL 27／KRS5000 27／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 59.3%／正式推薦 97.0%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 27（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 57.1% | 71.4% | 57.1% | 14.3% | 19.0% | 9.5% | 19.0% | 1.57 |
| 正式推薦 | 21 | 33.3% | 61.9% | 61.9% | 76.2% | 100.0% | 81.0% | 28.6% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中57.1%（無作為10.1%、差+47.0）／P2 平均1.0頭 的中14.3%（無作為10.1%、差+4.1）／P3 平均1.0頭 的中19.0%（無作為10.1%、差+8.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.9%（無作為30.4%、差+31.5）／P2 平均6.0頭 的中76.2%（無作為60.9%、差+15.3）／P3 平均10.38頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.1/40（選択性補正込み）・能力順位 13.96/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.43/40（選択性補正込み）・能力順位 13.23/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 30.4%（同じ21Rの実績 59.3%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 107点 PFS 79.8%／WIDE 36点 PFS 39.4%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 29.6% 的中赤字 3/4／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 8R PFS 11.5% 的中赤字 2/2／市場ミラーとの差 21R：実績 59.3% − ミラー 64.8% = Δ -5.5pt（95%区間 -88.9〜92.1、最高1R除き -43.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）4R・着順まで的中 6R／的中 11R のうち的中赤字 9R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 35.1%（同じ21Rの実績 97.0%）／券種別 EXACTA 396点 PFS 69.7%／TRIFECTA 864点 PFS 109.5%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 191.2% 的中赤字 2/4／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 8R PFS 10.1% 的中赤字 5/5／市場ミラーとの差 21R：実績 97.0% − ミラー 54.7% = Δ 42.2pt（95%区間 -77.0〜227.1、最高1R除き -38.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 4／予算で削除 0／予想で除外 22／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 16／予算で削除 5／予想で除外 21／未生成・券種なし 21／役割馬の行き先 {'BUDGET_COMPRESSED': 59, 'PURCHASED': 159}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 9R、2着が P2 役割 1R）：STATIC 1/12（平均4.25位）／STYLE_COND 1/12（平均4.08位） 救済0・喪失0／MARKET_COND 2/12（平均3.58位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 8R、2着が P2 役割 10R）：STATIC 10/13（平均3.85位）／STYLE_COND 10/13（平均3.77位） 救済0・喪失0／MARKET_COND 11/13（平均3.0位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 43,290 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 46,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 103,290 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
