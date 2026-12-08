# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 11／PAPER PFS 16.8%／正式推薦 PFS 79.4%
- 第一失敗：{'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KNZ | 1 | 65.0 | 19.0 | {'CAPITAL_EFFICIENCY': 1} |
| MIZ | 8 | 14.1 | 83.8 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| NGY | 1 | 0.0 | 184.2 | {'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 18／正式試行 18・発走前送信 18（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 16.8%／正式推薦 79.4%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 11 | 27.3% | 54.5% | 27.3% | 18.2% | 9.1% | 9.1% | 27.3% | 1.27 |
| 正式推薦 | 11 | 9.1% | 54.5% | 54.5% | 100.0% | 100.0% | 72.7% | 72.7% | 1.91 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.3%（無作為9.8%、差+17.4）／P2 平均1.0頭 的中18.2%（無作為9.8%、差+8.3）／P3 平均1.0頭 的中9.1%（無作為9.8%、差-0.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中54.5%（無作為29.5%、差+25.0）／P2 平均6.0頭 的中100.0%（無作為59.0%、差+41.0）／P3 平均10.45頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.45/40（選択性補正込み）・能力順位 13.58/20（11R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.62/40（選択性補正込み）・能力順位 14.71/20（11R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 44.0%（同じ11Rの実績 16.8%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 55点 PFS 14.5%／WIDE 20点 PFS 15.0%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 0.0% 的中赤字 0/0／SOLID 5R PFS 25.0% 的中赤字 2/2／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 10R：実績 12.7% − ミラー 64.5% = Δ -51.8pt（95%区間 -122.1〜3.0、最高1R除き -61.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（11R）／組だけ的中（三連単は外れ）1R・着順まで的中 8R／的中 8R のうち的中赤字 5R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 43.4%（同じ11Rの実績 79.4%）／券種別 EXACTA 186点 PFS 32.7%／TRIFECTA 474点 PFS 97.8%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 125.0% 的中赤字 2/4／SOLID 5R PFS 47.4% 的中赤字 2/3／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 10R：実績 86.2% − ミラー 220.6% = Δ -134.4pt（95%区間 -390.9〜0.0、最高1R除き -142.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 3／予算で削除 0／予想で除外 9／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 33}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 15／予算で削除 0／予想で除外 7／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 83, 'BUDGET_COMPRESSED': 32}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 8R、2着が P2 役割 1R）：STATIC 1/3（平均2.67位）／STYLE_COND 1/3（平均2.33位） 救済0・喪失0／MARKET_COND 2/3（平均1.33位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 5R、2着が P2 役割 6R）：STATIC 6/6（平均2.0位）／STYLE_COND 6/6（平均2.17位） 救済0・喪失0／MARKET_COND 5/5（平均1.6位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 5 | 21,530 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 21,290 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 11 | 39,530 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
