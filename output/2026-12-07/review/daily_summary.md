# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 26／PAPER PFS 84.5%／正式推薦 PFS 29.4%
- 第一失敗：{'PREDICTION_ROLE_P2': 9, 'NONE': 2, 'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 5 | 248.9 | 47.3 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 11 | 87.0 | 36.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| NGY | 5 | 4.2 | 7.7 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| SAG | 5 | 20.0 | 18.6 | {'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 33／正式試行 33・発走前送信 33（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 33／Signed FINAL 33／KRS5000 33／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 84.5%／正式推薦 29.4%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 33（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 26 | 30.8% | 65.4% | 30.8% | 7.7% | 11.5% | 11.5% | 26.9% | 1.69 |
| 正式推薦 | 26 | 38.5% | 69.2% | 69.2% | 61.5% | 100.0% | 80.8% | 26.9% | 1.54 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.8%（無作為9.3%、差+21.4）／P2 平均1.0頭 的中7.7%（無作為9.3%、差-1.6）／P3 平均1.0頭 的中11.5%（無作為9.3%、差+2.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中69.2%（無作為28.0%、差+41.2）／P2 平均6.0頭 的中61.5%（無作為56.0%、差+5.5）／P3 平均10.81頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.19/40（選択性補正込み）・能力順位 14.53/20（26R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.46/40（選択性補正込み）・能力順位 13.99/20（26R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（8.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 12R のうち的中赤字 6R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 66.8%（同じ26Rの実績 84.5%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 132点 PFS 98.3%／WIDE 40点 PFS 119.2%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 112.4% 的中赤字 3/7／SOLID 11R PFS 58.3% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 25R：実績 87.3% − ミラー 131.1% = Δ -43.7pt（95%区間 -213.8〜102.0、最高1R除き -83.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（26R）／組だけ的中（三連単は外れ）6R・着順まで的中 7R／的中 12R のうち的中赤字 10R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 54.2%（同じ26Rの実績 29.4%）／券種別 EXACTA 438点 PFS 27.7%／TRIFECTA 1122点 PFS 30.1%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 21.3% 的中赤字 4/5／SOLID 11R PFS 42.4% 的中赤字 6/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 25R：実績 30.6% − ミラー 65.9% = Δ -35.3pt（95%区間 -75.0〜-3.2、最高1R除き -36.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 7／予算で削除 0／予想で除外 28／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 78}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 17／予算で削除 5／予想で除外 31／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 197, 'BUDGET_COMPRESSED': 84}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 18R、2着が P2 役割 0R）：STATIC 0/8（平均3.75位）／STYLE_COND 0/8（平均3.88位） 救済0・喪失0／MARKET_COND 3/8（平均3.0位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 8R、2着が P2 役割 9R）：STATIC 13/18（平均4.39位）／STYLE_COND 13/18（平均4.33位） 救済1・喪失1／MARKET_COND 15/17（平均2.76位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 10 | 35,800 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 9 | 54,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 34,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 26 | 119,800 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
