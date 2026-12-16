# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 23／PAPER PFS 41.2%／正式推薦 PFS 36.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 8 | 28.1 | 14.1 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 7 | 0.0 | 47.4 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3, 'NONE': 1} |
| SON | 8 | 91.1 | 49.2 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 41.2%／正式推薦 36.9%／実購入なし
5. Learning：RESULT署名検証 24／学習状態保存 24／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 23 | 43.5% | 60.9% | 43.5% | 21.7% | 4.3% | 8.7% | 26.1% | 1.52 |
| 正式推薦 | 23 | 26.1% | 60.9% | 60.9% | 82.6% | 100.0% | 60.9% | 13.0% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中43.5%（無作為10.5%、差+33.0）／P2 平均1.0頭 的中21.7%（無作為10.5%、差+11.2）／P3 平均1.0頭 的中4.3%（無作為10.5%、差-6.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.9%（無作為31.5%、差+29.4）／P2 平均6.0頭 的中82.6%（無作為63.0%、差+19.6）／P3 平均9.78頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.17/40（選択性補正込み）・能力順位 14.18/20（23R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.13/40（選択性補正込み）・能力順位 13.8/20（23R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 27.7%（同じ23Rの実績 40.5%）／券種別 EXACTA 7点 PFS 282.9%／TRIFECTA 8点 PFS 0.0%／TRIO 115点 PFS 29.0%（返還 300円・1R、返還後の有効投資 11,200円で PFS 29.8%）／WIDE 40点 PFS 30.0%／WIN 2点 PFS 220.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 78.1% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 11R PFS 17.4% 的中赤字 6/6／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 21R：実績 40.1% − ミラー 70.2% = Δ -30.1pt（95%区間 -82.5〜19.1、最高1R除き -43.9pt）／市場ミラー対象外 2/23R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（23R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 12R のうち的中赤字 10R／損益分岐の倍率 平均 29.3倍／同じ点数を無作為に選んだ場合の期待PFS 22.8%（同じ23Rの実績 36.1%）／券種別 EXACTA 276点 PFS 59.5%（返還 500円・1R、返還後の有効投資 27,100円で PFS 60.6%）／TRIFECTA 414点 PFS 20.6%（返還 1,000円・1R、返還後の有効投資 40,400円で PFS 21.1%）／荒れ度（発走前・1番人気オッズ）MID 9R PFS 24.1% 的中赤字 4/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 11R PFS 47.8% 的中赤字 4/6／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 21R：実績 34.8% − ミラー 59.3% = Δ -24.6pt（95%区間 -98.1〜29.5、最高1R除き -35.2pt）／市場ミラー対象外 2/23R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 8／予算で削除 0／予想で除外 19／未生成・券種なし 42／役割馬の行き先 {'PURCHASED': 69}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 15／予算で削除 11／予想で除外 20／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 138, 'BUDGET_COMPRESSED': 87}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 13R、2着が P2 役割 2R）：STATIC 2/10（平均2.6位）／STYLE_COND 2/10（平均2.8位） 救済1・喪失1／MARKET_COND 5/9（平均1.67位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 9R、2着が P2 役割 13R）：STATIC 14/14（平均2.57位）／STYLE_COND 13/14（平均2.57位） 救済0・喪失1／MARKET_COND 11/12（平均1.92位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 10 | 19,360 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 25,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 23 | 50,860 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
