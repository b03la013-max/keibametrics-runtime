# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 43／PAPER PFS 68.4%／正式推薦 PFS 27.8%
- 第一失敗：{'PREDICTION_ROLE_P2': 12, 'NONE': 3, 'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 15}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 10 | 146.2 | 47.4 | {'PREDICTION_ROLE_P2': 3, 'NONE': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |
| MIZ | 12 | 86.3 | 35.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| NGY | 11 | 2.1 | 7.5 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 3} |
| SAG | 10 | 36.9 | 20.8 | {'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 48／正式試行 48・発走前送信 48（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 48／Signed FINAL 48／KRS5000 48／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 68.4%／正式推薦 27.8%／実購入なし
5. Learning：RESULT署名検証 43／学習状態保存 43／前Raceの学習状態を結合した正式Race 48（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 43 | 30.2% | 60.5% | 30.2% | 9.3% | 16.3% | 7.0% | 27.9% | 1.58 |
| 正式推薦 | 43 | 37.2% | 69.8% | 69.8% | 67.4% | 100.0% | 79.1% | 25.6% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.2%（無作為9.2%、差+21.0）／P2 平均1.0頭 的中9.3%（無作為9.2%、差+0.1）／P3 平均1.0頭 的中16.3%（無作為9.2%、差+7.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中69.8%（無作為27.7%、差+42.1）／P2 平均6.0頭 的中67.4%（無作為55.3%、差+12.1）／P3 平均10.95頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.16/40（選択性補正込み）・能力順位 14.25/20（43R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.02/40（選択性補正込み）・能力順位 14.05/20（43R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（5.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）12R・着順まで的中 0R／的中 17R のうち的中赤字 9R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 55.5%（同じ43Rの実績 67.0%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 223点 PFS 74.1%／WIDE 74点 PFS 78.9%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 84.2% 的中赤字 3/8／OPEN 2R PFS 90.0% 的中赤字 0/1／SOLID 18R PFS 48.0% 的中赤字 6/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 42R：実績 68.4% − ミラー 93.6% = Δ -25.2pt（95%区間 -130.4〜61.8、最高1R除き -49.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（43R）／組だけ的中（三連単は外れ）11R・着順まで的中 11R／的中 22R のうち的中赤字 19R／損益分岐の倍率 平均 59.1倍／同じ点数を無作為に選んだ場合の期待PFS 40.9%（同じ43Rの実績 27.4%）／券種別 EXACTA 735点 PFS 28.8%／TRIFECTA 1845点 PFS 26.9%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 18.4% 的中赤字 6/7／OPEN 2R PFS 74.6% 的中赤字 2/2／SOLID 18R PFS 37.4% 的中赤字 11/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 42R：実績 28.1% − ミラー 50.8% = Δ -22.7pt（95%区間 -48.5〜-1.5、最高1R除き -23.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 12／予算で削除 0／予想で除外 40／未生成・券種なし 77／役割馬の行き先 {'PURCHASED': 129}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 31／予算で削除 11／予想で除外 46／未生成・券種なし 41／役割馬の行き先 {'PURCHASED': 331, 'BUDGET_COMPRESSED': 140}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 30R、2着が P2 役割 2R）：STATIC 2/13（平均3.92位）／STYLE_COND 2/13（平均4.0位） 救済0・喪失0／MARKET_COND 4/13（平均2.62位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 30R／W外 13R、2着が P2 役割 18R）：STATIC 24/30（平均4.03位）／STYLE_COND 23/30（平均3.97位） 救済1・喪失2／MARKET_COND 25/29（平均3.03位） 救済4・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 19 | 69,930 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 64,130 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 12 | 72,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 43 | 195,930 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
