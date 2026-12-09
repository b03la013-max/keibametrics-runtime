# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 32／PAPER PFS 23.9%／正式推薦 PFS 101.8%
- 第一失敗：{'NONE': 8, 'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 4 | 122.9 | 66.5 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 11 | 14.7 | 152.8 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 5 | 0.0 | 43.0 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 12 | 14.4 | 91.3 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 38／正式試行 38・発走前送信 38（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 38／Signed FINAL 38／KRS5000 38／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 23.9%／正式推薦 101.8%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 38（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 32 | 28.1% | 56.2% | 28.1% | 15.6% | 21.9% | 9.4% | 18.8% | 1.44 |
| 正式推薦 | 32 | 21.9% | 65.6% | 65.6% | 75.0% | 100.0% | 65.6% | 37.5% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.1%（無作為9.5%、差+18.6）／P2 平均1.0頭 的中15.6%（無作為9.5%、差+6.1）／P3 平均1.0頭 的中21.9%（無作為9.5%、差+12.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.6%（無作為28.4%、差+37.2）／P2 平均6.0頭 的中75.0%（無作為56.9%、差+18.1）／P3 平均10.72頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.81/40（選択性補正込み）・能力順位 13.25/20（32R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.0/40（選択性補正込み）・能力順位 13.92/20（32R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（8.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 49.4%（同じ32Rの実績 23.9%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 166点 PFS 32.5%／WIDE 50点 PFS 17.4%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 24R PFS 17.3% 的中赤字 3/4／SOLID 6R PFS 56.2% 的中赤字 1/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 30R：実績 27.2% − ミラー 32.1% = Δ -4.9pt（95%区間 -38.0〜30.6、最高1R除き -16.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（32R）／組だけ的中（三連単は外れ）4R・着順まで的中 12R／的中 14R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 41.2%（同じ32Rの実績 101.8%）／券種別 EXACTA 480点 PFS 106.6%／TRIFECTA 1440点 PFS 100.2%／荒れ度（発走前・1番人気オッズ）MID 24R PFS 95.2% 的中赤字 6/12／SOLID 6R PFS 162.1% 的中赤字 0/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 30R：実績 108.6% − ミラー 43.8% = Δ 64.8pt（95%区間 -14.8〜165.7、最高1R除き 37.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 6／予算で削除 0／予想で除外 37／未生成・券種なし 53／役割馬の行き先 {'PURCHASED': 96}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 26／予算で削除 3／予想で除外 36／未生成・券種なし 31／役割馬の行き先 {'PURCHASED': 238, 'BUDGET_COMPRESSED': 105}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 23R、2着が P2 役割 1R）：STATIC 1/9（平均4.11位）／STYLE_COND 1/9（平均3.89位） 救済0・喪失0／MARKET_COND 3/8（平均3.38位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 11R、2着が P2 役割 14R）：STATIC 17/21（平均3.81位）／STYLE_COND 18/21（平均3.86位） 救済1・喪失0／MARKET_COND 18/20（平均2.7位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 66,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 22,980 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 32 | 130,980 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
