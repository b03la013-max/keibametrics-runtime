# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 37／PAPER PFS 30.8%／正式推薦 PFS 86.2%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'NONE': 7, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 7 | 19.8 | 40.4 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2} |
| KNZ | 8 | 97.2 | 93.2 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 3} |
| KSM | 10 | 20.4 | 47.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |
| MIZ | 12 | 5.2 | 140.8 | {'PREDICTION_ROLE_W': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 41／正式試行 41・発走前送信 41（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 41／Signed FINAL 41／KRS5000 41／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 30.8%／正式推薦 86.2%／実購入なし
5. Learning：RESULT署名検証 37／学習状態保存 37／前Raceの学習状態を結合した正式Race 41（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 37 | 29.7% | 56.8% | 29.7% | 18.9% | 18.9% | 5.4% | 16.2% | 1.46 |
| 正式推薦 | 37 | 24.3% | 56.8% | 56.8% | 81.1% | 100.0% | 56.8% | 21.6% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.7%（無作為11.1%、差+18.6）／P2 平均1.0頭 的中18.9%（無作為11.1%、差+7.8）／P3 平均1.0頭 的中18.9%（無作為11.1%、差+7.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中56.8%（無作為33.3%、差+23.5）／P2 平均6.0頭 的中81.1%（無作為66.6%、差+14.5）／P3 平均9.32頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.62/40（選択性補正込み）・能力順位 13.23/20（37R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.29/40（選択性補正込み）・能力順位 13.14/20（37R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 17R のうち的中赤字 13R／損益分岐の倍率 平均 7.5倍／同じ点数を無作為に選んだ場合の期待PFS 31.7%（同じ37Rの実績 30.8%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 189点 PFS 28.0%／WIDE 64点 PFS 44.5%／WIN 4点 PFS 87.5%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 40.7% 的中赤字 2/4／OPEN 2R PFS 45.0% 的中赤字 0/1／SOLID 22R PFS 25.3% 的中赤字 11/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 36R：実績 31.6% − ミラー 52.3% = Δ -20.7pt（95%区間 -46.9〜5.0、最高1R除き -27.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（37R）／組だけ的中（三連単は外れ）1R・着順まで的中 8R／的中 16R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 29.5%（同じ37Rの実績 86.2%）／券種別 EXACTA 481点 PFS 73.9%／TRIFECTA 629点 PFS 95.7%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 44.7% 的中赤字 2/4／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 22R PFS 120.6% 的中赤字 7/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 36R：実績 88.6% − ミラー 68.8% = Δ 19.8pt（95%区間 -79.0〜123.8、最高1R除き -17.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、37R×3券種）：購入 6／予算で削除 0／予想で除外 37／未生成・券種なし 68／役割馬の行き先 {'PURCHASED': 111}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、37R×3券種）：購入 24／予算で削除 8／予想で除外 42／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 224, 'BUDGET_COMPRESSED': 121}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 26R、2着が P2 役割 4R）：STATIC 4/11（平均3.64位）／STYLE_COND 4/11（平均3.64位） 救済0・喪失0／MARKET_COND 4/11（平均3.18位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 16R、2着が P2 役割 16R）：STATIC 18/21（平均3.33位）／STYLE_COND 17/21（平均3.33位） 救済0・喪失1／MARKET_COND 19/21（平均3.0位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 16,570 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 15,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 37 | 79,570 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
