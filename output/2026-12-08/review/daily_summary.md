# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 36／PAPER PFS 54.9%／正式推薦 PFS 81.9%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_P2': 5, 'NONE': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 8 | 39.1 | 12.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| KNZ | 7 | 87.6 | 24.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 9 | 44.3 | 80.9 | {'NONE': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 41／正式試行 41・発走前送信 41（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 41／Signed FINAL 41／KRS5000 41／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 54.9%／正式推薦 81.9%／実購入なし
5. Learning：RESULT署名検証 36／学習状態保存 36／前Raceの学習状態を結合した正式Race 41（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 36 | 36.1% | 58.3% | 36.1% | 22.2% | 13.9% | 16.7% | 30.6% | 1.47 |
| 正式推薦 | 36 | 30.6% | 66.7% | 66.7% | 80.6% | 100.0% | 86.1% | 47.2% | 1.69 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.1%（無作為9.9%、差+26.2）／P2 平均1.0頭 的中22.2%（無作為9.9%、差+12.3）／P3 平均1.0頭 的中13.9%（無作為9.9%、差+3.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為29.8%、差+36.8）／P2 平均6.0頭 的中80.6%（無作為59.7%、差+20.9）／P3 平均10.33頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.44/40（選択性補正込み）・能力順位 13.91/20（36R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.93/40（選択性補正込み）・能力順位 14.48/20（36R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（9.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 2R／的中 14R のうち的中赤字 9R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 43.9%（同じ36Rの実績 54.9%）／券種別 EXACTA 19点 PFS 51.6%／TRIFECTA 40点 PFS 58.2%／TRIO 184点 PFS 48.3%／WIDE 58点 PFS 72.9%／WIN 2点 PFS 105.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 51.1% 的中赤字 0/2／OPEN 2R PFS 193.8% 的中赤字 0/1／SOLID 18R PFS 44.3% 的中赤字 8/10／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 35R：実績 54.8% − ミラー 45.7% = Δ 9.1pt（95%区間 -32.0〜51.5、最高1R除き -1.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（36R）／組だけ的中（三連単は外れ）8R・着順まで的中 17R／的中 25R のうち的中赤字 19R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 35.7%（同じ36Rの実績 81.9%）／券種別 EXACTA 627点 PFS 70.1%／TRIFECTA 1533点 PFS 86.7%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 82.5% 的中赤字 7/10／OPEN 2R PFS 240.6% 的中赤字 1/2／SOLID 18R PFS 67.7% 的中赤字 10/12／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 35R：実績 83.9% − ミラー 119.4% = Δ -35.5pt（95%区間 -125.6〜33.7、最高1R除き -36.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 15／予算で削除 0／予想で除外 33／未生成・券種なし 60／役割馬の行き先 {'PURCHASED': 108}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 41／予算で削除 8／予想で除外 26／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 272, 'BUDGET_COMPRESSED': 100}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 23R、2着が P2 役割 3R）：STATIC 3/13（平均3.38位）／STYLE_COND 2/13（平均3.31位） 救済0・喪失1／MARKET_COND 4/13（平均2.08位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 24R／W外 12R、2着が P2 役割 19R）：STATIC 21/24（平均3.38位）／STYLE_COND 21/24（平均3.29位） 救済0・喪失0／MARKET_COND 22/23（平均2.43位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 19 | 79,680 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 54,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 36 | 145,680 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
