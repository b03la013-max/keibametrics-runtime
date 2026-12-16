# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 27／PAPER PFS 40.3%／正式推薦 PFS 40.9%
- 第一失敗：{'NONE': 3, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 1 | 0.0 | 163.0 | {'NONE': 1} |
| KSM | 9 | 25.3 | 14.6 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 8 | 12.5 | 45.2 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 3, 'NONE': 1} |
| SON | 9 | 85.3 | 48.3 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 35／正式試行 35・発走前送信 35（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 40.3%／正式推薦 40.9%／実購入なし
5. Learning：RESULT署名検証 27／学習状態保存 27／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 27 | 40.7% | 59.3% | 40.7% | 22.2% | 7.4% | 7.4% | 29.6% | 1.52 |
| 正式推薦 | 27 | 29.6% | 66.7% | 66.7% | 85.2% | 100.0% | 66.7% | 14.8% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.7%（無作為10.5%、差+30.2）／P2 平均1.0頭 的中22.2%（無作為10.5%、差+11.7）／P3 平均1.0頭 的中7.4%（無作為10.5%、差-3.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為31.5%、差+35.2）／P2 平均6.0頭 的中85.2%（無作為63.0%、差+22.2）／P3 平均9.78頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.3/40（選択性補正込み）・能力順位 14.17/20（27R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.66/40（選択性補正込み）・能力順位 13.99/20（27R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 0R／的中 12R のうち的中赤字 9R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 26.9%（同じ27Rの実績 39.6%）／券種別 EXACTA 7点 PFS 282.9%／TRIFECTA 8点 PFS 0.0%／TRIO 135点 PFS 30.1%（返還 300円・1R、返還後の有効投資 13,200円で PFS 30.8%）／WIDE 48点 PFS 30.2%／WIN 2点 PFS 220.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 70.1% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 23.1% 的中赤字 7/8／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 25R：実績 39.3% − ミラー 67.5% = Δ -28.2pt（95%区間 -73.3〜12.0、最高1R除き -39.8pt）／市場ミラー対象外 2/27R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（27R）／組だけ的中（三連単は外れ）2R・着順まで的中 4R／的中 16R のうち的中赤字 13R／損益分岐の倍率 平均 29.4倍／同じ点数を無作為に選んだ場合の期待PFS 21.9%（同じ27Rの実績 40.1%）／券種別 EXACTA 324点 PFS 71.7%（返還 500円・1R、返還後の有効投資 31,900円で PFS 72.9%）／TRIFECTA 486点 PFS 19.1%（返還 1,000円・1R、返還後の有効投資 47,600円で PFS 19.5%）／荒れ度（発走前・1番人気オッズ）MID 10R PFS 23.5% 的中赤字 5/5／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 54.3% 的中赤字 6/9／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 25R：実績 39.3% − ミラー 68.1% = Δ -28.7pt（95%区間 -91.7〜18.1、最高1R除き -37.8pt）／市場ミラー対象外 2/27R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 10／予算で削除 0／予想で除外 21／未生成・券種なし 50／役割馬の行き先 {'PURCHASED': 81}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 20／予算で削除 14／予想で除外 20／未生成・券種なし 27／役割馬の行き先 {'BUDGET_COMPRESSED': 102, 'PURCHASED': 162}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 16R、2着が P2 役割 3R）：STATIC 3/11（平均2.45位）／STYLE_COND 3/11（平均2.64位） 救済1・喪失1／MARKET_COND 5/10（平均1.7位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 9R、2着が P2 役割 17R）：STATIC 18/18（平均2.44位）／STYLE_COND 17/18（平均2.39位） 救済0・喪失1／MARKET_COND 15/16（平均1.88位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 25,670 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 25,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 27 | 57,170 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
