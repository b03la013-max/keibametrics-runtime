# 地方版 2026-12-26 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 11／PAPER PFS 40.7%／正式推薦 PFS 355.3%
- 第一失敗：{'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'NONE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 1 | 0.0 | 12.0 | {'PREDICTION_ROLE_W': 1} |
| MIZ | 8 | 54.4 | 16.2 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |
| SAG | 2 | 0.0 | 1883.2 | {'NONE': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 19／正式試行 19・発走前送信 19（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 19／Signed FINAL 19／KRS5000 19／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 40.7%／正式推薦 355.3%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 19（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 11 | 9.1% | 54.5% | 9.1% | 9.1% | 0.0% | 9.1% | 27.3% | 1.64 |
| 正式推薦 | 11 | 27.3% | 54.5% | 54.5% | 90.9% | 100.0% | 63.6% | 27.3% | 1.45 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中9.1%（無作為9.7%、差-0.6）／P2 平均1.0頭 的中9.1%（無作為9.7%、差-0.6）／P3 平均1.0頭 的中0.0%（無作為9.7%、差-9.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中54.5%（無作為29.1%、差+25.5）／P2 平均6.0頭 的中90.9%（無作為58.2%、差+32.7）／P3 平均10.45頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.82/40（選択性補正込み）・能力順位 13.31/20（11R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.16/40（選択性補正込み）・能力順位 13.6/20（11R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（6.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 1R／的中 3R のうち的中赤字 1R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 59.3%（同じ11Rの実績 40.7%）／券種別 EXACTA 5点 PFS 34.0%／TRIFECTA 8点 PFS 105.0%／TRIO 59点 PFS 39.5%／WIDE 18点 PFS 20.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 21.9% 的中赤字 0/1／SOLID 3R PFS 47.8% 的中赤字 1/1／UNKNOWN 1R PFS 147.1% 的中赤字 0/1／市場ミラーとの差 10R：実績 31.8% − ミラー 64.6% = Δ -32.9pt（95%区間 -144.2〜47.8、最高1R除き -60.6pt）／市場ミラー対象外 1/11R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）11R：PARTIAL 11R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 11R、NO_PRE_RACE_ODDS_WIDE 9R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（11R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 7R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 86.1%（同じ11Rの実績 355.3%）／券種別 EXACTA 174点 PFS 421.1%／TRIFECTA 475点 PFS 337.9%／TRIO 11点 PFS 65.5%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 544.8% 的中赤字 3/4／SOLID 3R PFS 4.4% 的中赤字 2/2／UNKNOWN 1R PFS 81.3% 的中赤字 1/1／市場ミラーとの差 10R：実績 382.7% − ミラー 53.2% = Δ 329.5pt（95%区間 -97.1〜1110.8、最高1R除き -52.3pt）／市場ミラー対象外 1/11R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）11R：PARTIAL 10R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 11R、NO_PRE_RACE_ODDS_TRIFECTA 11R）
- PAPER 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 5／予算で削除 0／予想で除外 9／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 33}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 9／予算で削除 3／予想で除外 11／未生成・券種なし 10／役割馬の行き先 {'BUDGET_COMPRESSED': 32, 'PURCHASED': 83}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 10R、2着が P2 役割 1R）：STATIC 1/1（平均1.0位）／STYLE_COND 1/1（平均1.0位） 救済0・喪失0／MARKET_COND 1/1（平均1.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 5R、2着が P2 役割 5R）：STATIC 5/6（平均3.17位）／STYLE_COND 5/6（平均3.33位） 救済0・喪失0／MARKET_COND 5/5（平均3.0位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 6 | 27,480 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 28,650 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 11 | 51,480 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
