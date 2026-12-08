# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 37／PAPER PFS 54.4%／正式推薦 PFS 80.9%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 5, 'NONE': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 8 | 39.1 | 12.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| KNZ | 8 | 82.4 | 26.9 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 9 | 44.3 | 80.9 | {'NONE': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 42／正式試行 42・発走前送信 42（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 42／Signed FINAL 42／KRS5000 42／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 54.4%／正式推薦 80.9%／実購入なし
5. Learning：RESULT署名検証 37／学習状態保存 37／前Raceの学習状態を結合した正式Race 42（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 37 | 35.1% | 59.5% | 35.1% | 21.6% | 13.5% | 16.2% | 29.7% | 1.49 |
| 正式推薦 | 37 | 32.4% | 67.6% | 67.6% | 81.1% | 100.0% | 86.5% | 48.6% | 1.7 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.1%（無作為10.0%、差+25.2）／P2 平均1.0頭 的中21.6%（無作為10.0%、差+11.6）／P3 平均1.0頭 的中13.5%（無作為10.0%、差+3.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.6%（無作為29.9%、差+37.6）／P2 平均6.0頭 的中81.1%（無作為59.8%、差+21.2）／P3 平均10.3頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.43/40（選択性補正込み）・能力順位 13.93/20（37R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.95/40（選択性補正込み）・能力順位 14.51/20（37R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（9.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 2R／的中 15R のうち的中赤字 10R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 43.2%（同じ37Rの実績 54.4%）／券種別 EXACTA 19点 PFS 51.6%／TRIFECTA 40点 PFS 58.2%／TRIO 189点 PFS 47.0%／WIDE 60点 PFS 74.2%／WIN 2点 PFS 105.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 51.1% 的中赤字 0/2／OPEN 2R PFS 193.8% 的中赤字 0/1／SOLID 19R PFS 43.8% 的中赤字 9/11／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 36R：実績 54.3% − ミラー 45.3% = Δ 8.9pt（95%区間 -32.3〜49.6、最高1R除き -1.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（37R）／組だけ的中（三連単は外れ）8R・着順まで的中 18R／的中 26R のうち的中赤字 20R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 34.9%（同じ37Rの実績 80.9%）／券種別 EXACTA 645点 PFS 69.2%／TRIFECTA 1575点 PFS 85.7%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 82.5% 的中赤字 7/10／OPEN 2R PFS 240.6% 的中赤字 1/2／SOLID 19R PFS 66.4% 的中赤字 11/13／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 36R：実績 82.8% − ミラー 116.4% = Δ -33.6pt（95%区間 -127.1〜33.6、最高1R除き -34.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、37R×3券種）：購入 15／予算で削除 0／予想で除外 34／未生成・券種なし 62／役割馬の行き先 {'PURCHASED': 111}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、37R×3券種）：購入 43／予算で削除 8／予想で除外 26／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 281, 'BUDGET_COMPRESSED': 100}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 24R、2着が P2 役割 3R）：STATIC 3/13（平均3.38位）／STYLE_COND 2/13（平均3.31位） 救済0・喪失1／MARKET_COND 4/13（平均2.08位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 25R／W外 12R、2着が P2 役割 20R）：STATIC 22/25（平均3.28位）／STYLE_COND 22/25（平均3.24位） 救済0・喪失0／MARKET_COND 23/24（平均2.54位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 20 | 83,010 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 54,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 37 | 149,010 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
