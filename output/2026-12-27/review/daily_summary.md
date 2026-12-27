# 地方版 2026-12-27 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 23／PAPER PFS 15.9%／正式推薦 PFS 70.4%
- 第一失敗：{'NONE': 4, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 4}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 5 | 51.6 | 160.4 | {'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 3.8 | 60.3 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| SAG | 6 | 11.0 | 15.6 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 33R／PAPER発走前送信 27／正式試行 27・発走前送信 27（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 27／Signed FINAL 27／KRS5000 27／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 15.9%／正式推薦 70.4%／実購入なし
5. Learning：RESULT署名検証 23／学習状態保存 23／前Raceの学習状態を結合した正式Race 27（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 23 | 17.4% | 56.5% | 17.4% | 13.0% | 13.0% | 0.0% | 8.7% | 1.3 |
| 正式推薦 | 23 | 43.5% | 60.9% | 60.9% | 56.5% | 100.0% | 65.2% | 26.1% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中17.4%（無作為9.2%、差+8.2）／P2 平均1.0頭 的中13.0%（無作為9.2%、差+3.9）／P3 平均1.0頭 的中13.0%（無作為9.2%、差+3.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.9%（無作為27.5%、差+33.4）／P2 平均6.0頭 的中56.5%（無作為55.0%、差+1.5）／P3 平均11.09頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.61/40（選択性補正込み）・能力順位 13.36/20（23R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.19/40（選択性補正込み）・能力順位 13.94/20（23R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 7.7倍／同じ点数を無作為に選んだ場合の期待PFS 54.8%（同じ23Rの実績 15.9%）／券種別 EXACTA 5点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 121点 PFS 12.7%／WIDE 42点 PFS 30.2%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 12.1% 的中赤字 0/1／OPEN 2R PFS 13.8% 的中赤字 1/1／SOLID 7R PFS 24.7% 的中赤字 2/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 22R：実績 16.5% − ミラー 54.1% = Δ -37.5pt（95%区間 -101.5〜8.1、最高1R除き -36.9pt）／市場ミラー対象外 1/23R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）23R：PARTIAL 22R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 23R、NO_PRE_RACE_ODDS_WIDE 21R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 14,200円（10.3%）／保護層の資金比率 0.0（23R）／組だけ的中（三連単は外れ）4R・着順まで的中 6R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 38.0%（同じ23Rの実績 70.4%）／券種別 EXACTA 372点 PFS 53.8%／TRIFECTA 948点 PFS 69.4%／TRIO 60点 PFS 188.8%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 21.3% 的中赤字 2/3／OPEN 2R PFS 51.7% 的中赤字 0/1／SOLID 7R PFS 174.9% 的中赤字 2/4／UNKNOWN 1R PFS 14.5% 的中赤字 1/1／市場ミラーとの差 22R：実績 72.9% − ミラー 81.1% = Δ -8.2pt（95%区間 -132.8〜93.2、最高1R除き -36.8pt）／市場ミラー対象外 1/23R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）23R：PARTIAL 17R・UNKNOWN 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 23R、NO_PRE_RACE_ODDS_TRIFECTA 23R、NO_PRE_RACE_ODDS_TRIO 5R）
- PAPER 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 2／予算で削除 0／予想で除外 24／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 69}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 17／予算で削除 5／予想で除外 29／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 169, 'BUDGET_COMPRESSED': 86}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 19R、2着が P2 役割 1R）：STATIC 1/4（平均6.25位）／STYLE_COND 1/4（平均6.0位） 救済0・喪失0／MARKET_COND 2/4（平均2.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 9R、2着が P2 役割 8R）：STATIC 8/14（平均4.86位）／STYLE_COND 9/14（平均4.86位） 救済1・喪失0／MARKET_COND 10/13（平均4.15位） 救済4・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 52,160 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 13,290 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 23 | 97,290 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
