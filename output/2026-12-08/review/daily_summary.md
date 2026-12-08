# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 43／PAPER PFS 52.5%／正式推薦 PFS 76.6%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_P2': 5, 'NONE': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 10 | 32.2 | 30.0 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'NONE': 1} |
| KNZ | 10 | 69.4 | 21.5 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 11 | 54.5 | 75.3 | {'NONE': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 4} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 52.5%／正式推薦 76.6%／実購入なし
5. Learning：RESULT署名検証 43／学習状態保存 43／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 43 | 34.9% | 60.5% | 34.9% | 18.6% | 11.6% | 14.0% | 27.9% | 1.47 |
| 正式推薦 | 43 | 30.2% | 62.8% | 62.8% | 79.1% | 100.0% | 79.1% | 46.5% | 1.65 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.9%（無作為9.9%、差+25.0）／P2 平均1.0頭 的中18.6%（無作為9.9%、差+8.8）／P3 平均1.0頭 的中11.6%（無作為9.9%、差+1.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.8%（無作為29.6%、差+33.2）／P2 平均6.0頭 的中79.1%（無作為59.1%、差+20.0）／P3 平均10.42頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.05/40（選択性補正込み）・能力順位 14.05/20（43R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.63/40（選択性補正込み）・能力順位 14.38/20（43R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（8.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 2R／的中 16R のうち的中赤字 10R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 47.5%（同じ43Rの実績 52.5%）／券種別 EXACTA 21点 PFS 46.7%／TRIFECTA 40点 PFS 58.2%／TRIO 219点 PFS 48.2%／WIDE 70点 PFS 63.6%／WIN 3点 PFS 70.0%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 42.7% 的中赤字 0/2／OPEN 2R PFS 193.8% 的中赤字 0/1／SOLID 22R PFS 47.3% 的中赤字 9/12／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 42R：実績 52.4% − ミラー 47.3% = Δ 5.1pt（95%区間 -29.0〜44.4、最高1R除き -3.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（43R）／組だけ的中（三連単は外れ）10R・着順まで的中 20R／的中 28R のうち的中赤字 21R／損益分岐の倍率 平均 59.7倍／同じ点数を無作為に選んだ場合の期待PFS 49.1%（同じ43Rの実績 76.2%）／券種別 EXACTA 747点 PFS 62.2%／TRIFECTA 1833点 PFS 81.9%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 69.6% 的中赤字 7/10／OPEN 2R PFS 240.6% 的中赤字 1/2／SOLID 22R PFS 70.3% 的中赤字 12/15／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 42R：実績 77.7% − ミラー 127.3% = Δ -49.5pt（95%区間 -140.3〜25.7、最高1R除き -50.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 16／予算で削除 0／予想で除外 40／未生成・券種なし 73／役割馬の行き先 {'PURCHASED': 129}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 47／予算で削除 9／予想で除外 34／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 325, 'BUDGET_COMPRESSED': 123}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 28R、2着が P2 役割 3R）：STATIC 3/15（平均3.47位）／STYLE_COND 2/15（平均3.4位） 救済0・喪失1／MARKET_COND 4/15（平均2.53位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 27R／W外 16R、2着が P2 役割 22R）：STATIC 24/27（平均3.22位）／STYLE_COND 24/27（平均3.22位） 救済0・喪失0／MARKET_COND 25/26（平均2.5位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 21 | 83,980 | RECURRING |
| P1:ROLE_W_MISS | P1 | 16 | 76,960 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 43 | 172,680 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
