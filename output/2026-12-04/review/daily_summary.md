# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 29／PAPER PFS 54.9%／正式推薦 PFS 207.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_W': 11, 'NONE': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 52.2 | 119.7 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| OHI | 5 | 6.8 | 161.6 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'CAPITAL_EFFICIENCY': 1} |
| SON | 12 | 82.7 | 314.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 54.9%／正式推薦 207.6%／実購入なし
5. Learning：RESULT署名検証 29／学習状態保存 29／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 29 | 31.0% | 62.1% | 31.0% | 20.7% | 27.6% | 6.9% | 34.5% | 1.83 |
| 正式推薦 | 29 | 31.0% | 62.1% | 62.1% | 86.2% | 100.0% | 75.9% | 44.8% | 1.66 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.0%（無作為10.5%、差+20.6）／P2 平均1.0頭 的中20.7%（無作為10.5%、差+10.2）／P3 平均1.0頭 的中27.6%（無作為10.5%、差+17.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.1%（無作為31.4%、差+30.7）／P2 平均5.97頭 的中86.2%（無作為62.1%、差+24.1）／P3 平均9.97頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.07/40（選択性補正込み）・能力順位 14.11/20（29R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.1/40（選択性補正込み）・能力順位 13.7/20（29R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 14R のうち的中赤字 10R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 68.9%（同じ29Rの実績 54.9%）／券種別 EXACTA 13点 PFS 53.1%／TRIFECTA 24点 PFS 0.0%／TRIO 147点 PFS 64.4%／WIDE 47点 PFS 56.2%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 91.5% 的中赤字 3/6／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 12R PFS 30.5% 的中赤字 6/7／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 27R：実績 55.8% − ミラー 60.3% = Δ -4.5pt（95%区間 -77.5〜69.0、最高1R除き -30.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（29R）／組だけ的中（三連単は外れ）8R・着順まで的中 13R／的中 22R のうち的中赤字 14R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 106.8%（同じ29Rの実績 207.6%）／券種別 EXACTA 543点 PFS 190.9%／TRIFECTA 1197点 PFS 215.1%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 125.8% 的中赤字 5/10／OPEN 2R PFS 1546.5% 的中赤字 0/1／SOLID 12R PFS 104.6% 的中赤字 8/10／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 26R：実績 228.8% − ミラー 45.0% = Δ 183.8pt（95%区間 10.0〜456.6、最高1R除き 67.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 12／予算で削除 0／予想で除外 25／未生成・券種なし 50／役割馬の行き先 {'PURCHASED': 87}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 32／予算で削除 8／予想で除外 18／未生成・券種なし 29／役割馬の行き先 {'PURCHASED': 220, 'BUDGET_COMPRESSED': 69}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 20R、2着が P2 役割 3R）：STATIC 3/9（平均2.33位）／STYLE_COND 4/9（平均2.33位） 救済1・喪失0／MARKET_COND 3/8（平均2.88位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 11R、2着が P2 役割 18R）：STATIC 18/18（平均2.67位）／STYLE_COND 18/18（平均2.67位） 救済0・喪失0／MARKET_COND 15/17（平均3.06位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 59,430 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 51,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 29 | 101,430 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 9,690 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
