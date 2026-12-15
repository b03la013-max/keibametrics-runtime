# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 13／PAPER PFS 26.5%／正式推薦 PFS 110.2%
- 第一失敗：{'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 1 | 231.4 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KSM | 6 | 15.0 | 11.5 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3} |
| MIZ | 6 | 4.4 | 227.3 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 20／正式試行 20・発走前送信 20（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 20／Signed FINAL 20／KRS5000 20／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 26.5%／正式推薦 110.2%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 20（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 13 | 38.5% | 61.5% | 38.5% | 23.1% | 38.5% | 7.7% | 15.4% | 1.46 |
| 正式推薦 | 13 | 38.5% | 53.8% | 53.8% | 84.6% | 100.0% | 53.8% | 15.4% | 1.38 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.5%（無作為10.9%、差+27.5）／P2 平均1.0頭 的中23.1%（無作為10.9%、差+12.2）／P3 平均1.0頭 的中38.5%（無作為10.9%、差+27.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中53.8%（無作為32.7%、差+21.1）／P2 平均6.0頭 的中84.6%（無作為65.5%、差+19.1）／P3 平均9.38頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.31/40（選択性補正込み）・能力順位 13.39/20（13R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.61/40（選択性補正込み）・能力順位 12.68/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 5R のうち的中赤字 4R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 27.0%（同じ13Rの実績 26.5%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 65点 PFS 25.5%／WIDE 24点 PFS 24.6%／WIN 1点 PFS 190.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 6.6% 的中赤字 1/1／SOLID 8R PFS 40.2% 的中赤字 3/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 12R：実績 28.7% − ミラー 66.4% = Δ -37.6pt（95%区間 -86.2〜16.5、最高1R除き -57.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）0R・着順まで的中 2R／的中 5R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 16.0%（同じ13Rの実績 110.2%）／券種別 EXACTA 174点 PFS 58.6%／TRIFECTA 216点 PFS 151.8%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 9.8% 的中赤字 1/1／SOLID 8R PFS 174.2% 的中赤字 3/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 12R：実績 119.4% − ミラー 45.0% = Δ 74.4pt（95%区間 -63.0〜311.4、最高1R除き -39.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 2／予算で削除 0／予想で除外 12／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 39}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 7／予算で削除 3／予想で除外 16／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 78, 'BUDGET_COMPRESSED': 44}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 8R、2着が P2 役割 3R）：STATIC 3/5（平均3.2位）／STYLE_COND 3/5（平均3.2位） 救済0・喪失0／MARKET_COND 2/5（平均4.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 6R、2着が P2 役割 5R）：STATIC 6/7（平均3.86位）／STYLE_COND 6/7（平均3.86位） 救済0・喪失0／MARKET_COND 6/7（平均3.86位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 18,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 8,760 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 13 | 32,760 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
