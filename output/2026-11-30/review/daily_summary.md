# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 25／PAPER PFS 58.0%／正式推薦 PFS 84.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 11, 'NONE': 2, 'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 21.8 | 36.9 | {'CAPITAL_EFFICIENCY': 6, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 10 | 6.1 | 169.8 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |
| OHI | 6 | 207.1 | 11.7 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 4} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 30／正式試行 30・発走前送信 30／本人確認 0
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 58.0%／正式推薦 84.0%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 52.0% | 72.0% | 52.0% | 16.0% | 16.0% | 8.0% | 20.0% | 1.6 |
| 正式推薦 | 25 | 36.0% | 64.0% | 64.0% | 76.0% | 100.0% | 80.0% | 24.0% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中52.0%（無作為10.0%、差+42.0）／P2 平均1.0頭 的中16.0%（無作為10.0%、差+6.0）／P3 平均1.0頭 的中16.0%（無作為10.0%、差+6.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.0%（無作為30.0%、差+34.0）／P2 平均6.0頭 的中76.0%（無作為59.9%、差+16.1）／P3 平均10.48頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.68/40（選択性補正込み）・能力順位 14.04/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.65/40（選択性補正込み）・能力順位 13.36/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（6.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 8R のうち的中赤字 5R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 29.2%（同じ25Rの実績 58.0%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 127点 PFS 77.0%／WIDE 44点 PFS 36.1%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 45.0% 的中赤字 3/5／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 11R PFS 8.9% 的中赤字 2/2／市場ミラーとの差 25R：実績 58.0% − ミラー 68.8% = Δ -10.8pt（95%区間 -97.5〜83.0、最高1R除き -43.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）6R・着順まで的中 6R／的中 14R のうち的中赤字 12R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 40.5%（同じ25Rの実績 84.0%）／券種別 EXACTA 468点 PFS 67.0%／TRIFECTA 1032点 PFS 91.7%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 174.7% 的中赤字 3/5／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 11R PFS 12.1% 的中赤字 7/7／市場ミラーとの差 25R：実績 84.0% − ミラー 50.1% = Δ 33.8pt（95%区間 -69.9〜186.7、最高1R除き -33.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 5／予算で削除 0／予想で除外 25／未生成・券種なし 45／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 19／予算で削除 8／予想で除外 23／未生成・券種なし 25／役割馬の行き先 {'BUDGET_COMPRESSED': 73, 'PURCHASED': 189}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 12R、2着が P2 役割 2R）：STATIC 2/13（平均4.0位）／STYLE_COND 2/13（平均3.85位） 救済0・喪失0／MARKET_COND 3/13（平均3.38位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 9R、2着が P2 役割 13R）：STATIC 13/16（平均3.38位）／STYLE_COND 13/16（平均3.38位） 救済0・喪失0／MARKET_COND 14/16（平均2.75位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 12 | 57,530 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 52,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 123,530 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
