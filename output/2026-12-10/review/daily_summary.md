# 地方版 2026-12-10 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 18／PAPER PFS 47.8%／正式推薦 PFS 64.4%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'NONE': 4, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 84.0 | 126.2 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| NGY | 4 | 39.6 | 71.5 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 11 | 37.9 | 44.9 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 47.8%／正式推薦 64.4%／実購入なし
5. Learning：RESULT署名検証 18／学習状態保存 18／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 27.8% | 50.0% | 27.8% | 33.3% | 16.7% | 11.1% | 27.8% | 1.61 |
| 正式推薦 | 18 | 22.2% | 50.0% | 50.0% | 77.8% | 100.0% | 50.0% | 22.2% | 1.33 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.8%（無作為9.8%、差+17.9）／P2 平均1.0頭 的中33.3%（無作為9.8%、差+23.5）／P3 平均1.0頭 的中16.7%（無作為9.8%、差+6.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為29.5%、差+20.5）／P2 平均6.0頭 的中77.8%（無作為59.0%、差+18.8）／P3 平均10.44頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.17/40（選択性補正込み）・能力順位 14.04/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.71/40（選択性補正込み）・能力順位 12.82/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,100円（7.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 6R のうち的中赤字 1R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 81.0%（同じ18Rの実績 47.8%）／券種別 EXACTA 8点 PFS 32.5%／TRIFECTA 16点 PFS 38.1%／TRIO 90点 PFS 40.1%／WIDE 30点 PFS 81.7%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 110.0% 的中赤字 0/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 25.0% 的中赤字 1/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 17R：実績 50.2% − ミラー 43.3% = Δ 6.9pt（95%区間 -16.6〜40.4、最高1R除き -5.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）1R・着順まで的中 4R／的中 7R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 81.2%（同じ18Rの実績 64.4%）／券種別 EXACTA 218点 PFS 77.8%／TRIFECTA 322点 PFS 55.3%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 114.8% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 47.0% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 17R：実績 68.2% − ミラー 49.6% = Δ 18.5pt（95%区間 -15.4〜65.3、最高1R除き 19.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 7／予算で削除 0／予想で除外 16／未生成・券種なし 31／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 11／予算で削除 3／予想で除外 22／未生成・券種なし 18／役割馬の行き先 {'BUDGET_COMPRESSED': 80, 'PURCHASED': 108}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 13R、2着が P2 役割 2R）：STATIC 2/5（平均2.6位）／STYLE_COND 2/5（平均2.6位） 救済0・喪失0／MARKET_COND 2/5（平均2.6位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 9R、2着が P2 役割 7R）：STATIC 8/9（平均3.0位）／STYLE_COND 7/9（平均3.11位） 救済0・喪失1／MARKET_COND 8/9（平均2.89位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 27,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 6,020 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 39,020 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
