# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 38／PAPER PFS 28.0%／正式推薦 PFS 157.4%
- 第一失敗：{'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 12, 'NONE': 7, 'PREDICTION_ROLE_P2': 3, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 8 | 33.0 | 54.4 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| KNZ | 7 | 36.1 | 104.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 5} |
| NGY | 11 | 18.9 | 100.0 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 6, 'TICKET_SELECTION': 1} |
| SON | 12 | 26.6 | 309.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 42／正式試行 42・発走前送信 42（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 42／Signed FINAL 42／KRS5000 42／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 28.0%／正式推薦 157.4%／実購入なし
5. Learning：RESULT署名検証 38／学習状態保存 38／前Raceの学習状態を結合した正式Race 42（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 38 | 34.2% | 65.8% | 34.2% | 31.6% | 10.5% | 13.2% | 26.3% | 1.76 |
| 正式推薦 | 38 | 39.5% | 60.5% | 60.5% | 89.5% | 100.0% | 60.5% | 31.6% | 1.76 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.2%（無作為10.4%、差+23.8）／P2 平均1.0頭 的中31.6%（無作為10.4%、差+21.2）／P3 平均1.0頭 的中10.5%（無作為10.4%、差+0.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.5%（無作為31.2%、差+29.4）／P2 平均6.0頭 的中89.5%（無作為62.3%、差+27.1）／P3 平均9.92頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.03/40（選択性補正込み）・能力順位 14.69/20（38R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.89/40（選択性補正込み）・能力順位 14.25/20（38R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（10.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 19R のうち的中赤字 16R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 32.8%（同じ38Rの実績 28.0%）／券種別 EXACTA 24点 PFS 42.5%／TRIFECTA 48点 PFS 8.8%／TRIO 199点 PFS 19.2%／WIDE 58点 PFS 67.6%／WIN 3点 PFS 40.0%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 20.7% 的中赤字 4/5／SOLID 19R PFS 36.1% 的中赤字 12/14／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 37R：実績 29.5% − ミラー 42.1% = Δ -12.6pt（95%区間 -38.6〜9.7、最高1R除き -17.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（38R）／組だけ的中（三連単は外れ）1R・着順まで的中 12R／的中 19R のうち的中赤字 12R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 48.4%（同じ38Rの実績 157.4%）／券種別 EXACTA 456点 PFS 121.3%／TRIFECTA 684点 PFS 181.4%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 56.3% 的中赤字 2/5／SOLID 19R PFS 261.4% 的中赤字 10/14／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 37R：実績 161.6% − ミラー 52.0% = Δ 109.6pt（95%区間 -25.7〜326.8、最高1R除き 19.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、38R×3券種）：購入 15／予算で削除 0／予想で除外 38／未生成・券種なし 61／役割馬の行き先 {'PURCHASED': 114}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、38R×3券種）：購入 31／予算で削除 12／予想で除外 36／未生成・券種なし 35／役割馬の行き先 {'BUDGET_COMPRESSED': 149, 'PURCHASED': 228}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 25R、2着が P2 役割 5R）：STATIC 5/13（平均3.23位）／STYLE_COND 5/13（平均3.08位） 救済0・喪失0／MARKET_COND 8/13（平均3.08位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 15R、2着が P2 役割 20R）：STATIC 21/23（平均3.13位）／STYLE_COND 21/23（平均3.26位） 救済0・喪失0／MARKET_COND 21/23（平均2.96位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 15 | 45,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 12 | 25,170 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 38 | 82,170 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
