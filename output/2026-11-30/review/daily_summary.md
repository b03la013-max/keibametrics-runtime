# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 23／PAPER PFS 54.7%／正式推薦 PFS 89.3%
- 第一失敗：{'CAPITAL_EFFICIENCY': 9, 'NONE': 2, 'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 8 | 24.2 | 37.2 | {'CAPITAL_EFFICIENCY': 5, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 10 | 6.1 | 169.8 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |
| OHI | 5 | 208.2 | 11.9 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 4} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 28／正式試行 28・発走前送信 28／本人確認 0
2. 計算完走：Full29 28／Signed FINAL 28／KRS5000 28／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 54.7%／正式推薦 89.3%／実購入なし
5. Learning：RESULT署名検証 23／学習状態保存 23／前Raceの学習状態を結合した正式Race 28（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 23 | 52.2% | 69.6% | 52.2% | 13.0% | 17.4% | 8.7% | 17.4% | 1.57 |
| 正式推薦 | 23 | 34.8% | 60.9% | 60.9% | 73.9% | 100.0% | 78.3% | 26.1% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中52.2%（無作為10.1%、差+42.1）／P2 平均1.0頭 的中13.0%（無作為10.1%、差+3.0）／P3 平均1.0頭 的中17.4%（無作為10.1%、差+7.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.9%（無作為30.2%、差+30.7）／P2 平均6.0頭 的中73.9%（無作為60.3%、差+13.6）／P3 平均10.43頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.39/40（選択性補正込み）・能力順位 13.92/20（23R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.11/40（選択性補正込み）・能力順位 13.17/20（23R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（6.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 30.6%（同じ23Rの実績 54.7%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 117点 PFS 73.0%／WIDE 40点 PFS 35.5%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 29.6% 的中赤字 3/4／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 10R PFS 9.7% 的中赤字 2/2／市場ミラーとの差 23R：実績 54.7% − ミラー 74.1% = Δ -19.4pt（95%区間 -101.9〜72.4、最高1R除き -54.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（23R）／組だけ的中（三連単は外れ）5R・着順まで的中 6R／的中 12R のうち的中赤字 10R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 43.3%（同じ23Rの実績 89.3%）／券種別 EXACTA 432点 PFS 66.4%／TRIFECTA 948点 PFS 99.8%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 191.2% 的中赤字 2/4／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 10R PFS 9.9% 的中赤字 6/6／市場ミラーとの差 23R：実績 89.3% − ミラー 50.8% = Δ 38.6pt（95%区間 -78.6〜206.1、最高1R除き -34.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 4／予算で削除 0／予想で除外 24／未生成・券種なし 41／役割馬の行き先 {'PURCHASED': 69}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 17／予算で削除 6／予想で除外 23／未生成・券種なし 23／役割馬の行き先 {'BUDGET_COMPRESSED': 66, 'PURCHASED': 174}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 11R、2着が P2 役割 1R）：STATIC 1/12（平均4.25位）／STYLE_COND 1/12（平均4.08位） 救済0・喪失0／MARKET_COND 2/12（平均3.58位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 9R、2着が P2 役割 11R）：STATIC 11/14（平均3.71位）／STYLE_COND 11/14（平均3.64位） 救済0・喪失0／MARKET_COND 12/14（平均3.0位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 10 | 48,210 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 52,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 23 | 114,210 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
