# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 46／PAPER PFS 65.9%／正式推薦 PFS 36.3%
- 第一失敗：{'PREDICTION_ROLE_P2': 12, 'NONE': 4, 'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 17}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 11 | 133.9 | 48.5 | {'PREDICTION_ROLE_P2': 3, 'NONE': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3} |
| MIZ | 12 | 86.3 | 35.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| NGY | 12 | 1.9 | 39.2 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 3, 'NONE': 1} |
| SAG | 11 | 42.3 | 22.7 | {'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 48／正式試行 48・発走前送信 48（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 48／Signed FINAL 48／KRS5000 48／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 65.9%／正式推薦 36.3%／実購入なし
5. Learning：RESULT署名検証 46／学習状態保存 46／前Raceの学習状態を結合した正式Race 48（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 46 | 30.4% | 60.9% | 30.4% | 10.9% | 17.4% | 8.7% | 28.3% | 1.59 |
| 正式推薦 | 46 | 39.1% | 71.7% | 71.7% | 69.6% | 100.0% | 80.4% | 26.1% | 1.61 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.4%（無作為9.2%、差+21.3）／P2 平均1.0頭 的中10.9%（無作為9.2%、差+1.7）／P3 平均1.0頭 的中17.4%（無作為9.2%、差+8.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中71.7%（無作為27.5%、差+44.3）／P2 平均6.0頭 的中69.6%（無作為54.9%、差+14.6）／P3 平均11.04頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.3/40（選択性補正込み）・能力順位 14.34/20（46R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.44/40（選択性補正込み）・能力順位 14.22/20（46R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（6.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）13R・着順まで的中 0R／的中 18R のうち的中赤字 10R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 52.9%（同じ46Rの実績 64.7%）／券種別 EXACTA 18点 PFS 34.4%／TRIFECTA 32点 PFS 0.0%／TRIO 238点 PFS 71.7%／WIDE 78点 PFS 74.9%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 24R PFS 77.8% 的中赤字 3/8／OPEN 2R PFS 90.0% 的中赤字 0/1／SOLID 19R PFS 50.4% 的中赤字 7/9／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 45R：実績 65.9% − ミラー 87.5% = Δ -21.6pt（95%区間 -120.1〜58.0、最高1R除き -43.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（46R）／組だけ的中（三連単は外れ）12R・着順まで的中 12R／的中 25R のうち的中赤字 21R／損益分岐の倍率 平均 59.2倍／同じ点数を無作為に選んだ場合の期待PFS 40.9%（同じ46Rの実績 35.8%）／券種別 EXACTA 789点 PFS 60.1%／TRIFECTA 1971点 PFS 26.1%／荒れ度（発走前・1番人気オッズ）MID 24R PFS 34.7% 的中赤字 7/9／OPEN 2R PFS 74.6% 的中赤字 2/2／SOLID 19R PFS 37.6% 的中赤字 12/14／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 45R：実績 36.6% − ミラー 56.5% = Δ -19.9pt（95%区間 -43.1〜-1.2、最高1R除き -20.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 14／予算で削除 0／予想で除外 43／未生成・券種なし 81／役割馬の行き先 {'PURCHASED': 138}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 35／予算で削除 13／予想で除外 46／未生成・券種なし 44／役割馬の行き先 {'PURCHASED': 352, 'BUDGET_COMPRESSED': 156}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 32R、2着が P2 役割 2R）：STATIC 2/14（平均3.86位）／STYLE_COND 2/14（平均3.93位） 救済0・喪失0／MARKET_COND 4/14（平均2.57位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 33R／W外 13R、2着が P2 役割 21R）：STATIC 27/33（平均3.91位）／STYLE_COND 26/33（平均3.88位） 救済1・喪失2／MARKET_COND 28/32（平均3.0位） 救済4・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 21 | 75,850 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 64,130 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 12 | 72,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 46 | 201,850 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
