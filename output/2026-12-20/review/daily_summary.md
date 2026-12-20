# 地方版 2026-12-20 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 34／PAPER PFS 55.2%／正式推薦 PFS 45.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 14, 'NONE': 4, 'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 11 | 69.8 | 30.3 | {'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 33.6 | 57.6 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 11 | 66.3 | 48.5 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 6, 'NONE': 2} |

## 日次自律監査

1. 配送：管理 34R／PAPER発走前送信 34／正式試行 34・発走前送信 34（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 34／Signed FINAL 34／KRS5000 34／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 55.2%／正式推薦 45.8%／実購入なし
5. Learning：RESULT署名検証 34／学習状態保存 34／前Raceの学習状態を結合した正式Race 34（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 34 | 35.3% | 58.8% | 35.3% | 20.6% | 17.6% | 11.8% | 20.6% | 1.5 |
| 正式推薦 | 34 | 44.1% | 58.8% | 58.8% | 88.2% | 100.0% | 64.7% | 41.2% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.3%（無作為9.8%、差+25.5）／P2 平均1.0頭 的中20.6%（無作為9.8%、差+10.8）／P3 平均1.0頭 的中17.6%（無作為9.8%、差+7.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.8%（無作為29.4%、差+29.4）／P2 平均6.0頭 的中88.2%（無作為58.8%、差+29.4）／P3 平均10.53頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.59/40（選択性補正込み）・能力順位 13.68/20（34R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.4/40（選択性補正込み）・能力順位 14.06/20（34R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,300円（8.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 1R／的中 13R のうち的中赤字 8R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 32.6%（同じ34Rの実績 55.2%）／券種別 EXACTA 22点 PFS 66.4%／TRIFECTA 32点 PFS 82.8%／TRIO 174点 PFS 48.1%／WIDE 50点 PFS 57.4%／WIN 5点 PFS 56.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 25.8% 的中赤字 4/5／OPEN 4R PFS 56.1% 的中赤字 0/2／SOLID 10R PFS 112.4% 的中赤字 4/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 33R：実績 58.5% − ミラー 57.8% = Δ 0.7pt（95%区間 -57.5〜57.1、最高1R除き -13.3pt）／市場ミラー対象外 1/34R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）34R：PARTIAL 34R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 9R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 34R、NO_PRE_RACE_ODDS_WIDE 25R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（34R）／組だけ的中（三連単は外れ）4R・着順まで的中 14R／的中 20R のうち的中赤字 15R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 27.5%（同じ34Rの実績 45.8%）／券種別 EXACTA 522点 PFS 50.1%／TRIFECTA 1518点 PFS 44.3%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 56.0% 的中赤字 7/11／OPEN 4R PFS 11.4% 的中赤字 1/1／SOLID 10R PFS 44.8% 的中赤字 7/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 33R：実績 47.2% − ミラー 92.4% = Δ -45.2pt（95%区間 -158.1〜30.3、最高1R除き -51.5pt）／市場ミラー対象外 1/34R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）34R：PARTIAL 31R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 34R、NO_PRE_RACE_ODDS_TRIFECTA 34R）
- PAPER 実着順の組の行き先（B1・証拠のみ、34R×3券種）：購入 11／予算で削除 0／予想で除外 36／未生成・券種なし 55／役割馬の行き先 {'PURCHASED': 102}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、34R×3券種）：購入 33／予算で削除 7／予想で除外 30／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 248, 'BUDGET_COMPRESSED': 110}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 22R、2着が P2 役割 3R）：STATIC 3/12（平均3.67位）／STYLE_COND 3/12（平均3.67位） 救済0・喪失0／MARKET_COND 4/12（平均2.75位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 14R、2着が P2 役割 18R）：STATIC 19/20（平均2.85位）／STYLE_COND 19/20（平均3.0位） 救済0・喪失0／MARKET_COND 17/20（平均2.8位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 15 | 49,300 | RECURRING |
| P1:ROLE_W_MISS | P1 | 14 | 75,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 34 | 133,300 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
