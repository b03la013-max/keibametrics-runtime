# 地方版 2026-12-12 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 19.7%／正式推薦 PFS 56.6%
- 第一失敗：{'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 2, 'NONE': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 8 | 22.8 | 98.5 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 9 | 16.5 | 19.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 21／正式試行 21・発走前送信 21（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 21／Signed FINAL 21／KRS5000 21／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 19.7%／正式推薦 56.6%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 21（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 17.6% | 41.2% | 17.6% | 17.6% | 29.4% | 11.8% | 23.5% | 1.53 |
| 正式推薦 | 17 | 11.8% | 41.2% | 41.2% | 64.7% | 100.0% | 41.2% | 23.5% | 1.71 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中17.6%（無作為10.3%、差+7.4）／P2 平均1.0頭 的中17.6%（無作為10.3%、差+7.4）／P3 平均1.0頭 的中29.4%（無作為10.3%、差+19.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中41.2%（無作為30.8%、差+10.4）／P2 平均6.0頭 的中64.7%（無作為61.5%、差+3.2）／P3 平均10.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.65/40（選択性補正込み）・能力順位 13.42/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.46/40（選択性補正込み）・能力順位 13.33/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（11.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 6R のうち的中赤字 5R／損益分岐の倍率 平均 9.1倍／同じ点数を無作為に選んだ場合の期待PFS 103.1%（同じ17Rの実績 19.7%）／券種別 EXACTA 13点 PFS 38.5%／TRIFECTA 24点 PFS 0.0%／TRIO 91点 PFS 21.8%／WIDE 24点 PFS 18.8%／WIN 2点 PFS 55.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 20.5% 的中赤字 1/2／SOLID 7R PFS 19.0% 的中赤字 4/4／市場ミラーとの差 17R：実績 19.7% − ミラー 271.2% = Δ -251.5pt（95%区間 -631.7〜-27.4、最高1R除き -263.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）1R・着順まで的中 4R／的中 5R のうち的中赤字 2R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 240.3%（同じ17Rの実績 56.6%）／券種別 EXACTA 204点 PFS 42.6%／TRIFECTA 306点 PFS 65.9%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 28.8% 的中赤字 1/2／SOLID 7R PFS 96.3% 的中赤字 1/3／市場ミラーとの差 17R：実績 56.6% − ミラー 91.0% = Δ -34.4pt（95%区間 -110.5〜66.3、最高1R除き -70.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 5／予算で削除 0／予想で除外 20／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 9／予算で削除 2／予想で除外 24／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 102, 'BUDGET_COMPRESSED': 68}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 14R、2着が P2 役割 1R）：STATIC 1/3（平均3.67位）／STYLE_COND 1/3（平均4.33位） 救済0・喪失0／MARKET_COND 0/3（平均2.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 10R、2着が P2 役割 5R）：STATIC 6/7（平均3.0位）／STYLE_COND 6/7（平均3.0位） 救済0・喪失0／MARKET_COND 7/7（平均2.29位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 30,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 2 | 3,480 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 39,480 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
