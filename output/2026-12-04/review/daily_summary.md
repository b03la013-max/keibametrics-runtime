# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 42.4%／正式推薦 PFS 239.3%
- 第一失敗：{'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 8, 'NONE': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 9 | 61.6 | 134.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 3, 'NONE': 1} |
| OHI | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| SON | 9 | 28.3 | 370.4 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 24／正式試行 24・発走前送信 24（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 42.4%／正式推薦 239.3%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 31.6% | 57.9% | 31.6% | 26.3% | 42.1% | 10.5% | 42.1% | 1.84 |
| 正式推薦 | 19 | 26.3% | 57.9% | 57.9% | 84.2% | 100.0% | 73.7% | 47.4% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.6%（無作為10.4%、差+21.2）／P2 平均1.0頭 的中26.3%（無作為10.4%、差+15.9）／P3 平均1.0頭 的中42.1%（無作為10.4%、差+31.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.9%（無作為31.2%、差+26.6）／P2 平均5.95頭 的中84.2%（無作為61.4%、差+22.8）／P3 平均9.95頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.63/40（選択性補正込み）・能力順位 14.17/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.83/40（選択性補正込み）・能力順位 13.52/20（19R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（11.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 0R／的中 10R のうち的中赤字 7R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 66.9%（同じ19Rの実績 42.4%）／券種別 EXACTA 13点 PFS 53.1%／TRIFECTA 24点 PFS 0.0%／TRIO 95点 PFS 54.3%／WIDE 27点 PFS 36.3%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 78.6% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 11R PFS 30.7% 的中赤字 5/6／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 17R：実績 41.7% − ミラー 44.3% = Δ -2.7pt（95%区間 -66.3〜56.5、最高1R除き -16.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（19R）／組だけ的中（三連単は外れ）4R・着順まで的中 9R／的中 14R のうち的中赤字 10R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 100.8%（同じ19Rの実績 239.3%）／券種別 EXACTA 342点 PFS 175.7%／TRIFECTA 798点 PFS 266.6%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 34.3% 的中赤字 2/3／OPEN 1R PFS 3093.0% 的中赤字 0/1／SOLID 11R PFS 113.5% 的中赤字 7/9／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 16R：実績 279.8% − ミラー 41.6% = Δ 238.2pt（95%区間 -3.6〜626.2、最高1R除き 47.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 10／予算で削除 0／予想で除外 17／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 21／予算で削除 4／予想で除外 13／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 142, 'BUDGET_COMPRESSED': 47}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 13R、2着が P2 役割 2R）：STATIC 2/6（平均2.33位）／STYLE_COND 3/6（平均2.17位） 救済1・喪失0／MARKET_COND 1/5（平均3.6位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 8R、2着が P2 役割 11R）：STATIC 11/11（平均2.64位）／STYLE_COND 11/11（平均2.55位） 救済0・喪失0／MARKET_COND 8/10（平均3.5位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 10 | 42,300 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 39,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 72,300 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,210 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
