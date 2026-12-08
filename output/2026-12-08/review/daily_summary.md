# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 44／PAPER PFS 53.7%／正式推薦 PFS 75.5%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_P2': 5, 'NONE': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 11 | 38.7 | 29.7 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1, 'NONE': 1} |
| KNZ | 10 | 69.4 | 21.5 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 11 | 54.5 | 75.3 | {'NONE': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 4} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 53.7%／正式推薦 75.5%／実購入なし
5. Learning：RESULT署名検証 44／学習状態保存 44／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 44 | 34.1% | 61.4% | 34.1% | 18.2% | 11.4% | 13.6% | 29.5% | 1.48 |
| 正式推薦 | 44 | 29.5% | 63.6% | 63.6% | 79.5% | 100.0% | 79.5% | 47.7% | 1.66 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.1%（無作為9.8%、差+24.3）／P2 平均1.0頭 的中18.2%（無作為9.8%、差+8.4）／P3 平均1.0頭 的中11.4%（無作為9.8%、差+1.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為29.4%、差+34.3）／P2 平均6.0頭 的中79.5%（無作為58.7%、差+20.8）／P3 平均10.5頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.05/40（選択性補正込み）・能力順位 14.12/20（44R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.85/40（選択性補正込み）・能力順位 14.46/20（44R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（8.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）11R・着順まで的中 2R／的中 17R のうち的中赤字 10R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 46.7%（同じ44Rの実績 53.7%）／券種別 EXACTA 21点 PFS 46.7%／TRIFECTA 40点 PFS 58.2%／TRIO 224点 PFS 50.0%／WIDE 72点 PFS 63.8%／WIN 3点 PFS 70.0%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 42.7% 的中赤字 0/2／OPEN 2R PFS 193.8% 的中赤字 0/1／SOLID 23R PFS 49.5% 的中赤字 9/13／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 43R：実績 53.6% − ミラー 48.6% = Δ 5.0pt（95%区間 -29.9〜41.8、最高1R除き -3.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（44R）／組だけ的中（三連単は外れ）10R・着順まで的中 21R／的中 29R のうち的中赤字 22R／損益分岐の倍率 平均 59.7倍／同じ点数を無作為に選んだ場合の期待PFS 48.0%（同じ44Rの実績 75.1%）／券種別 EXACTA 762点 PFS 61.3%／TRIFECTA 1878点 PFS 80.7%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 69.6% 的中赤字 7/10／OPEN 2R PFS 240.6% 的中赤字 1/2／SOLID 23R PFS 68.4% 的中赤字 13/16／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 43R：実績 76.6% − ミラー 124.9% = Δ -48.4pt（95%区間 -135.9〜24.1、最高1R除き -49.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、44R×3券種）：購入 17／予算で削除 0／予想で除外 40／未生成・券種なし 75／役割馬の行き先 {'PURCHASED': 132}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、44R×3券種）：購入 49／予算で削除 9／予想で除外 34／未生成・券種なし 40／役割馬の行き先 {'PURCHASED': 333, 'BUDGET_COMPRESSED': 129}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 29R、2着が P2 役割 3R）：STATIC 3/15（平均3.47位）／STYLE_COND 2/15（平均3.4位） 救済0・喪失1／MARKET_COND 4/15（平均2.53位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 28R／W外 16R、2着が P2 役割 23R）：STATIC 25/28（平均3.14位）／STYLE_COND 25/28（平均3.14位） 救済0・喪失0／MARKET_COND 26/27（平均2.44位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 22 | 88,390 | RECURRING |
| P1:ROLE_W_MISS | P1 | 16 | 76,960 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 44 | 177,090 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
