# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 15／PAPER PFS 57.0%／正式推薦 PFS 41.8%
- 第一失敗：{'PREDICTION_ROLE_P2': 4, 'NONE': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 2 | 12.7 | 118.3 | {'PREDICTION_ROLE_P2': 1, 'NONE': 1} |
| MIZ | 9 | 81.8 | 36.1 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| NGY | 2 | 0.0 | 11.1 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| SAG | 2 | 40.9 | 21.5 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 22／正式試行 22・発走前送信 22（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 57.0%／正式推薦 41.8%／実購入なし
5. Learning：RESULT署名検証 15／学習状態保存 15／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 15 | 33.3% | 73.3% | 33.3% | 13.3% | 20.0% | 13.3% | 26.7% | 1.73 |
| 正式推薦 | 15 | 40.0% | 73.3% | 73.3% | 73.3% | 100.0% | 80.0% | 40.0% | 1.53 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.5%、差+23.9）／P2 平均1.0頭 的中13.3%（無作為9.5%、差+3.9）／P3 平均1.0頭 的中20.0%（無作為9.5%、差+10.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中73.3%（無作為28.4%、差+45.0）／P2 平均6.0頭 的中73.3%（無作為56.7%、差+16.6）／P3 平均10.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.27/40（選択性補正込み）・能力順位 14.79/20（15R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.61/40（選択性補正込み）・能力順位 14.3/20（15R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（9.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 78.2%（同じ15Rの実績 57.0%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 77点 PFS 71.6%／WIDE 24点 PFS 61.7%／WIN 1点 PFS 190.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 45.9% 的中赤字 1/2／SOLID 9R PFS 66.8% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 14R：実績 60.3% − ミラー 186.0% = Δ -125.6pt（95%区間 -393.9〜48.3、最高1R除き -184.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（15R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 62.1%（同じ15Rの実績 41.8%）／券種別 EXACTA 246点 PFS 28.0%／TRIFECTA 654点 PFS 47.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 42.2% 的中赤字 1/2／SOLID 9R PFS 46.3% 的中赤字 5/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 14R：実績 44.8% − ミラー 62.8% = Δ -18.0pt（95%区間 -82.0〜25.4、最高1R除き -19.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 4／予算で削除 0／予想で除外 16／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 45}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 13／予算で削除 2／予想で除外 15／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 111, 'BUDGET_COMPRESSED': 49}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 10R、2着が P2 役割 0R）：STATIC 0/5（平均3.0位）／STYLE_COND 0/5（平均3.2位） 救済0・喪失0／MARKET_COND 3/5（平均3.0位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 4R、2着が P2 役割 7R）：STATIC 9/11（平均3.73位）／STYLE_COND 8/11（平均3.82位） 救済0・喪失1／MARKET_COND 9/10（平均2.4位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 6 | 20,030 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 18,240 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 15 | 62,030 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
