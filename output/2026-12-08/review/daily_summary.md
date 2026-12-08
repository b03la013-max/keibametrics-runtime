# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 25／PAPER PFS 50.1%／正式推薦 PFS 92.4%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 10, 'NONE': 4, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 5 | 7.7 | 13.7 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |
| KNZ | 4 | 147.9 | 16.6 | {'CAPITAL_EFFICIENCY': 4} |
| MIZ | 11 | 55.8 | 175.1 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 3} |
| NGY | 5 | 0.0 | 49.9 | {'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 50.1%／正式推薦 92.4%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 32.0% | 64.0% | 32.0% | 20.0% | 20.0% | 16.0% | 28.0% | 1.44 |
| 正式推薦 | 25 | 32.0% | 68.0% | 68.0% | 80.0% | 100.0% | 84.0% | 56.0% | 1.76 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.0%（無作為9.9%、差+22.1）／P2 平均1.0頭 的中20.0%（無作為9.9%、差+10.1）／P3 平均1.0頭 的中20.0%（無作為9.9%、差+10.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中68.0%（無作為29.8%、差+38.2）／P2 平均6.0頭 的中80.0%（無作為59.7%、差+20.3）／P3 平均10.36頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.04/40（選択性補正込み）・能力順位 13.81/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.13/40（選択性補正込み）・能力順位 14.73/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（8.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 1R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 34.3%（同じ25Rの実績 50.1%）／券種別 EXACTA 11点 PFS 54.5%／TRIFECTA 24点 PFS 52.9%／TRIO 129点 PFS 39.6%／WIDE 42点 PFS 75.7%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 46.0% 的中赤字 0/1／OPEN 1R PFS 344.4% 的中赤字 0/1／SOLID 13R PFS 30.1% 的中赤字 7/7／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 24R：実績 49.8% − ミラー 59.0% = Δ -9.2pt（95%区間 -58.0〜48.3、最高1R除き -25.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）5R・着順まで的中 14R／的中 17R のうち的中赤字 12R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 33.7%（同じ25Rの実績 92.4%）／券種別 EXACTA 435点 PFS 74.3%／TRIFECTA 1065点 PFS 99.8%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 75.9% 的中赤字 5/7／OPEN 1R PFS 450.2% 的中赤字 0/1／SOLID 13R PFS 83.8% 的中赤字 6/8／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 24R：実績 95.8% − ミラー 141.6% = Δ -45.9pt（95%区間 -170.7〜43.6、最高1R除き -47.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 9／予算で削除 0／予想で除外 23／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 30／予算で削除 5／予想で除外 17／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 189, 'BUDGET_COMPRESSED': 70}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 17R、2着が P2 役割 3R）：STATIC 3/8（平均3.38位）／STYLE_COND 2/8（平均3.38位） 救済0・喪失1／MARKET_COND 4/8（平均1.5位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 8R、2着が P2 役割 14R）：STATIC 15/17（平均3.47位）／STYLE_COND 15/17（平均3.47位） 救済0・喪失0／MARKET_COND 15/16（平均2.31位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 12 | 49,840 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 35,370 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 97,840 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
