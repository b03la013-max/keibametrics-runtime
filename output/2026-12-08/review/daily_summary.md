# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 46.7%／正式推薦 PFS 79.6%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_P2': 4, 'NONE': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 6 | 6.7 | 11.4 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2} |
| KNZ | 6 | 92.1 | 16.0 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 6 | 28.7 | 45.6 | {'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 46.7%／正式推薦 79.6%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 33.3% | 60.0% | 33.3% | 23.3% | 16.7% | 20.0% | 26.7% | 1.43 |
| 正式推薦 | 30 | 30.0% | 63.3% | 63.3% | 80.0% | 100.0% | 83.3% | 50.0% | 1.73 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.0%、差+23.3）／P2 平均1.0頭 的中23.3%（無作為10.0%、差+13.3）／P3 平均1.0頭 的中16.7%（無作為10.0%、差+6.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.3%（無作為30.1%、差+33.2）／P2 平均6.0頭 的中80.0%（無作為60.2%、差+19.8）／P3 平均10.27頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.2/40（選択性補正込み）・能力順位 13.67/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.5/40（選択性補正込み）・能力順位 14.36/20（30R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（11.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 2R／的中 11R のうち的中赤字 8R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 47.4%（同じ30Rの実績 46.7%）／券種別 EXACTA 17点 PFS 57.6%／TRIFECTA 40点 PFS 58.2%／TRIO 154点 PFS 35.4%／WIDE 48点 PFS 66.2%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 38.3% 的中赤字 0/1／OPEN 1R PFS 344.4% 的中赤字 0/1／SOLID 16R PFS 33.9% 的中赤字 7/8／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 29R：実績 46.4% − ミラー 49.2% = Δ -2.8pt（95%区間 -45.8〜41.1、最高1R除き -15.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（30R）／組だけ的中（三連単は外れ）6R・着順まで的中 15R／的中 20R のうち的中赤字 15R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 40.7%（同じ30Rの実績 79.6%）／券種別 EXACTA 525点 PFS 68.5%／TRIFECTA 1275点 PFS 84.2%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 65.8% 的中赤字 6/8／OPEN 1R PFS 450.2% 的中赤字 0/1／SOLID 16R PFS 71.1% 的中赤字 8/10／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 29R：実績 82.0% − ミラー 137.2% = Δ -55.2pt（95%区間 -159.9〜22.1、最高1R除き -57.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 12／予算で削除 0／予想で除外 29／未生成・券種なし 49／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 34／予算で削除 6／予想で除外 23／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 225, 'BUDGET_COMPRESSED': 83}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 20R、2着が P2 役割 3R）：STATIC 3/10（平均3.6位）／STYLE_COND 2/10（平均3.6位） 救済0・喪失1／MARKET_COND 4/10（平均2.0位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 11R、2着が P2 役割 15R）：STATIC 16/19（平均3.53位）／STYLE_COND 16/19（平均3.53位） 救済0・喪失0／MARKET_COND 17/18（平均2.5位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 15 | 63,150 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 50,120 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 123,150 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
