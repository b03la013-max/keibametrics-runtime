# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 21.3%／正式推薦 PFS 225.0%
- 第一失敗：{'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 5, 'NONE': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 2 | 40.7 | 3.2 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| KNZ | 2 | 41.3 | 95.8 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| NGY | 7 | 13.2 | 155.4 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 4} |
| SON | 10 | 18.0 | 343.8 | {'PREDICTION_ROLE_W': 5, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 28／正式試行 28・発走前送信 28（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 28／Signed FINAL 28／KRS5000 28／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 21.3%／正式推薦 225.0%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 28（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 23.8% | 57.1% | 23.8% | 28.6% | 9.5% | 9.5% | 14.3% | 1.71 |
| 正式推薦 | 21 | 33.3% | 52.4% | 52.4% | 90.5% | 100.0% | 52.4% | 23.8% | 1.76 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中23.8%（無作為10.2%、差+13.6）／P2 平均1.0頭 的中28.6%（無作為10.2%、差+18.4）／P3 平均1.0頭 的中9.5%（無作為10.2%、差-0.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中52.4%（無作為30.5%、差+21.9）／P2 平均6.0頭 的中90.5%（無作為61.0%、差+29.5）／P3 平均10.05頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.05/40（選択性補正込み）・能力順位 14.72/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.56/40（選択性補正込み）・能力順位 14.41/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（13.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 9R のうち的中赤字 8R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 21.9%（同じ21Rの実績 21.3%）／券種別 EXACTA 16点 PFS 25.6%／TRIFECTA 32点 PFS 0.0%／TRIO 105点 PFS 9.9%／WIDE 30点 PFS 83.0%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 2.8% 的中赤字 1/1／SOLID 12R PFS 33.8% 的中赤字 7/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 23.3% − ミラー 38.0% = Δ -14.7pt（95%区間 -51.8〜16.5、最高1R除き -22.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）1R・着順まで的中 5R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 41.0%（同じ21Rの実績 225.0%）／券種別 EXACTA 252点 PFS 189.8%／TRIFECTA 378点 PFS 248.4%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 34.9% 的中赤字 1/2／SOLID 12R PFS 370.4% 的中赤字 4/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 236.2% − ミラー 74.8% = Δ 161.3pt（95%区間 -81.3〜543.0、最高1R除き -7.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 4／予算で削除 0／予想で除外 27／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 14／予算で削除 5／予想で除外 24／未生成・券種なし 20／役割馬の行き先 {'BUDGET_COMPRESSED': 85, 'PURCHASED': 126}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 16R、2着が P2 役割 1R）：STATIC 1/5（平均4.2位）／STYLE_COND 1/5（平均3.8位） 救済0・喪失0／MARKET_COND 3/5（平均3.4位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 10R、2着が P2 役割 9R）：STATIC 10/11（平均3.27位）／STYLE_COND 10/11（平均3.45位） 救済0・喪失0／MARKET_COND 10/11（平均3.36位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 30,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 10,670 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 46,670 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 2,810 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
