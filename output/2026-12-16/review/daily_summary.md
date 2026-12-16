# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 37／PAPER PFS 84.4%／正式推薦 PFS 35.3%
- 第一失敗：{'NONE': 3, 'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_W': 13, 'PREDICTION_ROLE_P2': 2, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 4 | 12.9 | 51.4 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 1} |
| KSM | 11 | 24.8 | 18.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 11 | 163.1 | 36.2 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 11 | 99.7 | 45.1 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 41／正式試行 41・発走前送信 41（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 41／Signed FINAL 41／KRS5000 41／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 84.4%／正式推薦 35.3%／実購入なし
5. Learning：RESULT署名検証 38／学習状態保存 38／前Raceの学習状態を結合した正式Race 41（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 37 | 43.2% | 56.8% | 43.2% | 21.6% | 8.1% | 10.8% | 29.7% | 1.49 |
| 正式推薦 | 37 | 35.1% | 64.9% | 64.9% | 83.8% | 100.0% | 64.9% | 13.5% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中43.2%（無作為10.5%、差+32.8）／P2 平均1.0頭 的中21.6%（無作為10.5%、差+11.2）／P3 平均1.0頭 的中8.1%（無作為10.5%、差-2.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.9%（無作為31.4%、差+33.5）／P2 平均6.0頭 的中83.8%（無作為62.8%、差+21.0）／P3 平均9.84頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.41/40（選択性補正込み）・能力順位 14.1/20（37R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.25/40（選択性補正込み）・能力順位 13.72/20（37R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）11R・着順まで的中 0R／的中 20R のうち的中赤字 14R／損益分岐の倍率 平均 7.4倍／同じ点数を無作為に選んだ場合の期待PFS 33.6%（同じ37Rの実績 83.4%）／券種別 EXACTA 15点 PFS 132.0%／TRIFECTA 8点 PFS 0.0%／TRIO 187点 PFS 80.6%（返還 300円・1R、返還後の有効投資 18,400円で PFS 81.9%）／WIDE 60点 PFS 84.3%／WIN 6点 PFS 153.3%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 165.0% 的中赤字 3/8／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 18R PFS 25.1% 的中赤字 10/11／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 35R：実績 85.5% − ミラー 66.0% = Δ 19.5pt（95%区間 -43.6〜114.0、最高1R除き -20.0pt）／市場ミラー対象外 2/37R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（37R）／組だけ的中（三連単は外れ）2R・着順まで的中 5R／的中 21R のうち的中赤字 18R／損益分岐の倍率 平均 29.6倍／同じ点数を無作為に選んだ場合の期待PFS 28.0%（同じ37Rの実績 34.8%）／券種別 EXACTA 444点 PFS 65.0%（返還 500円・1R、返還後の有効投資 43,900円で PFS 65.8%）／TRIFECTA 666点 PFS 14.7%（返還 1,000円・1R、返還後の有効投資 65,600円で PFS 14.9%）／荒れ度（発走前・1番人気オッズ）MID 16R PFS 21.8% 的中赤字 8/8／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 18R PFS 47.2% 的中赤字 8/11／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 35R：実績 33.9% − ミラー 61.8% = Δ -27.9pt（95%区間 -72.7〜9.8、最高1R除き -34.2pt）／市場ミラー対象外 2/37R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、37R×3券種）：購入 13／予算で削除 0／予想で除外 32／未生成・券種なし 66／役割馬の行き先 {'PURCHASED': 111}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、37R×3券種）：購入 26／予算で削除 18／予想で除外 30／未生成・券種なし 37／役割馬の行き先 {'BUDGET_COMPRESSED': 142, 'PURCHASED': 222}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 21R、2着が P2 役割 5R）：STATIC 5/16（平均2.75位）／STYLE_COND 5/16（平均2.94位） 救済1・喪失1／MARKET_COND 6/15（平均2.2位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 24R／W外 13R、2着が P2 役割 22R）：STATIC 23/24（平均2.75位）／STYLE_COND 22/24（平均2.71位） 救済0・喪失1／MARKET_COND 21/22（平均1.91位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 18 | 34,530 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 37,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 37 | 81,030 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
