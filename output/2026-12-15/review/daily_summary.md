# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 25／PAPER PFS 33.7%／正式推薦 PFS 99.2%
- 第一失敗：{'PREDICTION_ROLE_W': 13, 'NONE': 5, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 2 | 0.0 | 94.2 | {'PREDICTION_ROLE_W': 1, 'NONE': 1} |
| KNZ | 4 | 167.5 | 80.7 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| KSM | 9 | 22.7 | 52.4 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 5, 'NONE': 1} |
| MIZ | 10 | 2.3 | 149.8 | {'PREDICTION_ROLE_W': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 33.7%／正式推薦 99.2%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 32.0% | 56.0% | 32.0% | 16.0% | 24.0% | 8.0% | 20.0% | 1.44 |
| 正式推薦 | 25 | 28.0% | 48.0% | 48.0% | 84.0% | 100.0% | 48.0% | 16.0% | 1.44 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.0%（無作為11.3%、差+20.7）／P2 平均1.0頭 的中16.0%（無作為11.3%、差+4.7）／P3 平均1.0頭 的中24.0%（無作為11.3%、差+12.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中48.0%（無作為33.8%、差+14.2）／P2 平均6.0頭 的中84.0%（無作為67.5%、差+16.5）／P3 平均9.12頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.76/40（選択性補正込み）・能力順位 13.08/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.12/40（選択性補正込み）・能力順位 12.74/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 11R のうち的中赤字 8R／損益分岐の倍率 平均 7.5倍／同じ点数を無作為に選んだ場合の期待PFS 30.9%（同じ25Rの実績 33.7%）／券種別 EXACTA 7点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 127点 PFS 36.6%／WIDE 44点 PFS 30.2%／WIN 2点 PFS 175.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 54.8% 的中赤字 2/4／SOLID 15R PFS 23.6% 的中赤字 6/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 24R：実績 35.0% − ミラー 67.1% = Δ -32.2pt（95%区間 -68.2〜4.4、最高1R除き -43.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）1R・着順まで的中 4R／的中 9R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 30.3%（同じ25Rの実績 99.2%）／券種別 EXACTA 328点 PFS 74.2%／TRIFECTA 422点 PFS 118.6%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 55.0% 的中赤字 1/3／SOLID 15R PFS 132.3% 的中赤字 3/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 24R：実績 103.3% − ミラー 88.6% = Δ 14.8pt（95%区間 -140.3〜168.6、最高1R除き -42.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 5／予算で削除 0／予想で除外 24／未生成・券種なし 46／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 13／予算で削除 5／予想で除外 32／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 149, 'BUDGET_COMPRESSED': 79}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 17R、2着が P2 役割 3R）：STATIC 3/8（平均3.75位）／STYLE_COND 3/8（平均3.75位） 救済0・喪失0／MARKET_COND 2/8（平均3.88位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 13R、2着が P2 役割 9R）：STATIC 11/12（平均3.58位）／STYLE_COND 10/12（平均3.67位） 救済0・喪失1／MARKET_COND 10/12（平均3.92位） 救済1・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 13 | 39,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 8,760 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 56,760 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
