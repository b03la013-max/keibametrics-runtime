# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 42／PAPER PFS 36.3%／正式推薦 PFS 156.1%
- 第一失敗：{'PREDICTION_ROLE_W': 17, 'CAPITAL_EFFICIENCY': 12, 'NONE': 9, 'PREDICTION_ROLE_P2': 3, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 9 | 29.6 | 48.3 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| KNZ | 9 | 69.1 | 145.6 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 5} |
| NGY | 12 | 17.4 | 91.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 7, 'TICKET_SELECTION': 1} |
| SON | 12 | 26.6 | 309.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 45／正式試行 45・発走前送信 45（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 45／Signed FINAL 45／KRS5000 45／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 36.3%／正式推薦 156.1%／実購入なし
5. Learning：RESULT署名検証 42／学習状態保存 42／前Raceの学習状態を結合した正式Race 45（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 42 | 33.3% | 64.3% | 33.3% | 28.6% | 14.3% | 14.3% | 26.2% | 1.74 |
| 正式推薦 | 42 | 38.1% | 59.5% | 59.5% | 90.5% | 100.0% | 59.5% | 33.3% | 1.76 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.3%、差+23.1）／P2 平均1.0頭 的中28.6%（無作為10.3%、差+18.3）／P3 平均1.0頭 的中14.3%（無作為10.3%、差+4.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.5%（無作為30.8%、差+28.7）／P2 平均6.0頭 的中90.5%（無作為61.6%、差+28.8）／P3 平均10.02頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.86/40（選択性補正込み）・能力順位 14.52/20（42R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.98/40（選択性補正込み）・能力順位 14.28/20（42R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（11.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 2R／的中 20R のうち的中赤字 16R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 30.7%（同じ42Rの実績 36.3%）／券種別 EXACTA 27点 PFS 56.3%／TRIFECTA 56点 PFS 53.0%／TRIO 219点 PFS 22.3%／WIDE 64点 PFS 61.2%／WIN 3点 PFS 40.0%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 18.8% 的中赤字 4/5／SOLID 21R PFS 52.2% 的中赤字 12/15／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 41R：実績 38.0% − ミラー 53.0% = Δ -15.0pt（95%区間 -56.3〜24.7、最高1R除き -27.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（42R）／組だけ的中（三連単は外れ）1R・着順まで的中 14R／的中 21R のうち的中赤字 12R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 45.2%（同じ42Rの実績 156.1%）／券種別 EXACTA 506点 PFS 113.9%／TRIFECTA 754点 PFS 184.5%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 50.7% 的中赤字 2/5／SOLID 21R PFS 264.0% 的中赤字 10/16／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 41R：実績 160.0% − ミラー 57.6% = Δ 102.4pt（95%区間 -23.6〜299.0、最高1R除き 20.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、42R×3券種）：購入 18／予算で削除 0／予想で除外 41／未生成・券種なし 67／役割馬の行き先 {'PURCHASED': 126}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、42R×3券種）：購入 35／予算で削除 12／予想で除外 40／未生成・券種なし 39／役割馬の行き先 {'BUDGET_COMPRESSED': 169, 'PURCHASED': 252}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 28R、2着が P2 役割 5R）：STATIC 5/14（平均3.14位）／STYLE_COND 5/14（平均3.07位） 救済0・喪失0／MARKET_COND 8/14（平均3.14位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 25R／W外 17R、2着が P2 役割 22R）：STATIC 23/25（平均2.96位）／STYLE_COND 23/25（平均3.08位） 救済0・喪失0／MARKET_COND 23/25（平均3.12位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 17 | 51,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 12 | 25,170 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 42 | 88,170 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
