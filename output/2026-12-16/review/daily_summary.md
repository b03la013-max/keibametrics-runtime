# 地方版 2026-12-16 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 33／PAPER PFS 85.9%／正式推薦 PFS 36.6%
- 第一失敗：{'NONE': 3, 'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 2, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 3 | 18.2 | 68.6 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| KSM | 10 | 22.7 | 19.9 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'TICKET_SELECTION': 1} |
| MIZ | 10 | 159.7 | 36.2 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 10 | 103.5 | 43.4 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 40／正式試行 40・発走前送信 40（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 40／Signed FINAL 40／KRS5000 40／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 85.9%／正式推薦 36.6%／実購入なし
5. Learning：RESULT署名検証 34／学習状態保存 34／前Raceの学習状態を結合した正式Race 40（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 33 | 42.4% | 57.6% | 42.4% | 21.2% | 6.1% | 9.1% | 30.3% | 1.48 |
| 正式推薦 | 33 | 36.4% | 66.7% | 66.7% | 81.8% | 100.0% | 66.7% | 15.2% | 1.61 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.4%（無作為10.5%、差+31.9）／P2 平均1.0頭 的中21.2%（無作為10.5%、差+10.7）／P3 平均1.0頭 的中6.1%（無作為10.5%、差-4.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為31.6%、差+35.1）／P2 平均6.0頭 的中81.8%（無作為63.2%、差+18.6）／P3 平均9.76頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.09/40（選択性補正込み）・能力順位 14.0/20（33R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.29/40（選択性補正込み）・能力順位 13.75/20（33R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 17R のうち的中赤字 12R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 28.9%（同じ33Rの実績 84.8%）／券種別 EXACTA 11点 PFS 180.0%／TRIFECTA 8点 PFS 0.0%／TRIO 165点 PFS 82.0%（返還 300円・1R、返還後の有効投資 16,200円で PFS 83.5%）／WIDE 56点 PFS 82.7%／WIN 4点 PFS 140.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 172.4% 的中赤字 2/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 16R PFS 24.9% 的中赤字 9/10／UNKNOWN 2R PFS 44.3% 的中赤字 1/1／市場ミラーとの差 31R：実績 87.3% − ミラー 66.4% = Δ 20.9pt（95%区間 -51.9〜127.3、最高1R除き -24.3pt）／市場ミラー対象外 2/33R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（33R）／組だけ的中（三連単は外れ）2R・着順まで的中 5R／的中 19R のうち的中赤字 16R／損益分岐の倍率 平均 29.5倍／同じ点数を無作為に選んだ場合の期待PFS 26.7%（同じ33Rの実績 36.1%）／券種別 EXACTA 396点 PFS 65.5%（返還 500円・1R、返還後の有効投資 39,100円で PFS 66.4%）／TRIFECTA 594点 PFS 16.5%（返還 1,000円・1R、返還後の有効投資 58,400円で PFS 16.7%）／荒れ度（発走前・1番人気オッズ）MID 14R PFS 22.4% 的中赤字 7/7／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 16R PFS 49.2% 的中赤字 7/10／UNKNOWN 2R PFS 50.5% 的中赤字 2/2／市場ミラーとの差 31R：実績 35.2% − ミラー 65.3% = Δ -30.2pt（95%区間 -81.8〜10.9、最高1R除き -37.4pt）／市場ミラー対象外 2/33R（2026-12-16:MIZ_01 NO_PREPOST_POPULARITY、2026-12-16:SON_01 NO_PREPOST_POPULARITY）
- PAPER 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 12／予算で削除 0／予想で除外 27／未生成・券種なし 60／役割馬の行き先 {'PURCHASED': 99}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 24／予算で削除 16／予想で除外 26／未生成・券種なし 33／役割馬の行き先 {'BUDGET_COMPRESSED': 124, 'PURCHASED': 198}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 19R、2着が P2 役割 4R）：STATIC 4/14（平均2.71位）／STYLE_COND 4/14（平均2.86位） 救済1・喪失1／MARKET_COND 6/13（平均1.77位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 11R、2着が P2 役割 20R）：STATIC 21/22（平均2.82位）／STYLE_COND 20/22（平均2.77位） 救済0・喪失1／MARKET_COND 19/20（平均1.9位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 16 | 31,450 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 31,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 33 | 71,950 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
