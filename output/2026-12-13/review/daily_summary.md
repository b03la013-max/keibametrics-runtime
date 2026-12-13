# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 25／PAPER PFS 40.1%／正式推薦 PFS 60.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_W': 9, 'NONE': 5, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 61.8 | 75.6 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 2, 'NONE': 2} |
| KOC | 8 | 30.4 | 8.6 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 8 | 18.8 | 96.4 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2, 'NONE': 3, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 28／正式試行 28・発走前送信 28（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 28／Signed FINAL 28／KRS5000 28／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 40.1%／正式推薦 60.8%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 28（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 44.0% | 64.0% | 44.0% | 20.0% | 12.0% | 12.0% | 32.0% | 1.72 |
| 正式推薦 | 25 | 36.0% | 64.0% | 64.0% | 92.0% | 100.0% | 64.0% | 28.0% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中44.0%（無作為11.0%、差+33.0）／P2 平均1.0頭 的中20.0%（無作為11.0%、差+9.0）／P3 平均1.0頭 的中12.0%（無作為11.0%、差+1.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.0%（無作為33.0%、差+31.0）／P2 平均6.0頭 的中92.0%（無作為66.0%、差+26.0）／P3 平均9.36頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.4/40（選択性補正込み）・能力順位 14.54/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.75/40（選択性補正込み）・能力順位 14.2/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（11.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 3R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 30.1%（同じ25Rの実績 40.1%）／券種別 EXACTA 14点 PFS 67.9%／TRIFECTA 32点 PFS 65.3%／TRIO 125点 PFS 31.4%／WIDE 40点 PFS 38.5%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 17.7% 的中赤字 1/2／SOLID 14R PFS 53.2% 的中赤字 6/9／市場ミラーとの差 25R：実績 40.1% − ミラー 51.8% = Δ -11.7pt（95%区間 -40.7〜10.9、最高1R除き -17.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）2R・着順まで的中 7R／的中 14R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 20.9%（同じ25Rの実績 60.8%）／券種別 EXACTA 323点 PFS 67.6%／TRIFECTA 427点 PFS 55.7%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 45.3% 的中赤字 4/5／SOLID 14R PFS 73.0% 的中赤字 5/9／市場ミラーとの差 25R：実績 60.8% − ミラー 39.9% = Δ 20.9pt（95%区間 -17.3〜66.1、最高1R除き 8.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 14／予算で削除 0／予想で除外 20／未生成・券種なし 41／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 21／予算で削除 7／予想で除外 22／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 151, 'BUDGET_COMPRESSED': 83}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 14R、2着が P2 役割 4R）：STATIC 4/11（平均3.18位）／STYLE_COND 6/11（平均3.0位） 救済2・喪失0／MARKET_COND 3/11（平均2.36位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 9R、2着が P2 役割 14R）：STATIC 14/16（平均3.31位）／STYLE_COND 14/16（平均3.38位） 救済0・喪失0／MARKET_COND 15/16（平均2.44位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 27,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 14,600 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 47,600 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
