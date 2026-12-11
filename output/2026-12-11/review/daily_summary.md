# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 36／PAPER PFS 27.4%／正式推薦 PFS 165.6%
- 第一失敗：{'PREDICTION_ROLE_W': 15, 'CAPITAL_EFFICIENCY': 11, 'NONE': 7, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 7 | 37.4 | 62.1 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| KNZ | 6 | 31.8 | 118.9 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 4} |
| NGY | 11 | 18.9 | 100.0 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 6, 'TICKET_SELECTION': 1} |
| SON | 12 | 26.6 | 309.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 41／正式試行 41・発走前送信 41（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 41／Signed FINAL 41／KRS5000 41／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 27.4%／正式推薦 165.6%／実購入なし
5. Learning：RESULT署名検証 36／学習状態保存 36／前Raceの学習状態を結合した正式Race 41（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 36 | 30.6% | 63.9% | 30.6% | 30.6% | 8.3% | 11.1% | 25.0% | 1.75 |
| 正式推薦 | 36 | 38.9% | 58.3% | 58.3% | 91.7% | 100.0% | 58.3% | 30.6% | 1.72 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.6%（無作為10.3%、差+20.2）／P2 平均1.0頭 的中30.6%（無作為10.3%、差+20.2）／P3 平均1.0頭 的中8.3%（無作為10.3%、差-2.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.3%（無作為31.0%、差+27.3）／P2 平均6.0頭 的中91.7%（無作為62.0%、差+29.6）／P3 平均9.94頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.36/40（選択性補正込み）・能力順位 14.7/20（36R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.8/40（選択性補正込み）・能力順位 14.22/20（36R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（9.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 0R／的中 18R のうち的中赤字 15R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 32.8%（同じ36Rの実績 27.4%）／券種別 EXACTA 21点 PFS 40.5%／TRIFECTA 40点 PFS 0.0%／TRIO 189点 PFS 19.0%／WIDE 56点 PFS 70.0%／WIN 3点 PFS 40.0%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 21.9% 的中赤字 4/5／SOLID 18R PFS 34.5% 的中赤字 11/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 35R：実績 28.9% − ミラー 41.4% = Δ -12.5pt（95%区間 -39.0〜11.8、最高1R除き -17.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（36R）／組だけ的中（三連単は外れ）1R・着順まで的中 11R／的中 18R のうち的中赤字 11R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 48.4%（同じ36Rの実績 165.6%）／券種別 EXACTA 432点 PFS 127.7%／TRIFECTA 648点 PFS 190.8%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 59.6% 的中赤字 2/5／SOLID 18R PFS 274.8% 的中赤字 9/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 35R：実績 170.3% − ミラー 54.5% = Δ 115.8pt（95%区間 -27.1〜347.6、最高1R除き 20.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 12／予算で削除 0／予想で除外 37／未生成・券種なし 59／役割馬の行き先 {'PURCHASED': 108}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 29／予算で削除 11／予想で除外 34／未生成・券種なし 34／役割馬の行き先 {'BUDGET_COMPRESSED': 142, 'PURCHASED': 216}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 25R、2着が P2 役割 4R）：STATIC 4/11（平均2.82位）／STYLE_COND 4/11（平均2.64位） 救済0・喪失0／MARKET_COND 7/11（平均2.55位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 15R、2着が P2 役割 19R）：STATIC 20/21（平均2.86位）／STYLE_COND 20/21（平均3.0位） 救済0・喪失0／MARKET_COND 20/21（平均2.67位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 15 | 45,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 11 | 22,760 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 36 | 76,760 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
