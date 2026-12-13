# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 52.9%／正式推薦 PFS 35.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 1, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 5 | 54.7 | 42.5 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| KOC | 4 | 57.5 | 10.9 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1} |
| SAG | 3 | 42.4 | 57.0 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 18／正式試行 18・発走前送信 18（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 52.9%／正式推薦 35.6%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 58.3% | 66.7% | 58.3% | 25.0% | 16.7% | 16.7% | 41.7% | 1.92 |
| 正式推薦 | 12 | 33.3% | 58.3% | 58.3% | 91.7% | 100.0% | 58.3% | 33.3% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中58.3%（無作為11.5%、差+46.8）／P2 平均1.0頭 的中25.0%（無作為11.5%、差+13.5）／P3 平均1.0頭 的中16.7%（無作為11.5%、差+5.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.3%（無作為34.6%、差+23.7）／P2 平均6.0頭 的中91.7%（無作為69.2%、差+22.4）／P3 平均8.83頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 19.75/40（選択性補正込み）・能力順位 14.77/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.34/40（選択性補正込み）・能力順位 13.73/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（11.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 37.9%（同じ12Rの実績 52.9%）／券種別 EXACTA 6点 PFS 93.3%／TRIFECTA 16点 PFS 83.8%／TRIO 60点 PFS 42.5%／WIDE 20点 PFS 47.5%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 37.1% 的中赤字 0/1／SOLID 8R PFS 58.9% 的中赤字 3/5／市場ミラーとの差 12R：実績 52.9% − ミラー 58.5% = Δ -5.6pt（95%区間 -48.5〜22.7、最高1R除き -17.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）1R・着順まで的中 4R／的中 6R のうち的中赤字 5R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 16.0%（同じ12Rの実績 35.6%）／券種別 EXACTA 154点 PFS 39.0%／TRIFECTA 206点 PFS 33.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 35.5% 的中赤字 2/2／SOLID 8R PFS 35.6% 的中赤字 3/4／市場ミラーとの差 12R：実績 35.6% − ミラー 48.2% = Δ -12.7pt（95%区間 -46.1〜20.4、最高1R除き -13.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 9／予算で削除 0／予想で除外 7／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 10／予算で削除 2／予想で除外 12／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 72, 'BUDGET_COMPRESSED': 34}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 5R、2着が P2 役割 3R）：STATIC 3/7（平均3.0位）／STYLE_COND 4/7（平均2.86位） 救済1・喪失0／MARKET_COND 1/7（平均2.57位） 救済1・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 5R、2着が P2 役割 6R）：STATIC 6/7（平均3.14位）／STYLE_COND 6/7（平均3.29位） 救済0・喪失0／MARKET_COND 7/7（平均2.29位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 5 | 15,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 6,660 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 24,660 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
