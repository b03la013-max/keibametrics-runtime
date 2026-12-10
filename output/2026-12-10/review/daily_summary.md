# 地方版 2026-12-10 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 29／PAPER PFS 70.2%／正式推薦 PFS 53.4%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'NONE': 5, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 8 | 44.1 | 76.5 | {'PREDICTION_ROLE_W': 3, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| NGY | 9 | 113.2 | 45.3 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 5} |
| SON | 12 | 56.1 | 44.1 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 70.2%／正式推薦 53.4%／実購入なし
5. Learning：RESULT署名検証 29／学習状態保存 29／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 29 | 31.0% | 55.2% | 31.0% | 24.1% | 17.2% | 10.3% | 34.5% | 1.55 |
| 正式推薦 | 29 | 31.0% | 58.6% | 58.6% | 82.8% | 100.0% | 58.6% | 24.1% | 1.52 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.0%（無作為9.5%、差+21.6）／P2 平均1.0頭 的中24.1%（無作為9.5%、差+14.7）／P3 平均1.0頭 的中17.2%（無作為9.5%、差+7.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.6%（無作為28.4%、差+30.2）／P2 平均6.0頭 的中82.8%（無作為56.8%、差+26.0）／P3 平均10.79頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.76/40（選択性補正込み）・能力順位 14.14/20（29R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.24/40（選択性補正込み）・能力順位 13.69/20（29R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,700円（7.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 11R のうち的中赤字 4R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 60.1%（同じ29Rの実績 70.2%）／券種別 EXACTA 13点 PFS 20.0%／TRIFECTA 24点 PFS 25.4%／TRIO 147点 PFS 70.0%／WIDE 48点 PFS 109.6%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 91.8% 的中赤字 0/5／OPEN 3R PFS 28.2% 的中赤字 1/1／SOLID 15R PFS 68.9% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 28R：実績 72.3% − ミラー 50.4% = Δ 21.9pt（95%区間 -28.9〜90.0、最高1R除き -3.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（29R）／組だけ的中（三連単は外れ）2R・着順まで的中 7R／的中 14R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 56.7%（同じ29Rの実績 53.4%）／券種別 EXACTA 350点 PFS 64.2%／TRIFECTA 520点 PFS 46.2%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 78.7% 的中赤字 3/5／OPEN 3R PFS 19.6% 的中赤字 1/1／SOLID 15R PFS 47.0% 的中赤字 5/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 28R：実績 55.3% − ミラー 61.1% = Δ -5.8pt（95%区間 -49.1〜33.8、最高1R除き -6.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 12／予算で削除 0／予想で除外 25／未生成・券種なし 50／役割馬の行き先 {'PURCHASED': 87}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 21／予算で削除 9／予想で除外 30／未生成・券種なし 27／役割馬の行き先 {'BUDGET_COMPRESSED': 139, 'PURCHASED': 174}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 20R、2着が P2 役割 3R）：STATIC 3/9（平均3.33位）／STYLE_COND 3/9（平均3.33位） 救済1・喪失1／MARKET_COND 5/9（平均2.0位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 12R、2着が P2 役割 14R）：STATIC 15/17（平均2.88位）／STYLE_COND 14/17（平均3.0位） 救済0・喪失1／MARKET_COND 15/17（平均2.88位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 12 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 17,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 29 | 62,440 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
