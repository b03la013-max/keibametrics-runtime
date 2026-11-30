# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 63.0%／正式推薦 PFS 106.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 7, 'NONE': 2, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 7 | 27.1 | 39.9 | {'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 8 | 7.4 | 209.9 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| OHI | 4 | 246.8 | 14.9 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 24／正式試行 24・発走前送信 24／本人確認 0
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 63.0%／正式推薦 106.2%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 57.9% | 73.7% | 57.9% | 10.5% | 21.1% | 10.5% | 21.1% | 1.58 |
| 正式推薦 | 19 | 31.6% | 63.2% | 63.2% | 73.7% | 100.0% | 84.2% | 31.6% | 1.53 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中57.9%（無作為10.4%、差+47.5）／P2 平均1.0頭 的中10.5%（無作為10.4%、差+0.2）／P3 平均1.0頭 的中21.1%（無作為10.4%、差+10.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.2%（無作為31.1%、差+32.1）／P2 平均6.0頭 的中73.7%（無作為62.2%、差+11.5）／P3 平均10.16頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.11/40（選択性補正込み）・能力順位 14.09/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.13/40（選択性補正込み）・能力順位 13.01/20（19R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（7.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 31.7%（同じ19Rの実績 63.0%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 97点 PFS 88.0%／WIDE 32点 PFS 36.2%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 28.8% 的中赤字 2/3／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 7R PFS 12.7% 的中赤字 2/2／市場ミラーとの差 19R：実績 63.0% − ミラー 70.6% = Δ -7.7pt（95%区間 -103.7〜98.9、最高1R除き -49.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（19R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 36.5%（同じ19Rの実績 106.2%）／券種別 EXACTA 360点 PFS 73.6%／TRIFECTA 780点 PFS 121.3%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 212.4% 的中赤字 2/4／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 7R PFS 9.0% 的中赤字 4/4／市場ミラーとの差 19R：実績 106.2% − ミラー 60.5% = Δ 45.7pt（95%区間 -87.3〜247.1、最高1R除き -43.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 4／予算で削除 0／予想で除外 20／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 15／予算で削除 4／予想で除外 19／未生成・券種なし 19／役割馬の行き先 {'BUDGET_COMPRESSED': 48, 'PURCHASED': 145}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 8R、2着が P2 役割 1R）：STATIC 1/11（平均3.82位）／STYLE_COND 1/11（平均3.64位） 救済0・喪失0／MARKET_COND 2/11（平均3.09位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 7R、2着が P2 役割 9R）：STATIC 9/12（平均3.83位）／STYLE_COND 9/12（平均3.75位） 救済0・喪失0／MARKET_COND 11/12（平均2.58位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 8 | 38,380 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 40,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 92,380 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
