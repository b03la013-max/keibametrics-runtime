# 地方版 2026-12-20 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 29／PAPER PFS 44.9%／正式推薦 PFS 53.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 13, 'NONE': 4, 'PREDICTION_ROLE_W': 11, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 8 | 25.8 | 41.6 | {'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 4} |
| MIZ | 12 | 33.6 | 57.6 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 9 | 81.2 | 57.3 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 5, 'NONE': 2} |

## 日次自律監査

1. 配送：管理 34R／PAPER発走前送信 33／正式試行 33・発走前送信 33（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 33／Signed FINAL 33／KRS5000 33／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 44.9%／正式推薦 53.1%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 33（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 29 | 37.9% | 62.1% | 37.9% | 13.8% | 20.7% | 10.3% | 20.7% | 1.55 |
| 正式推薦 | 29 | 48.3% | 62.1% | 62.1% | 93.1% | 100.0% | 69.0% | 48.3% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.9%（無作為9.8%、差+28.1）／P2 平均1.0頭 的中13.8%（無作為9.8%、差+4.0）／P3 平均1.0頭 的中20.7%（無作為9.8%、差+10.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.1%（無作為29.5%、差+32.6）／P2 平均6.0頭 的中93.1%（無作為59.0%、差+34.1）／P3 平均10.48頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.83/40（選択性補正込み）・能力順位 13.92/20（29R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.3/40（選択性補正込み）・能力順位 14.54/20（29R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,700円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 11R のうち的中赤字 8R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 29.3%（同じ29Rの実績 44.9%）／券種別 EXACTA 17点 PFS 49.4%／TRIFECTA 24点 PFS 0.0%／TRIO 149点 PFS 50.1%／WIDE 44点 PFS 47.5%／WIN 4点 PFS 70.0%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 30.4% 的中赤字 4/5／OPEN 3R PFS 40.0% 的中赤字 0/1／SOLID 9R PFS 80.4% 的中赤字 4/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 28R：実績 48.1% − ミラー 66.7% = Δ -18.6pt（95%区間 -74.5〜40.3、最高1R除き -36.6pt）／市場ミラー対象外 1/29R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）29R：PARTIAL 29R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 3R、NO_PRE_RACE_ODDS_TRIO 29R、NO_PRE_RACE_ODDS_WIDE 22R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（29R）／組だけ的中（三連単は外れ）3R・着順まで的中 14R／的中 19R のうち的中赤字 14R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 25.7%（同じ29Rの実績 53.1%）／券種別 EXACTA 447点 PFS 56.0%／TRIFECTA 1293点 PFS 52.1%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 65.3% 的中赤字 6/10／OPEN 3R PFS 15.2% 的中赤字 1/1／SOLID 9R PFS 49.8% 的中赤字 7/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 28R：実績 55.0% − ミラー 84.9% = Δ -29.9pt（95%区間 -149.7〜43.7、最高1R除き -36.8pt）／市場ミラー対象外 1/29R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）29R：PARTIAL 26R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 29R、NO_PRE_RACE_ODDS_TRIFECTA 29R）
- PAPER 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 8／予算で削除 0／予想で除外 31／未生成・券種なし 48／役割馬の行き先 {'PURCHASED': 87}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 32／予算で削除 5／予想で除外 22／未生成・券種なし 28／役割馬の行き先 {'PURCHASED': 212, 'BUDGET_COMPRESSED': 92}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 18R、2着が P2 役割 2R）：STATIC 2/11（平均3.91位）／STYLE_COND 2/11（平均3.91位） 救済0・喪失0／MARKET_COND 4/11（平均2.82位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 11R、2着が P2 役割 17R）：STATIC 17/18（平均2.78位）／STYLE_COND 17/18（平均3.0位） 救済0・喪失0／MARKET_COND 15/18（平均2.89位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 44,390 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 57,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 29 | 104,390 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
