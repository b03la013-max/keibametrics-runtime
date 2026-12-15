# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 9.6%／正式推薦 PFS 119.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 1, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 6 | 15.0 | 11.5 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3} |
| MIZ | 6 | 4.4 | 227.3 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 18／正式試行 18・発走前送信 18（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 9.6%／正式推薦 119.4%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 33.3% | 58.3% | 33.3% | 16.7% | 41.7% | 8.3% | 8.3% | 1.42 |
| 正式推薦 | 12 | 41.7% | 58.3% | 58.3% | 83.3% | 100.0% | 58.3% | 16.7% | 1.42 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.9%、差+22.4）／P2 平均1.0頭 的中16.7%（無作為10.9%、差+5.8）／P3 平均1.0頭 的中41.7%（無作為10.9%、差+30.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.3%（無作為32.7%、差+25.6）／P2 平均6.0頭 的中83.3%（無作為65.4%、差+17.9）／P3 平均9.42頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.25/40（選択性補正込み）・能力順位 13.05/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.0/40（選択性補正込み）・能力順位 12.66/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）1R・着順まで的中 0R／的中 4R のうち的中赤字 4R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 27.2%（同じ12Rの実績 9.6%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 60点 PFS 4.5%／WIDE 22点 PFS 16.4%／WIN 1点 PFS 190.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 6.6% 的中赤字 1/1／SOLID 7R PFS 12.9% 的中赤字 3/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 11R：実績 10.5% − ミラー 67.7% = Δ -57.2pt（95%区間 -98.2〜-23.2、最高1R除き -62.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）0R・着順まで的中 2R／的中 5R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 16.7%（同じ12Rの実績 119.4%）／券種別 EXACTA 161点 PFS 63.4%／TRIFECTA 199点 PFS 164.8%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 9.8% 的中赤字 1/1／SOLID 7R PFS 199.1% 的中赤字 3/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 11R：実績 130.3% − ミラー 47.3% = Δ 82.9pt（95%区間 -67.0〜345.0、最高1R除き -41.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 1／予算で削除 0／予想で除外 12／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 7／予算で削除 3／予想で除外 14／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 72, 'BUDGET_COMPRESSED': 41}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 8R、2着が P2 役割 2R）：STATIC 2/4（平均3.75位）／STYLE_COND 2/4（平均3.75位） 救済0・喪失0／MARKET_COND 2/4（平均4.25位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 5R、2着が P2 役割 5R）：STATIC 6/7（平均3.86位）／STYLE_COND 6/7（平均3.86位） 救済0・喪失0／MARKET_COND 6/7（平均3.86位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 5 | 15,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 8,760 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 29,760 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
