# 地方版 2026-12-10 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 25／PAPER PFS 53.8%／正式推薦 PFS 61.4%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'NONE': 5, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 6 | 55.6 | 102.1 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2} |
| NGY | 7 | 47.6 | 56.2 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 3} |
| SON | 12 | 56.1 | 44.1 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 53.8%／正式推薦 61.4%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 28.0% | 56.0% | 28.0% | 24.0% | 20.0% | 8.0% | 36.0% | 1.64 |
| 正式推薦 | 25 | 28.0% | 56.0% | 56.0% | 84.0% | 100.0% | 56.0% | 28.0% | 1.48 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.0%（無作為9.6%、差+18.4）／P2 平均1.0頭 的中24.0%（無作為9.6%、差+14.4）／P3 平均1.0頭 的中20.0%（無作為9.6%、差+10.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中56.0%（無作為28.8%、差+27.2）／P2 平均6.0頭 的中84.0%（無作為57.6%、差+26.4）／P3 平均10.64頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.08/40（選択性補正込み）・能力順位 14.3/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.2/40（選択性補正込み）・能力順位 13.74/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,100円（5.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 1R／的中 10R のうち的中赤字 4R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 62.6%（同じ25Rの実績 53.8%）／券種別 EXACTA 10点 PFS 26.0%／TRIFECTA 16点 PFS 38.1%／TRIO 127点 PFS 47.6%／WIDE 42点 PFS 87.9%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 101.5% 的中赤字 0/5／OPEN 3R PFS 28.2% 的中赤字 1/1／SOLID 12R PFS 32.2% 的中赤字 3/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 24R：実績 55.8% − ミラー 58.7% = Δ -2.9pt（95%区間 -43.6〜38.3、最高1R除き -13.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）2R・着順まで的中 7R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 60.7%（同じ25Rの実績 61.4%）／券種別 EXACTA 302点 PFS 73.0%／TRIFECTA 448点 PFS 53.6%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 87.4% 的中赤字 3/5／OPEN 3R PFS 19.6% 的中赤字 1/1／SOLID 12R PFS 57.5% 的中赤字 3/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 24R：実績 64.0% − ミラー 70.7% = Δ -6.7pt（95%区間 -57.9〜39.0、最高1R除き -7.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 11／予算で削除 0／予想で除外 20／未生成・券種なし 44／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 19／予算で削除 6／予想で除外 26／未生成・券種なし 24／役割馬の行き先 {'BUDGET_COMPRESSED': 116, 'PURCHASED': 150}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 18R、2着が P2 役割 2R）：STATIC 2/7（平均3.43位）／STYLE_COND 3/7（平均3.29位） 救済1・喪失0／MARKET_COND 3/7（平均2.29位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 11R、2着が P2 役割 12R）：STATIC 13/14（平均2.64位）／STYLE_COND 12/14（平均2.64位） 救済0・喪失1／MARKET_COND 13/14（平均2.43位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 33,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 11,860 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 50,860 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
