# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 40／PAPER PFS 28.4%／正式推薦 PFS 88.0%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'NONE': 8, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 9 | 15.0 | 68.1 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |
| KNZ | 9 | 86.6 | 82.9 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 3} |
| KSM | 10 | 20.4 | 47.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |
| MIZ | 12 | 5.2 | 140.8 | {'PREDICTION_ROLE_W': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 44／正式試行 44・発走前送信 44（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 44／Signed FINAL 44／KRS5000 44／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 28.4%／正式推薦 88.0%／実購入なし
5. Learning：RESULT署名検証 40／学習状態保存 40／前Raceの学習状態を結合した正式Race 44（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 40 | 32.5% | 60.0% | 32.5% | 17.5% | 17.5% | 5.0% | 15.0% | 1.48 |
| 正式推薦 | 40 | 27.5% | 60.0% | 60.0% | 77.5% | 100.0% | 60.0% | 22.5% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.5%（無作為10.9%、差+21.6）／P2 平均1.0頭 的中17.5%（無作為10.9%、差+6.6）／P3 平均1.0頭 的中17.5%（無作為10.9%、差+6.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為32.6%、差+27.4）／P2 平均6.0頭 的中77.5%（無作為65.3%、差+12.2）／P3 平均9.55頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.75/40（選択性補正込み）・能力順位 13.33/20（40R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.71/40（選択性補正込み）・能力順位 13.33/20（40R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 17R のうち的中赤字 13R／損益分岐の倍率 平均 7.5倍／同じ点数を無作為に選んだ場合の期待PFS 31.2%（同じ40Rの実績 28.4%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 206点 PFS 25.7%／WIDE 70点 PFS 40.7%／WIN 4点 PFS 87.5%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 32.3% 的中赤字 2/4／OPEN 2R PFS 45.0% 的中赤字 0/1／SOLID 22R PFS 25.3% 的中赤字 11/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 39R：実績 29.1% − ミラー 56.3% = Δ -27.2pt（95%区間 -53.3〜0.0、最高1R除き -33.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（40R）／組だけ的中（三連単は外れ）1R・着順まで的中 9R／的中 17R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 28.8%（同じ40Rの実績 88.0%）／券種別 EXACTA 518点 PFS 71.6%／TRIFECTA 682点 PFS 100.5%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 57.7% 的中赤字 2/5／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 22R PFS 120.6% 的中赤字 7/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 39R：実績 90.2% − ミラー 83.8% = Δ 6.4pt（95%区間 -94.8〜110.9、最高1R除き -28.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 6／予算で削除 0／予想で除外 40／未生成・券種なし 74／役割馬の行き先 {'PURCHASED': 120}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 26／予算で削除 8／予想で除外 46／未生成・券種なし 40／役割馬の行き先 {'PURCHASED': 241, 'BUDGET_COMPRESSED': 141}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 27R、2着が P2 役割 4R）：STATIC 4/13（平均3.62位）／STYLE_COND 4/13（平均3.62位） 救済0・喪失0／MARKET_COND 5/13（平均3.31位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 24R／W外 16R、2着が P2 役割 17R）：STATIC 21/24（平均3.58位）／STYLE_COND 20/24（平均3.5位） 救済0・喪失1／MARKET_COND 21/24（平均3.04位） 救済3・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 16,570 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 21,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 40 | 85,570 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
