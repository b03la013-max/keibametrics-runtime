# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 46／PAPER PFS 35.6%／正式推薦 PFS 143.9%
- 第一失敗：{'PREDICTION_ROLE_W': 19, 'CAPITAL_EFFICIENCY': 13, 'NONE': 9, 'PREDICTION_ROLE_P2': 4, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 11 | 26.1 | 39.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 2} |
| KNZ | 11 | 65.3 | 124.6 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 1} |
| NGY | 12 | 17.4 | 91.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 7, 'TICKET_SELECTION': 1} |
| SON | 12 | 26.6 | 309.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 35.6%／正式推薦 143.9%／実購入なし
5. Learning：RESULT署名検証 46／学習状態保存 46／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 46 | 34.8% | 67.4% | 34.8% | 26.1% | 15.2% | 13.0% | 26.1% | 1.72 |
| 正式推薦 | 46 | 39.1% | 58.7% | 58.7% | 87.0% | 100.0% | 58.7% | 32.6% | 1.72 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.8%（無作為10.2%、差+24.6）／P2 平均1.0頭 的中26.1%（無作為10.2%、差+15.9）／P3 平均1.0頭 的中15.2%（無作為10.2%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.7%（無作為30.6%、差+28.1）／P2 平均6.0頭 的中87.0%（無作為61.2%、差+25.7）／P3 平均10.09頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.78/40（選択性補正込み）・能力順位 14.57/20（46R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.79/40（選択性補正込み）・能力順位 14.21/20（46R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（10.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 2R／的中 21R のうち的中赤字 17R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 30.6%（同じ46Rの実績 35.0%）／券種別 EXACTA 27点 PFS 56.3%／TRIFECTA 56点 PFS 53.0%／TRIO 241点 PFS 22.5%（返還 500円・1R、返還後の有効投資 23,600円で PFS 23.0%）／WIDE 72点 PFS 54.4%（返還 200円・1R、返還後の有効投資 7,000円で PFS 56.0%）／WIN 3点 PFS 40.0%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 17.7% 的中赤字 4/5／SOLID 23R PFS 51.3% 的中赤字 13/16／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 45R：実績 36.4% − ミラー 67.0% = Δ -30.6pt（95%区間 -86.8〜13.3、最高1R除き -43.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（46R）／組だけ的中（三連単は外れ）1R・着順まで的中 15R／的中 22R のうち的中赤字 13R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 42.8%（同じ46Rの実績 143.9%）／券種別 EXACTA 556点 PFS 104.3%／TRIFECTA 824点 PFS 170.6%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 46.1% 的中赤字 2/5／SOLID 23R PFS 243.7% 的中赤字 11/17／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 45R：実績 147.1% − ミラー 56.7% = Δ 90.4pt（95%区間 -28.3〜280.2、最高1R除き 15.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 19／予算で削除 0／予想で除外 44／未生成・券種なし 75／役割馬の行き先 {'PURCHASED': 138}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 37／予算で削除 12／予想で除外 46／未生成・券種なし 43／役割馬の行き先 {'BUDGET_COMPRESSED': 188, 'PURCHASED': 276}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 30R、2着が P2 役割 5R）：STATIC 5/16（平均3.31位）／STYLE_COND 5/16（平均3.19位） 救済0・喪失0／MARKET_COND 8/16（平均3.31位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 27R／W外 19R、2着が P2 役割 23R）：STATIC 24/27（平均3.11位）／STYLE_COND 24/27（平均3.19位） 救済0・喪失0／MARKET_COND 25/27（平均3.07位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 19 | 57,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 13 | 26,380 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 12,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 46 | 98,380 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
