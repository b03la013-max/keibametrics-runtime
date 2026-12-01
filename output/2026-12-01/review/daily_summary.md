# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 129.7%／正式推薦 PFS 54.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_W': 9, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 6 | 98.0 | 15.4 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 4} |
| MIZ | 10 | 198.7 | 80.8 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 3} |
| OHI | 5 | 31.8 | 48.3 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 26／正式試行 26・発走前送信 26／本人確認 0
2. 計算完走：Full29 26／Signed FINAL 26／KRS5000 26／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 129.7%／正式推薦 54.4%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 26（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 28.6% | 57.1% | 28.6% | 14.3% | 4.8% | 14.3% | 23.8% | 1.48 |
| 正式推薦 | 21 | 33.3% | 57.1% | 57.1% | 85.7% | 100.0% | 81.0% | 23.8% | 1.29 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.6%（無作為9.8%、差+18.8）／P2 平均1.0頭 的中14.3%（無作為9.8%、差+4.5）／P3 平均1.0頭 的中4.8%（無作為9.8%、差-5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.1%（無作為29.3%、差+27.8）／P2 平均6.0頭 的中85.7%（無作為58.6%、差+27.1）／P3 平均10.52頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.48/40（選択性補正込み）・能力順位 13.46/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.46/40（選択性補正込み）・能力順位 12.6/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（15.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 9.2倍／同じ点数を無作為に選んだ場合の期待PFS 40.1%（同じ21Rの実績 129.7%）／券種別 EXACTA 15点 PFS 94.0%／TRIFECTA 40点 PFS 123.0%／TRIO 107点 PFS 166.7%／WIDE 32点 PFS 30.9%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 206.8% 的中赤字 2/4／SOLID 12R PFS 82.2% 的中赤字 4/6／市場ミラーとの差 21R：実績 129.7% − ミラー 72.3% = Δ 57.4pt（95%区間 -77.8〜226.0、最高1R除き -9.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）5R・着順まで的中 5R／的中 15R のうち的中赤字 13R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 39.0%（同じ21Rの実績 54.4%）／券種別 EXACTA 399点 PFS 69.6%／TRIFECTA 861点 PFS 47.3%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 18.0% 的中赤字 6/6／SOLID 12R PFS 81.7% 的中赤字 7/9／市場ミラーとの差 21R：実績 54.4% − ミラー 40.5% = Δ 13.9pt（95%区間 -32.5〜69.6、最高1R除き -5.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 10／予算で削除 0／予想で除外 21／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 20／予算で削除 9／予想で除外 14／未生成・券種なし 20／役割馬の行き先 {'BUDGET_COMPRESSED': 55, 'PURCHASED': 166}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 15R、2着が P2 役割 2R）：STATIC 2/6（平均1.67位）／STYLE_COND 2/6（平均1.83位） 救済0・喪失0／MARKET_COND 3/6（平均2.83位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 9R、2着が P2 役割 12R）：STATIC 12/12（平均2.5位）／STYLE_COND 12/12（平均2.42位） 救済0・喪失0／MARKET_COND 11/12（平均2.33位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 52,150 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 42,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 88,150 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
