# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 20／PAPER PFS 121.5%／正式推薦 PFS 81.9%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 9 | 116.0 | 69.6 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 1} |
| OHI | 2 | 475.0 | 429.9 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 9 | 48.6 | 16.9 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 26／正式試行 26・発走前送信 26（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 26／Signed FINAL 26／KRS5000 26／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 121.5%／正式推薦 81.9%／実購入なし
5. Learning：RESULT署名検証 20／学習状態保存 20／前Raceの学習状態を結合した正式Race 26（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 20 | 45.0% | 75.0% | 45.0% | 25.0% | 15.0% | 15.0% | 40.0% | 1.7 |
| 正式推薦 | 20 | 55.0% | 70.0% | 70.0% | 80.0% | 100.0% | 95.0% | 45.0% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中45.0%（無作為10.0%、差+35.0）／P2 平均1.0頭 的中25.0%（無作為10.0%、差+15.0）／P3 平均1.0頭 的中15.0%（無作為10.0%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中70.0%（無作為30.0%、差+40.0）／P2 平均6.0頭 的中80.0%（無作為60.0%、差+20.0）／P3 平均10.25頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.8/40（選択性補正込み）・能力順位 14.37/20（20R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.76/40（選択性補正込み）・能力順位 14.1/20（20R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（7.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 0R／的中 12R のうち的中赤字 6R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 41.3%（同じ20Rの実績 121.5%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 104点 PFS 156.2%／WIDE 34点 PFS 58.8%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 188.1% 的中赤字 1/3／OPEN 1R PFS 230.0% 的中赤字 0/1／SOLID 10R PFS 92.0% 的中赤字 4/7／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 16R：実績 129.6% − ミラー 72.5% = Δ 57.0pt（95%区間 -65.9〜230.8、最高1R除き 2.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（20R）／組だけ的中（三連単は外れ）4R・着順まで的中 9R／的中 15R のうち的中赤字 10R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 23.4%（同じ20Rの実績 81.9%）／券種別 EXACTA 366点 PFS 59.1%／TRIFECTA 834点 PFS 92.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 143.2% 的中赤字 4/5／OPEN 1R PFS 6.0% 的中赤字 1/1／SOLID 10R PFS 51.2% 的中赤字 5/8／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 16R：実績 89.0% − ミラー 44.6% = Δ 44.5pt（95%区間 -16.4〜146.4、最高1R除き 1.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 10／予算で削除 0／予想で除外 15／未生成・券種なし 35／役割馬の行き先 {'PURCHASED': 60}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 23／予算で削除 5／予想で除外 14／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 156, 'BUDGET_COMPRESSED': 49}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 11R、2着が P2 役割 4R）：STATIC 4/9（平均2.44位）／STYLE_COND 4/9（平均2.56位） 救済0・喪失0／MARKET_COND 3/8（平均1.75位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 6R、2着が P2 役割 10R）：STATIC 11/14（平均3.79位）／STYLE_COND 11/14（平均3.86位） 救済0・喪失0／MARKET_COND 11/11（平均2.45位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 10 | 42,620 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 24,300 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 20 | 72,620 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
