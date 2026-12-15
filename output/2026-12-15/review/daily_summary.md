# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 39／PAPER PFS 29.3%／正式推薦 PFS 90.2%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'NONE': 8, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 8 | 17.4 | 76.6 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2} |
| KNZ | 9 | 86.6 | 82.9 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 3} |
| KSM | 10 | 20.4 | 47.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |
| MIZ | 12 | 5.2 | 140.8 | {'PREDICTION_ROLE_W': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 43／正式試行 43・発走前送信 43（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 43／Signed FINAL 43／KRS5000 43／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 29.3%／正式推薦 90.2%／実購入なし
5. Learning：RESULT署名検証 39／学習状態保存 39／前Raceの学習状態を結合した正式Race 43（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 39 | 30.8% | 59.0% | 30.8% | 17.9% | 17.9% | 5.1% | 15.4% | 1.49 |
| 正式推薦 | 39 | 25.6% | 59.0% | 59.0% | 79.5% | 100.0% | 59.0% | 23.1% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.8%（無作為11.0%、差+19.8）／P2 平均1.0頭 的中17.9%（無作為11.0%、差+7.0）／P3 平均1.0頭 的中17.9%（無作為11.0%、差+7.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.0%（無作為32.9%、差+26.1）／P2 平均6.0頭 的中79.5%（無作為65.8%、差+13.7）／P3 平均9.44頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.69/40（選択性補正込み）・能力順位 13.31/20（39R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.62/40（選択性補正込み）・能力順位 13.28/20（39R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 17R のうち的中赤字 13R／損益分岐の倍率 平均 7.4倍／同じ点数を無作為に選んだ場合の期待PFS 30.5%（同じ39Rの実績 29.3%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 199点 PFS 26.6%／WIDE 68点 PFS 41.9%／WIN 4点 PFS 87.5%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 35.1% 的中赤字 2/4／OPEN 2R PFS 45.0% 的中赤字 0/1／SOLID 22R PFS 25.3% 的中赤字 11/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 38R：実績 30.0% − ミラー 58.1% = Δ -28.1pt（95%区間 -53.9〜0.2、最高1R除き -34.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（39R）／組だけ的中（三連単は外れ）1R・着順まで的中 9R／的中 17R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 28.8%（同じ39Rの実績 90.2%）／券種別 EXACTA 504点 PFS 73.6%／TRIFECTA 666点 PFS 102.9%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 61.9% 的中赤字 2/5／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 22R PFS 120.6% 的中赤字 7/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 38R：実績 92.6% − ミラー 86.0% = Δ 6.6pt（95%区間 -92.9〜107.3、最高1R除き -29.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、39R×3券種）：購入 6／予算で削除 0／予想で除外 39／未生成・券種なし 72／役割馬の行き先 {'PURCHASED': 117}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、39R×3券種）：購入 26／予算で削除 8／予想で除外 44／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 235, 'BUDGET_COMPRESSED': 133}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 27R、2着が P2 役割 4R）：STATIC 4/12（平均3.5位）／STYLE_COND 4/12（平均3.5位） 救済0・喪失0／MARKET_COND 5/12（平均3.0位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 16R、2着が P2 役割 17R）：STATIC 20/23（平均3.48位）／STYLE_COND 19/23（平均3.43位） 救済0・喪失1／MARKET_COND 21/23（平均2.87位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 16,570 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 39 | 82,570 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
