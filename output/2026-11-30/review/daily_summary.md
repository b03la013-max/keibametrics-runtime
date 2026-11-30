# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 26／PAPER PFS 56.0%／正式推薦 PFS 81.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 12, 'NONE': 2, 'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 21.8 | 36.9 | {'CAPITAL_EFFICIENCY': 6, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 11 | 5.6 | 154.9 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |
| OHI | 6 | 207.1 | 11.7 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 4} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 31／正式試行 31・発走前送信 31／本人確認 0
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 56.0%／正式推薦 81.0%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 26 | 53.8% | 73.1% | 53.8% | 15.4% | 15.4% | 7.7% | 19.2% | 1.62 |
| 正式推薦 | 26 | 38.5% | 65.4% | 65.4% | 76.9% | 100.0% | 80.8% | 23.1% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中53.8%（無作為9.9%、差+43.9）／P2 平均1.0頭 的中15.4%（無作為9.9%、差+5.5）／P3 平均1.0頭 的中15.4%（無作為9.9%、差+5.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.4%（無作為29.8%、差+35.6）／P2 平均6.0頭 的中76.9%（無作為59.5%、差+17.4）／P3 平均10.54頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.88/40（選択性補正込み）・能力順位 14.17/20（26R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.99/40（選択性補正込み）・能力順位 13.54/20（26R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（5.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 8R のうち的中赤字 5R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 28.5%（同じ26Rの実績 56.0%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 132点 PFS 74.1%／WIDE 46点 PFS 34.6%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 45.0% 的中赤字 3/5／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 12R PFS 8.3% 的中赤字 2/2／市場ミラーとの差 26R：実績 56.0% − ミラー 67.3% = Δ -11.3pt（95%区間 -89.5〜71.9、最高1R除き -42.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（26R）／組だけ的中（三連単は外れ）7R・着順まで的中 6R／的中 15R のうち的中赤字 13R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 39.0%（同じ26Rの実績 81.0%）／券種別 EXACTA 486点 PFS 65.3%／TRIFECTA 1074点 PFS 88.1%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 174.7% 的中赤字 3/5／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 12R PFS 11.7% 的中赤字 8/8／市場ミラーとの差 26R：実績 81.0% − ミラー 48.5% = Δ 32.5pt（95%区間 -65.8〜184.8、最高1R除き -32.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 5／予算で削除 0／予想で除外 26／未生成・券種なし 47／役割馬の行き先 {'PURCHASED': 78}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 20／予算で削除 9／予想で除外 23／未生成・券種なし 26／役割馬の行き先 {'BUDGET_COMPRESSED': 77, 'PURCHASED': 197}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 12R、2着が P2 役割 2R）：STATIC 2/14（平均3.86位）／STYLE_COND 2/14（平均3.71位） 救済0・喪失0／MARKET_COND 3/14（平均3.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 9R、2着が P2 役割 14R）：STATIC 14/17（平均3.35位）／STYLE_COND 14/17（平均3.35位） 救済0・喪失0／MARKET_COND 15/17（平均2.88位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 63,140 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 52,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 26 | 129,140 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
