# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 33／PAPER PFS 50.1%／正式推薦 PFS 73.9%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_P2': 4, 'NONE': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 7 | 5.9 | 14.2 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2} |
| KNZ | 6 | 92.1 | 16.0 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 8 | 48.9 | 36.6 | {'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 39／正式試行 39・発走前送信 39（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 39／Signed FINAL 39／KRS5000 39／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 50.1%／正式推薦 73.9%／実購入なし
5. Learning：RESULT署名検証 33／学習状態保存 33／前Raceの学習状態を結合した正式Race 39（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 33 | 33.3% | 57.6% | 33.3% | 21.2% | 15.2% | 18.2% | 27.3% | 1.42 |
| 正式推薦 | 33 | 30.3% | 63.6% | 63.6% | 81.8% | 100.0% | 84.8% | 45.5% | 1.7 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.0%、差+23.4）／P2 平均1.0頭 的中21.2%（無作為10.0%、差+11.2）／P3 平均1.0頭 的中15.2%（無作為10.0%、差+5.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為29.9%、差+33.7）／P2 平均6.0頭 的中81.8%（無作為59.9%、差+21.9）／P3 平均10.3頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.88/40（選択性補正込み）・能力順位 13.69/20（33R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.62/40（選択性補正込み）・能力順位 14.35/20（33R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（10.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 2R／的中 12R のうち的中赤字 8R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 46.1%（同じ33Rの実績 50.1%）／券種別 EXACTA 17点 PFS 57.6%／TRIFECTA 40点 PFS 58.2%／TRIO 169点 PFS 41.2%／WIDE 54点 PFS 66.9%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 35.4% 的中赤字 0/1／OPEN 2R PFS 193.8% 的中赤字 0/1／SOLID 17R PFS 44.1% 的中赤字 7/9／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 32R：実績 49.9% − ミラー 48.5% = Δ 1.4pt（95%区間 -39.2〜45.6、最高1R除き -10.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（33R）／組だけ的中（三連単は外れ）8R・着順まで的中 15R／的中 23R のうち的中赤字 18R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 37.8%（同じ33Rの実績 73.9%）／券種別 EXACTA 576点 PFS 67.7%／TRIFECTA 1404点 PFS 76.5%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 61.7% 的中赤字 7/9／OPEN 2R PFS 240.6% 的中赤字 1/2／SOLID 17R PFS 67.3% 的中赤字 9/11／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 32R：実績 75.8% − ミラー 127.4% = Δ -51.6pt（95%区間 -147.6〜18.3、最高1R除き -53.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 13／予算で削除 0／予想で除外 31／未生成・券種なし 55／役割馬の行き先 {'PURCHASED': 99}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 37／予算で削除 8／予想で除外 24／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 248, 'BUDGET_COMPRESSED': 92}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 22R、2着が P2 役割 3R）：STATIC 3/11（平均3.45位）／STYLE_COND 2/11（平均3.45位） 救済0・喪失1／MARKET_COND 4/11（平均2.0位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 12R、2着が P2 役割 17R）：STATIC 18/21（平均3.43位）／STYLE_COND 18/21（平均3.43位） 救済0・喪失0／MARKET_COND 19/20（平均2.5位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 18 | 78,140 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 54,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 33 | 138,140 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
