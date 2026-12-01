# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 26／PAPER PFS 130.8%／正式推薦 PFS 46.5%
- 第一失敗：{'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 11, 'NONE': 1, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 7 | 145.5 | 18.8 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4} |
| MIZ | 12 | 177.6 | 67.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |
| OHI | 7 | 31.7 | 37.7 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 30／正式試行 30・発走前送信 30／本人確認 0
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 130.8%／正式推薦 46.5%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 26 | 30.8% | 61.5% | 30.8% | 15.4% | 11.5% | 11.5% | 30.8% | 1.5 |
| 正式推薦 | 26 | 34.6% | 57.7% | 57.7% | 84.6% | 100.0% | 80.8% | 23.1% | 1.38 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.8%（無作為9.7%、差+21.1）／P2 平均1.0頭 的中15.4%（無作為9.7%、差+5.7）／P3 平均1.0頭 的中11.5%（無作為9.7%、差+1.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.7%（無作為29.1%、差+28.6）／P2 平均6.0頭 的中84.6%（無作為58.1%、差+26.5）／P3 平均10.58頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.5/40（選択性補正込み）・能力順位 13.82/20（26R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.78/40（選択性補正込み）・能力順位 13.01/20（26R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（13.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 2R／的中 13R のうち的中赤字 8R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 50.8%（同じ26Rの実績 130.8%）／券種別 EXACTA 17点 PFS 82.9%／TRIFECTA 40点 PFS 123.0%／TRIO 132点 PFS 169.8%／WIDE 40点 PFS 33.5%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 220.7% 的中赤字 3/6／SOLID 15R PFS 74.1% 的中赤字 5/7／市場ミラーとの差 26R：実績 130.8% − ミラー 68.7% = Δ 62.1pt（95%区間 -53.6〜215.6、最高1R除き 5.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（26R）／組だけ的中（三連単は外れ）6R・着順まで的中 6R／的中 18R のうち的中赤字 16R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 84.3%（同じ26Rの実績 46.5%）／券種別 EXACTA 495点 PFS 62.1%／TRIFECTA 1065点 PFS 39.2%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 20.3% 的中赤字 8/8／SOLID 15R PFS 65.7% 的中赤字 8/10／市場ミラーとの差 26R：実績 46.5% − ミラー 33.7% = Δ 12.8pt（95%区間 -25.0〜54.4、最高1R除き -3.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 13／予算で削除 0／予想で除外 24／未生成・券種なし 41／役割馬の行き先 {'PURCHASED': 78}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 24／予算で削除 11／予想で除外 18／未生成・券種なし 25／役割馬の行き先 {'BUDGET_COMPRESSED': 70, 'PURCHASED': 205}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 18R、2着が P2 役割 3R）：STATIC 3/8（平均1.75位）／STYLE_COND 3/8（平均2.0位） 救済0・喪失0／MARKET_COND 4/8（平均2.62位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 11R、2着が P2 役割 14R）：STATIC 15/15（平均2.8位）／STYLE_COND 15/15（平均2.73位） 救済0・喪失0／MARKET_COND 14/15（平均2.53位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 16 | 66,140 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 53,670 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 26 | 114,140 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
