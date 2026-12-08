# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 22／PAPER PFS 54.7%／正式推薦 PFS 67.7%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 9, 'NONE': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 4 | 9.2 | 1.4 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1} |
| KNZ | 4 | 147.9 | 16.6 | {'CAPITAL_EFFICIENCY': 4} |
| MIZ | 10 | 57.1 | 116.8 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| NGY | 4 | 0.0 | 62.4 | {'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 54.7%／正式推薦 67.7%／実購入なし
5. Learning：RESULT署名検証 22／学習状態保存 22／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 22 | 36.4% | 59.1% | 36.4% | 22.7% | 22.7% | 18.2% | 31.8% | 1.41 |
| 正式推薦 | 22 | 31.8% | 63.6% | 63.6% | 81.8% | 100.0% | 81.8% | 59.1% | 1.77 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.4%（無作為10.1%、差+26.3）／P2 平均1.0頭 的中22.7%（無作為10.1%、差+12.6）／P3 平均1.0頭 的中22.7%（無作為10.1%、差+12.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為30.3%、差+33.3）／P2 平均6.0頭 的中81.8%（無作為60.6%、差+21.2）／P3 平均10.23頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.68/40（選択性補正込み）・能力順位 13.76/20（22R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.53/40（選択性補正込み）・能力順位 14.69/20（22R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（9.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 1R／的中 9R のうち的中赤字 7R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 33.9%（同じ22Rの実績 54.7%）／券種別 EXACTA 11点 PFS 54.5%／TRIFECTA 24点 PFS 52.9%／TRIO 112点 PFS 45.6%／WIDE 36点 PFS 80.0%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 51.1% 的中赤字 0/1／OPEN 1R PFS 344.4% 的中赤字 0/1／SOLID 11R PFS 31.8% 的中赤字 6/6／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 21R：実績 54.6% − ミラー 59.9% = Δ -5.3pt（95%区間 -61.1〜54.0、最高1R除き -23.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（22R）／組だけ的中（三連単は外れ）4R・着順まで的中 13R／的中 15R のうち的中赤字 11R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 33.3%（同じ22Rの実績 67.7%）／券種別 EXACTA 384点 PFS 38.8%／TRIFECTA 936点 PFS 79.6%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 77.4% 的中赤字 4/6／OPEN 1R PFS 450.2% 的中赤字 0/1／SOLID 11R PFS 30.1% 的中赤字 6/7／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 21R：実績 70.3% − ミラー 121.9% = Δ -51.5pt（95%区間 -195.1〜48.2、最高1R除き -76.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 9／予算で削除 0／予想で除外 20／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 66}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 27／予算で削除 3／予想で除外 15／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 167, 'BUDGET_COMPRESSED': 58}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 14R、2着が P2 役割 3R）：STATIC 3/8（平均3.38位）／STYLE_COND 2/8（平均3.38位） 救済0・喪失1／MARKET_COND 4/8（平均1.5位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 8R、2着が P2 役割 12R）：STATIC 13/14（平均3.0位）／STYLE_COND 13/14（平均3.0位） 救済0・喪失0／MARKET_COND 12/13（平均2.23位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 11 | 47,620 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 35,370 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 22 | 89,620 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
