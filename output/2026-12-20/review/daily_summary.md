# 地方版 2026-12-20 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 56.7%／正式推薦 PFS 50.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 14, 'NONE': 4, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 9 | 72.2 | 37.0 | {'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 33.6 | 57.6 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 10 | 72.5 | 53.4 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 6, 'NONE': 2} |

## 日次自律監査

1. 配送：管理 34R／PAPER発走前送信 34／正式試行 34・発走前送信 34（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 34／Signed FINAL 34／KRS5000 34／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 56.7%／正式推薦 50.2%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 34（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 38.7% | 61.3% | 38.7% | 19.4% | 19.4% | 12.9% | 22.6% | 1.55 |
| 正式推薦 | 31 | 48.4% | 64.5% | 64.5% | 90.3% | 100.0% | 71.0% | 45.2% | 1.65 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.7%（無作為9.9%、差+28.8）／P2 平均1.0頭 的中19.4%（無作為9.9%、差+9.5）／P3 平均1.0頭 的中19.4%（無作為9.9%、差+9.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.5%（無作為29.7%、差+34.8）／P2 平均6.0頭 的中90.3%（無作為59.4%、差+30.9）／P3 平均10.42頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.23/40（選択性補正込み）・能力順位 13.87/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.3/40（選択性補正込み）・能力順位 14.48/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,300円（8.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 1R／的中 12R のうち的中赤字 8R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 28.9%（同じ31Rの実績 56.7%）／券種別 EXACTA 22点 PFS 66.4%／TRIFECTA 32点 PFS 82.8%／TRIO 159点 PFS 52.6%／WIDE 44点 PFS 47.5%／WIN 5点 PFS 56.0%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 28.6% 的中赤字 4/5／OPEN 3R PFS 40.0% 的中赤字 0/1／SOLID 10R PFS 112.4% 的中赤字 4/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 30R：実績 60.4% − ミラー 62.7% = Δ -2.4pt（95%区間 -63.8〜58.2、最高1R除き -18.0pt）／市場ミラー対象外 1/31R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）31R：PARTIAL 31R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 9R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 31R、NO_PRE_RACE_ODDS_WIDE 22R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）4R・着順まで的中 14R／的中 20R のうち的中赤字 15R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 25.3%（同じ31Rの実績 50.2%）／券種別 EXACTA 477点 PFS 54.8%／TRIFECTA 1383点 PFS 48.7%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 62.5% 的中赤字 7/11／OPEN 3R PFS 15.2% 的中赤字 1/1／SOLID 10R PFS 44.8% 的中赤字 7/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 30R：実績 51.9% − ミラー 101.7% = Δ -49.8pt（95%区間 -170.0〜33.1、最高1R除き -56.8pt）／市場ミラー対象外 1/31R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）31R：PARTIAL 28R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 31R、NO_PRE_RACE_ODDS_TRIFECTA 31R）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 11／予算で削除 0／予想で除外 33／未生成・券種なし 49／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 33／予算で削除 6／予想で除外 24／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 227, 'BUDGET_COMPRESSED': 96}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 19R、2着が P2 役割 3R）：STATIC 3/12（平均3.67位）／STYLE_COND 3/12（平均3.67位） 救済0・喪失0／MARKET_COND 4/12（平均2.75位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 11R、2着が P2 役割 18R）：STATIC 19/20（平均2.85位）／STYLE_COND 19/20（平均3.0位） 救済0・喪失0／MARKET_COND 17/20（平均2.8位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 15 | 49,300 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 57,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 115,300 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
