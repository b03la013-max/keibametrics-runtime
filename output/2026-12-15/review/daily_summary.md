# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 41.2%／正式推薦 PFS 103.3%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'NONE': 2, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KNZ | 2 | 255.7 | 161.3 | {'PREDICTION_ROLE_W': 1, 'NONE': 1} |
| KSM | 7 | 23.9 | 9.9 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4} |
| MIZ | 7 | 3.8 | 194.9 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 26／正式試行 26・発走前送信 26（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 26／Signed FINAL 26／KRS5000 26／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 41.2%／正式推薦 103.3%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 26（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 35.3% | 58.8% | 35.3% | 17.6% | 29.4% | 5.9% | 23.5% | 1.41 |
| 正式推薦 | 17 | 29.4% | 47.1% | 47.1% | 88.2% | 100.0% | 47.1% | 17.6% | 1.29 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.3%（無作為11.1%、差+24.2）／P2 平均1.0頭 的中17.6%（無作為11.1%、差+6.6）／P3 平均1.0頭 的中29.4%（無作為11.1%、差+18.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中47.1%（無作為33.2%、差+13.9）／P2 平均6.0頭 的中88.2%（無作為66.4%、差+21.9）／P3 平均9.24頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.82/40（選択性補正込み）・能力順位 13.25/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.99/40（選択性補正込み）・能力順位 12.26/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 26.8%（同じ17Rの実績 41.2%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 85点 PFS 48.9%／WIDE 32点 PFS 18.4%／WIN 1点 PFS 190.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 62.6% 的中赤字 2/3／SOLID 10R PFS 32.1% 的中赤字 3/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 16R：実績 43.7% − ミラー 69.4% = Δ -25.7pt（95%区間 -73.8〜32.2、最高1R除き -43.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）0R・着順まで的中 3R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 19.5%（同じ17Rの実績 103.3%）／券種別 EXACTA 226点 PFS 52.3%／TRIFECTA 284点 PFS 143.8%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 60.3% 的中赤字 1/2／SOLID 10R PFS 139.4% 的中赤字 3/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 16R：実績 109.7% − ミラー 120.2% = Δ -10.4pt（95%区間 -236.9〜222.5、最高1R除き -99.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 4／予算で削除 0／予想で除外 14／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 9／予算で削除 3／予想で除外 22／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 102, 'BUDGET_COMPRESSED': 55}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 11R、2着が P2 役割 3R）：STATIC 3/6（平均3.0位）／STYLE_COND 3/6（平均3.0位） 救済0・喪失0／MARKET_COND 2/6（平均3.83位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 9R、2着が P2 役割 6R）：STATIC 7/8（平均3.5位）／STYLE_COND 7/8（平均3.5位） 救済0・喪失0／MARKET_COND 7/8（平均3.75位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 27,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 8,760 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 41,760 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
