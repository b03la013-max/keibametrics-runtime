# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 29／PAPER PFS 86.2%／正式推薦 PFS 38.5%
- 第一失敗：{'NONE': 3, 'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 2 | 8.0 | 88.8 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| KSM | 9 | 25.3 | 14.6 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 9 | 173.3 | 40.2 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| SON | 9 | 85.3 | 48.3 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 38／正式試行 38・発走前送信 38（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 38／Signed FINAL 38／KRS5000 38／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 86.2%／正式推薦 38.5%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 38（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 29 | 41.4% | 58.6% | 41.4% | 20.7% | 6.9% | 10.3% | 31.0% | 1.52 |
| 正式推薦 | 29 | 31.0% | 65.5% | 65.5% | 86.2% | 100.0% | 65.5% | 13.8% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中41.4%（無作為10.4%、差+31.0）／P2 平均1.0頭 的中20.7%（無作為10.4%、差+10.3）／P3 平均1.0頭 的中6.9%（無作為10.4%、差-3.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.5%（無作為31.2%、差+34.3）／P2 平均6.0頭 的中86.2%（無作為62.4%、差+23.8）／P3 平均9.86頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.28/40（選択性補正込み）・能力順位 14.23/20（29R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.57/40（選択性補正込み）・能力順位 13.8/20（29R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 0R／的中 14R のうち的中赤字 10R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 27.8%（同じ29Rの実績 85.0%）／券種別 EXACTA 9点 PFS 220.0%／TRIFECTA 8点 PFS 0.0%／TRIO 145点 PFS 92.3%（返還 300円・1R、返還後の有効投資 14,200円で PFS 94.2%）／WIDE 50点 PFS 47.0%／WIN 3点 PFS 186.7%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 180.7% 的中赤字 2/5／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 23.1% 的中赤字 7/8／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 27R：実績 87.8% − ミラー 65.2% = Δ 22.6pt（95%区間 -61.7〜145.5、最高1R除き -29.3pt）／市場ミラー対象外 2/29R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（29R）／組だけ的中（三連単は外れ）2R・着順まで的中 4R／的中 17R のうち的中赤字 14R／損益分岐の倍率 平均 29.5倍／同じ点数を無作為に選んだ場合の期待PFS 22.9%（同じ29Rの実績 37.9%）／券種別 EXACTA 348点 PFS 68.0%（返還 500円・1R、返還後の有効投資 34,300円で PFS 69.0%）／TRIFECTA 522点 PFS 17.8%（返還 1,000円・1R、返還後の有効投資 51,200円で PFS 18.1%）／荒れ度（発走前・1番人気オッズ）MID 12R PFS 20.7% 的中赤字 6/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 54.3% 的中赤字 6/9／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 27R：実績 36.9% − ミラー 73.1% = Δ -36.2pt（95%区間 -92.5〜11.7、最高1R除き -44.8pt）／市場ミラー対象外 2/29R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 11／予算で削除 0／予想で除外 23／未生成・券種なし 53／役割馬の行き先 {'PURCHASED': 87}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 21／予算で削除 15／予想で除外 22／未生成・券種なし 29／役割馬の行き先 {'BUDGET_COMPRESSED': 112, 'PURCHASED': 174}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 17R、2着が P2 役割 3R）：STATIC 3/12（平均2.58位）／STYLE_COND 3/12（平均2.75位） 救済1・喪失1／MARKET_COND 5/11（平均1.73位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 10R、2着が P2 役割 18R）：STATIC 19/19（平均2.58位）／STYLE_COND 18/19（平均2.53位） 救済0・喪失1／MARKET_COND 16/17（平均1.88位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 28,230 | RECURRING |
| P1:ROLE_W_MISS | P1 | 10 | 28,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 29 | 62,730 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
