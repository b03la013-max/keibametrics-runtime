# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 50.8%／正式推薦 PFS 69.7%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 8, 'NONE': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 4 | 9.2 | 1.4 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1} |
| KNZ | 3 | 185.9 | 13.6 | {'CAPITAL_EFFICIENCY': 3} |
| MIZ | 10 | 57.1 | 116.8 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| NGY | 4 | 0.0 | 62.4 | {'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 50.8%／正式推薦 69.7%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 33.3% | 57.1% | 33.3% | 19.0% | 23.8% | 14.3% | 28.6% | 1.38 |
| 正式推薦 | 21 | 28.6% | 61.9% | 61.9% | 81.0% | 100.0% | 81.0% | 57.1% | 1.71 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.0%、差+23.4）／P2 平均1.0頭 的中19.0%（無作為10.0%、差+9.1）／P3 平均1.0頭 的中23.8%（無作為10.0%、差+13.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.9%（無作為29.9%、差+32.0）／P2 平均6.0頭 的中81.0%（無作為59.9%、差+21.1）／P3 平均10.33頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.0/40（選択性補正込み）・能力順位 13.64/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.42/40（選択性補正込み）・能力順位 14.54/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 36.5%（同じ21Rの実績 50.8%）／券種別 EXACTA 8点 PFS 42.5%／TRIFECTA 16点 PFS 0.0%／TRIO 107点 PFS 47.8%／WIDE 36点 PFS 80.0%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 51.1% 的中赤字 0/1／OPEN 1R PFS 344.4% 的中赤字 0/1／SOLID 10R PFS 20.3% 的中赤字 5/5／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 20R：実績 50.5% − ミラー 51.4% = Δ -0.9pt（95%区間 -58.9〜75.2、最高1R除き -20.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）4R・着順まで的中 12R／的中 14R のうち的中赤字 10R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 34.7%（同じ21Rの実績 69.7%）／券種別 EXACTA 366点 PFS 40.0%／TRIFECTA 894点 PFS 81.9%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 77.4% 的中赤字 4/6／OPEN 1R PFS 450.2% 的中赤字 0/1／SOLID 10R PFS 30.5% 的中赤字 5/6／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 20R：実績 72.6% − ミラー 126.7% = Δ -54.1pt（95%区間 -211.8〜50.9、最高1R除き -80.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 7／予算で削除 0／予想で除外 19／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 25／予算で削除 3／予想で除外 15／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 159, 'BUDGET_COMPRESSED': 58}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 14R、2着が P2 役割 2R）：STATIC 2/7（平均3.71位）／STYLE_COND 1/7（平均3.71位） 救済0・喪失1／MARKET_COND 4/7（平均1.43位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 8R、2着が P2 役割 11R）：STATIC 12/13（平均3.15位）／STYLE_COND 12/13（平均3.15位） 救済0・喪失0／MARKET_COND 11/12（平均2.25位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 10 | 43,150 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 35,370 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 85,150 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
