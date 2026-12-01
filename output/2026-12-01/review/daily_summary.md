# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 25／PAPER PFS 134.9%／正式推薦 PFS 48.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 10, 'NONE': 1, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 7 | 145.5 | 18.8 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4} |
| MIZ | 11 | 190.4 | 74.0 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 3} |
| OHI | 7 | 31.7 | 37.7 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 29／正式試行 29・発走前送信 29／本人確認 0
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 134.9%／正式推薦 48.4%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 32.0% | 64.0% | 32.0% | 16.0% | 12.0% | 12.0% | 32.0% | 1.56 |
| 正式推薦 | 25 | 36.0% | 60.0% | 60.0% | 84.0% | 100.0% | 84.0% | 24.0% | 1.4 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.0%（無作為9.7%、差+22.3）／P2 平均1.0頭 的中16.0%（無作為9.7%、差+6.3）／P3 平均1.0頭 的中12.0%（無作為9.7%、差+2.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為29.0%、差+31.0）／P2 平均6.0頭 的中84.0%（無作為58.0%、差+26.0）／P3 平均10.6頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.04/40（選択性補正込み）・能力順位 14.0/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.03/40（選択性補正込み）・能力順位 13.12/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（13.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 2R／的中 13R のうち的中赤字 8R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 37.3%（同じ25Rの実績 134.9%）／券種別 EXACTA 17点 PFS 82.9%／TRIFECTA 40点 PFS 123.0%／TRIO 127点 PFS 176.5%／WIDE 38点 PFS 35.3%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 220.7% 的中赤字 3/6／SOLID 14R PFS 78.0% 的中赤字 5/7／市場ミラーとの差 25R：実績 134.9% − ミラー 70.9% = Δ 64.0pt（95%区間 -57.9〜222.4、最高1R除き 5.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）6R・着順まで的中 6R／的中 18R のうち的中赤字 16R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 34.3%（同じ25Rの実績 48.4%）／券種別 EXACTA 474点 PFS 64.8%／TRIFECTA 1026点 PFS 40.7%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 20.3% 的中赤字 8/8／SOLID 14R PFS 70.4% 的中赤字 8/10／市場ミラーとの差 25R：実績 48.4% − ミラー 35.1% = Δ 13.3pt（95%区間 -26.2〜55.5、最高1R除き -3.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 13／予算で削除 0／予想で除外 23／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 24／予算で削除 11／予想で除外 16／未生成・券種なし 24／役割馬の行き先 {'BUDGET_COMPRESSED': 67, 'PURCHASED': 198}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 17R、2着が P2 役割 3R）：STATIC 3/8（平均1.75位）／STYLE_COND 3/8（平均2.0位） 救済0・喪失0／MARKET_COND 4/8（平均2.62位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 10R、2着が P2 役割 14R）：STATIC 15/15（平均2.8位）／STYLE_COND 15/15（平均2.73位） 救済0・喪失0／MARKET_COND 14/15（平均2.53位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 16 | 66,140 | RECURRING |
| P1:ROLE_W_MISS | P1 | 10 | 47,670 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 108,140 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
