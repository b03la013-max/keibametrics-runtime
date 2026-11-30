# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 63.9%／正式推薦 PFS 83.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 13, 'NONE': 3, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 11 | 64.2 | 58.0 | {'CAPITAL_EFFICIENCY': 6, 'NONE': 2, 'PREDICTION_ROLE_W': 3} |
| MIZ | 12 | 5.1 | 142.0 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |
| OHI | 8 | 155.1 | 29.6 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 5} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 33／正式試行 33・発走前送信 33／本人確認 0
2. 計算完走：Full29 33／Signed FINAL 33／KRS5000 33／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 63.9%／正式推薦 83.2%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 33（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 51.6% | 71.0% | 51.6% | 16.1% | 12.9% | 6.5% | 19.4% | 1.58 |
| 正式推薦 | 31 | 35.5% | 64.5% | 64.5% | 77.4% | 100.0% | 80.6% | 25.8% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中51.6%（無作為9.7%、差+41.9）／P2 平均1.0頭 的中16.1%（無作為9.7%、差+6.4）／P3 平均1.0頭 的中12.9%（無作為9.7%、差+3.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.5%（無作為29.1%、差+35.4）／P2 平均6.0頭 的中77.4%（無作為58.2%、差+19.2）／P3 平均10.74頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.61/40（選択性補正込み）・能力順位 14.21/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.24/40（選択性補正込み）・能力順位 13.68/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 31.6%（同じ31Rの実績 63.9%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 161点 PFS 88.9%／WIDE 54点 PFS 32.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 36.6% 的中赤字 3/5／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 15R PFS 41.8% 的中赤字 3/4／市場ミラーとの差 31R：実績 63.9% − ミラー 71.0% = Δ -7.1pt（95%区間 -83.3〜71.2、最高1R除き -32.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）8R・着順まで的中 8R／的中 18R のうち的中赤字 14R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 37.8%（同じ31Rの実績 83.2%）／券種別 EXACTA 579点 PFS 59.7%／TRIFECTA 1281点 PFS 93.8%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 160.4% 的中赤字 3/6／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 15R PFS 29.9% 的中赤字 9/10／市場ミラーとの差 31R：実績 83.2% − ミラー 42.2% = Δ 41.0pt（95%区間 -43.0〜165.7、最高1R除き -12.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 6／予算で削除 0／予想で除外 32／未生成・券種なし 55／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 25／予算で削除 10／予想で除外 27／未生成・券種なし 31／役割馬の行き先 {'BUDGET_COMPRESSED': 99, 'PURCHASED': 234}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 15R、2着が P2 役割 3R）：STATIC 3/16（平均3.94位）／STYLE_COND 3/16（平均3.81位） 救済0・喪失0／MARKET_COND 4/16（平均3.56位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 11R、2着が P2 役割 16R）：STATIC 17/20（平均3.25位）／STYLE_COND 17/20（平均3.25位） 救済0・喪失0／MARKET_COND 17/20（平均2.9位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 68,950 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 58,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 146,950 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
