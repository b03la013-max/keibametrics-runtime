# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 33／PAPER PFS 81.1%／正式推薦 PFS 79.5%
- 第一失敗：{'CAPITAL_EFFICIENCY': 14, 'NONE': 3, 'PREDICTION_ROLE_W': 12, 'PREDICTION_ROLE_P2': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 11 | 64.2 | 58.0 | {'CAPITAL_EFFICIENCY': 6, 'NONE': 2, 'PREDICTION_ROLE_W': 3} |
| MIZ | 12 | 5.1 | 142.0 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |
| OHI | 10 | 198.7 | 28.1 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 6} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 34／正式試行 34・発走前送信 34／本人確認 0
2. 計算完走：Full29 34／Signed FINAL 34／KRS5000 34／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 81.1%／正式推薦 79.5%／実購入なし
5. Learning：RESULT署名検証 33／学習状態保存 33／前Raceの学習状態を結合した正式Race 34（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 33 | 51.5% | 69.7% | 51.5% | 21.2% | 12.1% | 6.1% | 24.2% | 1.61 |
| 正式推薦 | 33 | 36.4% | 63.6% | 63.6% | 78.8% | 100.0% | 81.8% | 24.2% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中51.5%（無作為9.6%、差+41.9）／P2 平均1.0頭 的中21.2%（無作為9.6%、差+11.6）／P3 平均1.0頭 的中12.1%（無作為9.6%、差+2.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為28.9%、差+34.7）／P2 平均6.0頭 的中78.8%（無作為57.8%、差+21.0）／P3 平均10.82頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.03/40（選択性補正込み）・能力順位 14.37/20（33R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.45/40（選択性補正込み）・能力順位 13.82/20（33R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（6.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 0R／的中 12R のうち的中赤字 6R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 30.7%（同じ33Rの実績 81.1%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 171点 PFS 109.1%／WIDE 58点 PFS 48.8%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 64.5% 的中赤字 3/6／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 16R PFS 56.3% 的中赤字 3/5／市場ミラーとの差 33R：実績 81.1% − ミラー 70.1% = Δ 11.0pt（95%区間 -67.6〜90.2、最高1R除き -11.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（33R）／組だけ的中（三連単は外れ）10R・着順まで的中 8R／的中 20R のうち的中赤字 16R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 36.0%（同じ33Rの実績 79.5%）／券種別 EXACTA 615点 PFS 60.5%／TRIFECTA 1365点 PFS 88.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 150.2% 的中赤字 4/7／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 16R PFS 29.7% 的中赤字 10/11／市場ミラーとの差 33R：実績 79.5% − ミラー 43.9% = Δ 35.5pt（95%区間 -49.1〜159.9、最高1R除き -15.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 8／予算で削除 0／予想で除外 32／未生成・券種なし 59／役割馬の行き先 {'PURCHASED': 99}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 27／予算で削除 11／予想で除外 28／未生成・券種なし 33／役割馬の行き先 {'BUDGET_COMPRESSED': 108, 'PURCHASED': 249}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 16R、2着が P2 役割 4R）：STATIC 4/17（平均3.76位）／STYLE_COND 4/17（平均3.65位） 救済0・喪失0／MARKET_COND 4/17（平均3.59位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 12R、2着が P2 役割 17R）：STATIC 18/21（平均3.19位）／STYLE_COND 18/21（平均3.19位） 救済0・喪失0／MARKET_COND 18/21（平均2.95位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 16 | 78,290 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 62,850 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 33 | 156,290 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
