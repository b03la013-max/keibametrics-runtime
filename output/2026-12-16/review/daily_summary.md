# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 26／PAPER PFS 41.7%／正式推薦 PFS 41.8%
- 第一失敗：{'NONE': 3, 'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 1 | 0.0 | 163.0 | {'NONE': 1} |
| KSM | 8 | 28.1 | 14.1 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 8 | 12.5 | 45.2 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 3, 'NONE': 1} |
| SON | 9 | 85.3 | 48.3 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 34／正式試行 34・発走前送信 34（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 34／Signed FINAL 34／KRS5000 34／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 41.7%／正式推薦 41.8%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 34（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 26 | 42.3% | 61.5% | 42.3% | 23.1% | 3.8% | 7.7% | 30.8% | 1.5 |
| 正式推薦 | 26 | 30.8% | 65.4% | 65.4% | 84.6% | 100.0% | 65.4% | 15.4% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.3%（無作為10.4%、差+31.9）／P2 平均1.0頭 的中23.1%（無作為10.4%、差+12.7）／P3 平均1.0頭 的中3.8%（無作為10.4%、差-6.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.4%（無作為31.2%、差+34.1）／P2 平均6.0頭 的中84.6%（無作為62.5%、差+22.1）／P3 平均9.85頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.19/40（選択性補正込み）・能力順位 14.2/20（26R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.59/40（選択性補正込み）・能力順位 13.97/20（26R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 0R／的中 12R のうち的中赤字 9R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 27.5%（同じ26Rの実績 41.1%）／券種別 EXACTA 7点 PFS 282.9%／TRIFECTA 8点 PFS 0.0%／TRIO 130点 PFS 31.2%（返還 300円・1R、返還後の有効投資 12,700円で PFS 32.0%）／WIDE 46点 PFS 31.5%／WIN 2点 PFS 220.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 78.1% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 23.1% 的中赤字 7/8／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 24R：実績 40.8% − ミラー 67.4% = Δ -26.5pt（95%区間 -72.6〜16.2、最高1R除き -38.5pt）／市場ミラー対象外 2/26R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（26R）／組だけ的中（三連単は外れ）2R・着順まで的中 4R／的中 15R のうち的中赤字 12R／損益分岐の倍率 平均 29.4倍／同じ点数を無作為に選んだ場合の期待PFS 22.5%（同じ26Rの実績 41.0%）／券種別 EXACTA 312点 PFS 72.7%（返還 500円・1R、返還後の有効投資 30,700円で PFS 73.9%）／TRIFECTA 468点 PFS 19.8%（返還 1,000円・1R、返還後の有効投資 45,800円で PFS 20.2%）／荒れ度（発走前・1番人気オッズ）MID 9R PFS 24.1% 的中赤字 4/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 54.3% 的中赤字 6/9／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 24R：実績 40.2% − ミラー 68.2% = Δ -28.1pt（95%区間 -93.9〜22.3、最高1R除き -37.4pt）／市場ミラー対象外 2/26R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 10／予算で削除 0／予想で除外 20／未生成・券種なし 48／役割馬の行き先 {'PURCHASED': 78}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 19／予算で削除 13／予想で除外 20／未生成・券種なし 26／役割馬の行き先 {'BUDGET_COMPRESSED': 100, 'PURCHASED': 156}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 15R、2着が P2 役割 3R）：STATIC 3/11（平均2.45位）／STYLE_COND 3/11（平均2.64位） 救済1・喪失1／MARKET_COND 5/10（平均1.7位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 9R、2着が P2 役割 16R）：STATIC 17/17（平均2.47位）／STYLE_COND 16/17（平均2.47位） 救済0・喪失1／MARKET_COND 14/15（平均1.93位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 12 | 23,220 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 25,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 26 | 54,720 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
