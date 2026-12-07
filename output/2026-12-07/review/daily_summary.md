# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 45／PAPER PFS 67.2%／正式推薦 PFS 28.9%
- 第一失敗：{'PREDICTION_ROLE_P2': 12, 'NONE': 3, 'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 17}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 11 | 133.9 | 48.5 | {'PREDICTION_ROLE_P2': 3, 'NONE': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3} |
| MIZ | 12 | 86.3 | 35.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| NGY | 11 | 2.1 | 7.5 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 3} |
| SAG | 11 | 42.3 | 22.7 | {'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 48／正式試行 48・発走前送信 48（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 48／Signed FINAL 48／KRS5000 48／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 67.2%／正式推薦 28.9%／実購入なし
5. Learning：RESULT署名検証 45／学習状態保存 45／前Raceの学習状態を結合した正式Race 48（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 45 | 31.1% | 62.2% | 31.1% | 11.1% | 17.8% | 8.9% | 28.9% | 1.6 |
| 正式推薦 | 45 | 40.0% | 71.1% | 71.1% | 68.9% | 100.0% | 80.0% | 26.7% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.1%（無作為9.2%、差+21.9）／P2 平均1.0頭 的中11.1%（無作為9.2%、差+1.9）／P3 平均1.0頭 的中17.8%（無作為9.2%、差+8.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中71.1%（無作為27.5%、差+43.6）／P2 平均6.0頭 的中68.9%（無作為55.0%、差+13.8）／P3 平均11.02頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.53/40（選択性補正込み）・能力順位 14.35/20（45R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.28/40（選択性補正込み）・能力順位 14.16/20（45R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（6.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）13R・着順まで的中 0R／的中 18R のうち的中赤字 10R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 52.5%（同じ45Rの実績 65.9%）／券種別 EXACTA 18点 PFS 34.4%／TRIFECTA 32点 PFS 0.0%／TRIO 233点 PFS 73.2%／WIDE 76点 PFS 76.8%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 23R PFS 80.8% 的中赤字 3/8／OPEN 2R PFS 90.0% 的中赤字 0/1／SOLID 19R PFS 50.4% 的中赤字 7/9／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 44R：実績 67.2% − ミラー 89.3% = Δ -22.1pt（95%区間 -120.7〜62.4、最高1R除き -44.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（45R）／組だけ的中（三連単は外れ）11R・着順まで的中 12R／的中 24R のうち的中赤字 21R／損益分岐の倍率 平均 59.1倍／同じ点数を無作為に選んだ場合の期待PFS 39.7%（同じ45Rの実績 28.4%）／券種別 EXACTA 771点 PFS 32.9%／TRIFECTA 1929点 PFS 26.7%／荒れ度（発走前・1番人気オッズ）MID 23R PFS 20.2% 的中赤字 7/8／OPEN 2R PFS 74.6% 的中赤字 2/2／SOLID 19R PFS 37.6% 的中赤字 12/14／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 44R：実績 29.1% − ミラー 49.4% = Δ -20.3pt（95%区間 -44.1〜-0.9、最高1R除き -20.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 14／予算で削除 0／予想で除外 42／未生成・券種なし 79／役割馬の行き先 {'PURCHASED': 135}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 34／予算で削除 12／予想で除外 46／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 345, 'BUDGET_COMPRESSED': 151}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 31R、2着が P2 役割 2R）：STATIC 2/14（平均3.86位）／STYLE_COND 2/14（平均3.93位） 救済0・喪失0／MARKET_COND 4/14（平均2.57位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 32R／W外 13R、2着が P2 役割 20R）：STATIC 26/32（平均3.94位）／STYLE_COND 25/32（平均3.91位） 救済1・喪失2／MARKET_COND 27/31（平均2.94位） 救済4・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 21 | 75,850 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 64,130 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 12 | 72,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 45 | 201,850 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
