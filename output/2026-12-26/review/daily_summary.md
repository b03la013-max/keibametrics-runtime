# 地方版 2026-12-26 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 7／PAPER PFS 60.7%／正式推薦 PFS 18.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 7 | 60.7 | 18.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 11／正式試行 11・発走前送信 11（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 11／Signed FINAL 11／KRS5000 11／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 60.7%／正式推薦 18.6%／実購入なし
5. Learning：RESULT署名検証 7／学習状態保存 7／前Raceの学習状態を結合した正式Race 11（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 7 | 14.3% | 71.4% | 14.3% | 14.3% | 0.0% | 14.3% | 42.9% | 1.86 |
| 正式推薦 | 7 | 42.9% | 71.4% | 71.4% | 85.7% | 100.0% | 85.7% | 14.3% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中14.3%（無作為9.6%、差+4.6）／P2 平均1.0頭 的中14.3%（無作為9.6%、差+4.6）／P3 平均1.0頭 的中0.0%（無作為9.6%、差-9.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中71.4%（無作為28.9%、差+42.5）／P2 平均6.0頭 的中85.7%（無作為57.8%、差+27.9）／P3 平均10.43頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.29/40（選択性補正込み）・能力順位 14.43/20（7R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.62/40（選択性補正込み）・能力順位 14.53/20（7R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（9.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 1R／的中 3R のうち的中赤字 1R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 71.9%（同じ7Rの実績 60.7%）／券種別 EXACTA 5点 PFS 34.0%／TRIFECTA 8点 PFS 105.0%／TRIO 37点 PFS 63.0%／WIDE 10点 PFS 36.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 39.3% 的中赤字 0/1／SOLID 2R PFS 61.2% 的中赤字 1/1／UNKNOWN 1R PFS 147.1% 的中赤字 0/1／市場ミラーとの差 6R：実績 49.4% − ミラー 75.6% = Δ -26.1pt（95%区間 -216.1〜91.9、最高1R除き -72.9pt）／市場ミラー対象外 1/7R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 7R、NO_PRE_RACE_ODDS_WIDE 5R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（7R）／組だけ的中（三連単は外れ）1R・着順まで的中 1R／的中 5R のうち的中赤字 5R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 99.2%（同じ7Rの実績 18.6%）／券種別 EXACTA 111点 PFS 36.4%／TRIFECTA 309点 PFS 12.2%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 8.8% 的中赤字 2/2／SOLID 2R PFS 6.7% 的中赤字 2/2／UNKNOWN 1R PFS 81.3% 的中赤字 1/1／市場ミラーとの差 6R：実績 8.1% − ミラー 74.8% = Δ -66.7pt（95%区間 -153.0〜3.2、最高1R除き -80.0pt）／市場ミラー対象外 1/7R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 7R）
- PAPER 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 5／予算で削除 0／予想で除外 5／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 21}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 6／予算で削除 3／予想で除外 5／未生成・券種なし 7／役割馬の行き先 {'PURCHASED': 52, 'BUDGET_COMPRESSED': 21}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 6R、2着が P2 役割 1R）：STATIC 1/1（平均1.0位）／STYLE_COND 1/1（平均1.0位） 救済0・喪失0／MARKET_COND 1/1（平均1.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 2R、2着が P2 役割 4R）：STATIC 4/5（平均3.0位）／STYLE_COND 4/5（平均3.2位） 救済0・喪失0／MARKET_COND 4/4（平均2.25位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 5 | 22,200 | RECURRING |
| P1:ROLE_W_MISS | P1 | 2 | 11,370 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 7 | 34,200 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
