# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 26／PAPER PFS 28.6%／正式推薦 PFS 124.8%
- 第一失敗：{'NONE': 8, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 163.8 | 88.6 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 10 | 15.9 | 168.0 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 3 | 0.0 | 67.7 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 10 | 16.9 | 109.6 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 33／正式試行 33・発走前送信 33（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 33／Signed FINAL 33／KRS5000 33／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 28.6%／正式推薦 124.8%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 33（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 26 | 30.8% | 57.7% | 30.8% | 19.2% | 26.9% | 11.5% | 23.1% | 1.58 |
| 正式推薦 | 26 | 23.1% | 73.1% | 73.1% | 73.1% | 100.0% | 73.1% | 46.2% | 1.69 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.8%（無作為9.7%、差+21.1）／P2 平均1.0頭 的中19.2%（無作為9.7%、差+9.6）／P3 平均1.0頭 的中26.9%（無作為9.7%、差+17.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中73.1%（無作為29.0%、差+44.1）／P2 平均6.0頭 的中73.1%（無作為58.0%、差+15.1）／P3 平均10.54頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.5/40（選択性補正込み）・能力順位 13.79/20（26R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.59/40（選択性補正込み）・能力順位 14.1/20（26R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（10.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 45.3%（同じ26Rの実績 28.6%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 134点 PFS 40.3%／WIDE 38点 PFS 22.9%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 20.9% 的中赤字 3/4／SOLID 4R PFS 73.3% 的中赤字 1/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 24R：実績 33.4% − ミラー 34.7% = Δ -1.3pt（95%区間 -42.1〜41.1、最高1R除き -15.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（26R）／組だけ的中（三連単は外れ）3R・着順まで的中 12R／的中 13R のうち的中赤字 5R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 34.4%（同じ26Rの実績 124.8%）／券種別 EXACTA 390点 PFS 129.4%／TRIFECTA 1170点 PFS 123.3%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 113.6% 的中赤字 5/11／SOLID 4R PFS 243.1% 的中赤字 0/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 24R：実績 135.2% − ミラー 52.3% = Δ 82.9pt（95%区間 -18.1〜200.8、最高1R除き 49.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 6／予算で削除 0／予想で除外 31／未生成・券種なし 41／役割馬の行き先 {'PURCHASED': 78}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 25／予算で削除 2／予想で除外 26／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 195, 'BUDGET_COMPRESSED': 79}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 18R、2着が P2 役割 1R）：STATIC 1/8（平均3.88位）／STYLE_COND 1/8（平均3.75位） 救済0・喪失0／MARKET_COND 3/7（平均3.43位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 7R、2着が P2 役割 13R）：STATIC 16/19（平均3.58位）／STYLE_COND 16/19（平均3.68位） 救済0・喪失0／MARKET_COND 16/18（平均2.72位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 17,710 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 26 | 95,710 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
