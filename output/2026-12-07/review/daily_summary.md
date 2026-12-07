# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 36／PAPER PFS 72.3%／正式推薦 PFS 30.9%
- 第一失敗：{'PREDICTION_ROLE_P2': 11, 'NONE': 3, 'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 13}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 8 | 174.5 | 58.4 | {'PREDICTION_ROLE_P2': 3, 'NONE': 2, 'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 12 | 86.3 | 35.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| NGY | 8 | 3.0 | 8.6 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 2} |
| SAG | 8 | 18.1 | 18.0 | {'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 41／正式試行 41・発走前送信 41（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 41／Signed FINAL 41／KRS5000 41／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 72.3%／正式推薦 30.9%／実購入なし
5. Learning：RESULT署名検証 36／学習状態保存 36／前Raceの学習状態を結合した正式Race 41（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 36 | 30.6% | 61.1% | 30.6% | 8.3% | 13.9% | 8.3% | 27.8% | 1.61 |
| 正式推薦 | 36 | 36.1% | 75.0% | 75.0% | 63.9% | 100.0% | 83.3% | 27.8% | 1.64 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.6%（無作為9.3%、差+21.3）／P2 平均1.0頭 的中8.3%（無作為9.3%、差-0.9）／P3 平均1.0頭 的中13.9%（無作為9.3%、差+4.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中75.0%（無作為27.8%、差+47.2）／P2 平均6.0頭 的中63.9%（無作為55.6%、差+8.3）／P3 平均10.89頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.06/40（選択性補正込み）・能力順位 14.4/20（36R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.42/40（選択性補正込み）・能力順位 14.24/20（36R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（6.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 15R のうち的中赤字 8R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 60.0%（同じ36Rの実績 70.5%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 184点 PFS 78.6%／WIDE 60点 PFS 89.2%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 94.5% 的中赤字 3/7／OPEN 2R PFS 90.0% 的中赤字 0/1／SOLID 16R PFS 48.3% 的中赤字 5/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 35R：実績 72.3% − ミラー 106.8% = Δ -34.6pt（95%区間 -161.3〜69.7、最高1R除き -63.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（36R）／組だけ的中（三連単は外れ）9R・着順まで的中 10R／的中 19R のうち的中赤字 16R／損益分岐の倍率 平均 58.9倍／同じ点数を無作為に選んだ場合の期待PFS 44.7%（同じ36Rの実績 30.4%）／券種別 EXACTA 612点 PFS 31.0%／TRIFECTA 1548点 PFS 30.1%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 20.1% 的中赤字 5/6／OPEN 2R PFS 74.6% 的中赤字 2/2／SOLID 16R PFS 40.7% 的中赤字 9/11／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 35R：実績 31.2% − ミラー 56.2% = Δ -25.0pt（95%区間 -54.6〜-1.7、最高1R除き -25.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 10／予算で削除 0／予想で除外 35／未生成・券種なし 63／役割馬の行き先 {'PURCHASED': 108}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 27／予算で削除 10／予想で除外 37／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 277, 'BUDGET_COMPRESSED': 115}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 25R、2着が P2 役割 1R）：STATIC 1/11（平均3.91位）／STYLE_COND 1/11（平均4.0位） 救済0・喪失0／MARKET_COND 4/11（平均2.73位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 27R／W外 9R、2着が P2 役割 16R）：STATIC 21/27（平均4.04位）／STYLE_COND 20/27（平均3.96位） 救済1・喪失2／MARKET_COND 23/26（平均2.88位） 救済4・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 16 | 57,020 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 11 | 66,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 40,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 36 | 159,020 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
