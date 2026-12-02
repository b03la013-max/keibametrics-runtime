# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 55.7%／正式推薦 PFS 33.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 12, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 35.0 | 37.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4} |
| OHI | 7 | 40.0 | 22.5 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 87.8 | 35.3 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 55.7%／正式推薦 33.1%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 29.0% | 74.2% | 29.0% | 12.9% | 3.2% | 6.5% | 25.8% | 1.61 |
| 正式推薦 | 31 | 41.9% | 61.3% | 61.3% | 77.4% | 100.0% | 80.6% | 25.8% | 1.61 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.0%（無作為9.9%、差+19.1）／P2 平均1.0頭 的中12.9%（無作為9.9%、差+3.0）／P3 平均1.0頭 的中3.2%（無作為9.9%、差-6.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.3%（無作為29.6%、差+31.6）／P2 平均6.0頭 的中77.4%（無作為59.3%、差+18.1）／P3 平均10.39頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.48/40（選択性補正込み）・能力順位 14.16/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.26/40（選択性補正込み）・能力順位 13.83/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 1R／的中 13R のうち的中赤字 8R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 49.2%（同じ31Rの実績 55.7%）／券種別 EXACTA 13点 PFS 34.6%／TRIFECTA 24点 PFS 83.3%／TRIO 163点 PFS 58.3%／WIDE 52点 PFS 42.3%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 57.8% 的中赤字 2/4／SOLID 15R PFS 56.7% 的中赤字 4/7／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 28R：実績 58.9% − ミラー 29.7% = Δ 29.2pt（95%区間 -17.6〜82.7、最高1R除き 12.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）10R・着順まで的中 8R／的中 20R のうち的中赤字 18R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 50.6%（同じ31Rの実績 33.1%）／券種別 EXACTA 588点 PFS 59.5%／TRIFECTA 1272点 PFS 20.9%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 47.6% 的中赤字 9/11／SOLID 15R PFS 19.0% 的中赤字 8/8／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 28R：実績 34.0% − ミラー 26.1% = Δ 7.8pt（95%区間 -9.4〜28.5、最高1R除き 0.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 10／予算で削除 0／予想で除外 29／未生成・券種なし 54／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 27／予算で削除 11／予想で除外 25／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 242, 'BUDGET_COMPRESSED': 80}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 22R、2着が P2 役割 2R）：STATIC 2/9（平均3.0位）／STYLE_COND 4/9（平均2.89位） 救済2・喪失0／MARKET_COND 3/9（平均3.11位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 12R、2着が P2 役割 14R）：STATIC 16/19（平均3.79位）／STYLE_COND 17/19（平均3.63位） 救済1・喪失0／MARKET_COND 15/17（平均3.29位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 18 | 64,700 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 49,730 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 130,700 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
