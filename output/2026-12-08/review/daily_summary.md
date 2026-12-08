# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 28／PAPER PFS 49.4%／正式推薦 PFS 84.3%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_P2': 4, 'NONE': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 5 | 7.7 | 13.7 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |
| KNZ | 5 | 104.1 | 13.3 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 6 | 28.7 | 45.6 | {'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 34／正式試行 34・発走前送信 34（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 34／Signed FINAL 34／KRS5000 34／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 49.4%／正式推薦 84.3%／実購入なし
5. Learning：RESULT署名検証 28／学習状態保存 28／前Raceの学習状態を結合した正式Race 34（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 28 | 35.7% | 64.3% | 35.7% | 17.9% | 17.9% | 21.4% | 28.6% | 1.46 |
| 正式推薦 | 28 | 32.1% | 67.9% | 67.9% | 78.6% | 100.0% | 85.7% | 53.6% | 1.79 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.7%（無作為10.0%、差+25.7）／P2 平均1.0頭 的中17.9%（無作為10.0%、差+7.8）／P3 平均1.0頭 的中17.9%（無作為10.0%、差+7.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.9%（無作為30.0%、差+37.8）／P2 平均6.0頭 的中78.6%（無作為60.0%、差+18.5）／P3 平均10.29頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.29/40（選択性補正込み）・能力順位 13.85/20（28R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.98/40（選択性補正込み）・能力順位 14.59/20（28R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（12.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 2R／的中 11R のうち的中赤字 8R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 45.5%（同じ28Rの実績 49.4%）／券種別 EXACTA 17点 PFS 57.6%／TRIFECTA 40点 PFS 58.2%／TRIO 144点 PFS 37.8%／WIDE 44点 PFS 72.3%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 46.0% 的中赤字 0/1／OPEN 1R PFS 344.4% 的中赤字 0/1／SOLID 16R PFS 33.9% 的中赤字 7/8／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 27R：実績 49.1% − ミラー 51.1% = Δ -2.0pt（95%区間 -44.3〜46.3、最高1R除き -15.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（28R）／組だけ的中（三連単は外れ）5R・着順まで的中 15R／的中 19R のうち的中赤字 14R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 38.7%（同じ28Rの実績 84.3%）／券種別 EXACTA 489点 PFS 69.9%／TRIFECTA 1191点 PFS 90.1%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 75.9% 的中赤字 5/7／OPEN 1R PFS 450.2% 的中赤字 0/1／SOLID 16R PFS 71.1% 的中赤字 8/10／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 27R：実績 86.9% − ミラー 136.8% = Δ -49.8pt（95%区間 -170.4〜26.7、最高1R除き -51.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 12／予算で削除 0／予想で除外 27／未生成・券種なし 45／役割馬の行き先 {'PURCHASED': 84}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 33／予算で削除 5／予想で除外 20／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 210, 'BUDGET_COMPRESSED': 78}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 18R、2着が P2 役割 3R）：STATIC 3/10（平均3.6位）／STYLE_COND 2/10（平均3.6位） 救済0・喪失1／MARKET_COND 4/10（平均2.0位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 9R、2着が P2 役割 15R）：STATIC 16/19（平均3.53位）／STYLE_COND 16/19（平均3.53位） 救済0・喪失0／MARKET_COND 17/18（平均2.5位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 58,930 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 39,900 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 28 | 112,930 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
