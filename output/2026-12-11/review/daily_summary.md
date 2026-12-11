# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 39／PAPER PFS 27.5%／正式推薦 PFS 153.3%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 12, 'NONE': 7, 'PREDICTION_ROLE_P2': 3, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 8 | 33.0 | 54.4 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| KNZ | 7 | 36.1 | 104.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 5} |
| NGY | 12 | 17.4 | 91.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 7, 'TICKET_SELECTION': 1} |
| SON | 12 | 26.6 | 309.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 43／正式試行 43・発走前送信 43（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 43／Signed FINAL 43／KRS5000 43／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 27.5%／正式推薦 153.3%／実購入なし
5. Learning：RESULT署名検証 39／学習状態保存 39／前Raceの学習状態を結合した正式Race 43（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 39 | 33.3% | 64.1% | 33.3% | 30.8% | 10.3% | 12.8% | 25.6% | 1.72 |
| 正式推薦 | 39 | 38.5% | 59.0% | 59.0% | 89.7% | 100.0% | 59.0% | 30.8% | 1.74 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.3%、差+23.0）／P2 平均1.0頭 的中30.8%（無作為10.3%、差+20.4）／P3 平均1.0頭 的中10.3%（無作為10.3%、差-0.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.0%（無作為31.0%、差+28.0）／P2 平均6.0頭 的中89.7%（無作為62.0%、差+27.7）／P3 平均9.97頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.62/40（選択性補正込み）・能力順位 14.52/20（39R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.69/40（選択性補正込み）・能力順位 14.15/20（39R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（10.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 19R のうち的中赤字 16R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 32.6%（同じ39Rの実績 27.5%）／券種別 EXACTA 24点 PFS 42.5%／TRIFECTA 48点 PFS 8.8%／TRIO 204点 PFS 18.8%／WIDE 60点 PFS 65.3%／WIN 3点 PFS 40.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 19.7% 的中赤字 4/5／SOLID 19R PFS 36.1% 的中赤字 12/14／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 38R：実績 28.8% − ミラー 54.3% = Δ -25.4pt（95%区間 -63.4〜4.8、最高1R除き -30.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（39R）／組だけ的中（三連単は外れ）1R・着順まで的中 12R／的中 19R のうち的中赤字 12R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 47.7%（同じ39Rの実績 153.3%）／券種別 EXACTA 470点 PFS 117.7%／TRIFECTA 700点 PFS 177.3%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 53.4% 的中赤字 2/5／SOLID 19R PFS 261.4% 的中赤字 10/14／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 38R：実績 157.4% − ミラー 50.7% = Δ 106.7pt（95%区間 -22.8〜323.2、最高1R除き 18.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、39R×3券種）：購入 15／予算で削除 0／予想で除外 39／未生成・券種なし 63／役割馬の行き先 {'PURCHASED': 117}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、39R×3券種）：購入 31／予算で削除 12／予想で除外 38／未生成・券種なし 36／役割馬の行き先 {'BUDGET_COMPRESSED': 155, 'PURCHASED': 234}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 26R、2着が P2 役割 5R）：STATIC 5/13（平均3.23位）／STYLE_COND 5/13（平均3.08位） 救済0・喪失0／MARKET_COND 8/13（平均3.08位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 16R、2着が P2 役割 20R）：STATIC 21/23（平均3.13位）／STYLE_COND 21/23（平均3.26位） 救済0・喪失0／MARKET_COND 21/23（平均2.96位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 12 | 25,170 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 39 | 85,170 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
