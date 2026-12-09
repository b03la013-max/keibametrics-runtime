# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 33／PAPER PFS 27.0%／正式推薦 PFS 99.5%
- 第一失敗：{'NONE': 8, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 5 | 127.4 | 58.2 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 1} |
| MIZ | 11 | 14.7 | 152.8 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 5 | 0.0 | 43.0 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 12 | 14.4 | 91.3 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 38／正式試行 38・発走前送信 38（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 38／Signed FINAL 38／KRS5000 38／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 27.0%／正式推薦 99.5%／実購入なし
5. Learning：RESULT署名検証 33／学習状態保存 33／前Raceの学習状態を結合した正式Race 38（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 33 | 30.3% | 57.6% | 30.3% | 15.2% | 21.2% | 9.1% | 18.2% | 1.42 |
| 正式推薦 | 33 | 21.2% | 66.7% | 66.7% | 75.8% | 100.0% | 66.7% | 36.4% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.3%（無作為9.5%、差+20.8）／P2 平均1.0頭 的中15.2%（無作為9.5%、差+5.6）／P3 平均1.0頭 的中21.2%（無作為9.5%、差+11.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為28.6%、差+38.1）／P2 平均6.0頭 的中75.8%（無作為57.2%、差+18.6）／P3 平均10.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.91/40（選択性補正込み）・能力順位 13.21/20（33R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.02/40（選択性補正込み）・能力順位 13.81/20（33R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（8.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 7R のうち的中赤字 4R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 49.7%（同じ33Rの実績 27.0%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 171点 PFS 31.6%／WIDE 52点 PFS 36.3%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 25R PFS 22.2% 的中赤字 3/5／SOLID 6R PFS 56.2% 的中赤字 1/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 31R：実績 30.6% − ミラー 35.3% = Δ -4.8pt（95%区間 -36.1〜27.9、最高1R除き -15.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（33R）／組だけ的中（三連単は外れ）4R・着順まで的中 12R／的中 15R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 40.8%（同じ33Rの実績 99.5%）／券種別 EXACTA 495点 PFS 106.4%／TRIFECTA 1485点 PFS 97.2%／荒れ度（発走前・1番人気オッズ）MID 25R PFS 92.4% 的中赤字 7/13／SOLID 6R PFS 162.1% 的中赤字 0/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 31R：実績 105.9% − ミラー 43.2% = Δ 62.7pt（95%区間 -19.7〜152.4、最高1R除き 36.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 6／予算で削除 0／予想で除外 38／未生成・券種なし 55／役割馬の行き先 {'PURCHASED': 99}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 27／予算で削除 4／予想で除外 36／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 246, 'BUDGET_COMPRESSED': 106}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 23R、2着が P2 役割 1R）：STATIC 1/10（平均4.2位）／STYLE_COND 1/10（平均4.1位） 救済0・喪失0／MARKET_COND 3/9（平均3.22位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 11R、2着が P2 役割 15R）：STATIC 18/22（平均3.86位）／STYLE_COND 19/22（平均3.91位） 救済1・喪失0／MARKET_COND 19/21（平均2.67位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 66,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 27,480 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 33 | 135,480 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
