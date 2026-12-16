# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 88.8%／正式推薦 PFS 38.1%
- 第一失敗：{'NONE': 3, 'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 2 | 8.0 | 88.8 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| KSM | 10 | 22.7 | 19.9 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 9 | 173.3 | 40.2 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| SON | 10 | 103.5 | 43.4 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 39／正式試行 39・発走前送信 39（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 39／Signed FINAL 39／KRS5000 39／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 88.8%／正式推薦 38.1%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 39（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 38.7% | 54.8% | 38.7% | 19.4% | 6.5% | 9.7% | 29.0% | 1.48 |
| 正式推薦 | 31 | 32.3% | 64.5% | 64.5% | 83.9% | 100.0% | 64.5% | 12.9% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.7%（無作為10.5%、差+28.3）／P2 平均1.0頭 的中19.4%（無作為10.5%、差+8.9）／P3 平均1.0頭 的中6.5%（無作為10.5%、差-4.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.5%（無作為31.4%、差+33.1）／P2 平均6.0頭 的中83.9%（無作為62.7%、差+21.1）／P3 平均9.81頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.55/40（選択性補正込み）・能力順位 13.91/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.32/40（選択性補正込み）・能力順位 13.73/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 0R／的中 15R のうち的中赤字 10R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 29.0%（同じ31Rの実績 87.7%）／券種別 EXACTA 11点 PFS 180.0%／TRIFECTA 8点 PFS 0.0%／TRIO 155点 PFS 86.3%（返還 300円・1R、返還後の有効投資 15,200円で PFS 88.0%）／WIDE 52点 PFS 81.5%／WIN 4点 PFS 140.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 172.4% 的中赤字 2/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 23.1% 的中赤字 7/8／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 29R：実績 90.5% − ミラー 69.4% = Δ 21.0pt（95%区間 -56.6〜135.3、最高1R除き -27.2pt）／市場ミラー対象外 2/31R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）2R・着順まで的中 4R／的中 18R のうち的中赤字 15R／損益分岐の倍率 平均 29.5倍／同じ点数を無作為に選んだ場合の期待PFS 28.0%（同じ31Rの実績 37.5%）／券種別 EXACTA 372点 PFS 68.9%（返還 500円・1R、返還後の有効投資 36,700円で PFS 69.8%）／TRIFECTA 558点 PFS 16.6%（返還 1,000円・1R、返還後の有効投資 54,800円で PFS 16.9%）／荒れ度（発走前・1番人気オッズ）MID 14R PFS 22.4% 的中赤字 7/7／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 54.3% 的中赤字 6/9／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 29R：実績 36.6% − ミラー 68.1% = Δ -31.4pt（95%区間 -88.0〜14.6、最高1R除き -39.3pt）／市場ミラー対象外 2/31R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 11／予算で削除 0／予想で除外 26／未生成・券種なし 56／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 22／予算で削除 16／予想で除外 24／未生成・券種なし 31／役割馬の行き先 {'BUDGET_COMPRESSED': 118, 'PURCHASED': 186}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 19R、2着が P2 役割 3R）：STATIC 3/12（平均2.58位）／STYLE_COND 3/12（平均2.75位） 救済1・喪失1／MARKET_COND 5/11（平均1.73位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 11R、2着が P2 役割 19R）：STATIC 20/20（平均2.65位）／STYLE_COND 19/20（平均2.6位） 救済0・喪失1／MARKET_COND 17/18（平均1.89位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 15 | 29,290 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 31,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 66,790 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
