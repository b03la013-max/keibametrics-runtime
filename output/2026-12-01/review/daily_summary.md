# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 33／PAPER PFS 114.4%／正式推薦 PFS 40.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 13, 'NONE': 1, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 11 | 121.6 | 22.7 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 5} |
| MIZ | 12 | 177.6 | 67.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |
| OHI | 10 | 23.4 | 26.4 | {'PREDICTION_ROLE_W': 4, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36／本人確認 0
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 114.4%／正式推薦 40.2%／実購入なし
5. Learning：RESULT署名検証 33／学習状態保存 33／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 33 | 33.3% | 66.7% | 33.3% | 15.2% | 12.1% | 12.1% | 33.3% | 1.52 |
| 正式推薦 | 33 | 30.3% | 60.6% | 60.6% | 81.8% | 100.0% | 84.8% | 24.2% | 1.39 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.8%、差+23.6）／P2 平均1.0頭 的中15.2%（無作為9.8%、差+5.4）／P3 平均1.0頭 的中12.1%（無作為9.8%、差+2.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.6%（無作為29.3%、差+31.4）／P2 平均5.97頭 的中81.8%（無作為57.9%、差+23.9）／P3 平均10.73頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.06/40（選択性補正込み）・能力順位 14.0/20（33R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.02/40（選択性補正込み）・能力順位 12.85/20（33R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（10.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 2R／的中 17R のうち的中赤字 12R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 46.2%（同じ33Rの実績 114.4%）／券種別 EXACTA 21点 PFS 91.0%／TRIFECTA 40点 PFS 123.0%／TRIO 167点 PFS 142.0%／WIDE 50点 PFS 29.4%／WIN 3点 PFS 43.3%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 172.9% 的中赤字 4/7／SOLID 18R PFS 72.6% 的中赤字 8/10／市場ミラーとの差 33R：実績 114.4% − ミラー 67.8% = Δ 46.6pt（95%区間 -51.9〜166.0、最高1R除き 0.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（33R）／組だけ的中（三連単は外れ）8R・着順まで的中 8R／的中 22R のうち的中赤字 20R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 71.9%（同じ33Rの実績 40.2%）／券種別 EXACTA 621点 PFS 54.0%／TRIFECTA 1359点 PFS 33.9%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 17.2% 的中赤字 9/9／SOLID 18R PFS 59.4% 的中赤字 11/13／市場ミラーとの差 33R：実績 40.2% − ミラー 33.0% = Δ 7.2pt（95%区間 -24.2〜43.7、最高1R除き -5.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 17／予算で削除 0／予想で除外 29／未生成・券種なし 53／役割馬の行き先 {'PURCHASED': 99}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 30／予算で削除 13／予想で除外 25／未生成・券種なし 31／役割馬の行き先 {'BUDGET_COMPRESSED': 97, 'PURCHASED': 257}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 22R、2着が P2 役割 4R）：STATIC 4/11（平均2.82位）／STYLE_COND 3/11（平均3.0位） 救済0・喪失1／MARKET_COND 4/11（平均3.0位） 救済3・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 13R、2着が P2 役割 17R）：STATIC 18/20（平均3.45位）／STYLE_COND 18/20（平均3.3位） 救済0・喪失0／MARKET_COND 17/20（平均2.9位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 20 | 83,050 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 64,080 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 33 | 149,050 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
