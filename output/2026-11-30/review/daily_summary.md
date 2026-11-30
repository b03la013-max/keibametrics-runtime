# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 65.7%／正式推薦 PFS 85.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 13, 'NONE': 3, 'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 10 | 69.3 | 63.8 | {'CAPITAL_EFFICIENCY': 6, 'NONE': 2, 'PREDICTION_ROLE_W': 2} |
| MIZ | 12 | 5.1 | 142.0 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |
| OHI | 8 | 155.1 | 29.6 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 5} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 32／正式試行 32・発走前送信 32／本人確認 0
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 65.7%／正式推薦 85.9%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 53.3% | 73.3% | 53.3% | 16.7% | 13.3% | 6.7% | 20.0% | 1.6 |
| 正式推薦 | 30 | 36.7% | 66.7% | 66.7% | 76.7% | 100.0% | 83.3% | 26.7% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中53.3%（無作為9.7%、差+43.6）／P2 平均1.0頭 的中16.7%（無作為9.7%、差+7.0）／P3 平均1.0頭 的中13.3%（無作為9.7%、差+3.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為29.1%、差+37.6）／P2 平均6.0頭 的中76.7%（無作為58.2%、差+18.5）／P3 平均10.77頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.93/40（選択性補正込み）・能力順位 14.24/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.35/40（選択性補正込み）・能力順位 13.74/20（30R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 31.7%（同じ30Rの実績 65.7%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 156点 PFS 91.7%／WIDE 52点 PFS 33.3%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 36.6% 的中赤字 3/5／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 14R PFS 44.2% 的中赤字 3/4／市場ミラーとの差 30R：実績 65.7% − ミラー 73.1% = Δ -7.3pt（95%区間 -90.1〜66.0、最高1R除き -32.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（30R）／組だけ的中（三連単は外れ）8R・着順まで的中 8R／的中 18R のうち的中赤字 14R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 37.4%（同じ30Rの実績 85.9%）／券種別 EXACTA 558点 PFS 61.9%／TRIFECTA 1242点 PFS 96.7%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 160.4% 的中赤字 3/6／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 14R PFS 32.1% 的中赤字 9/10／市場ミラーとの差 30R：実績 85.9% − ミラー 43.6% = Δ 42.4pt（95%区間 -47.3〜175.8、最高1R除き -13.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 6／予算で削除 0／予想で除外 31／未生成・券種なし 53／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 25／予算で削除 10／予想で除外 25／未生成・券種なし 30／役割馬の行き先 {'BUDGET_COMPRESSED': 97, 'PURCHASED': 226}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 14R、2着が P2 役割 3R）：STATIC 3/16（平均3.94位）／STYLE_COND 3/16（平均3.81位） 救済0・喪失0／MARKET_COND 4/16（平均3.56位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 10R、2着が P2 役割 16R）：STATIC 17/20（平均3.25位）／STYLE_COND 17/20（平均3.25位） 救済0・喪失0／MARKET_COND 17/20（平均2.9位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 68,950 | RECURRING |
| P1:ROLE_W_MISS | P1 | 10 | 52,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 140,950 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
