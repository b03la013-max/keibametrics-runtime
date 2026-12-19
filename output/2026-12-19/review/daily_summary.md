# 地方版 2026-12-19 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 15／PAPER PFS 69.6%／正式推薦 PFS 44.7%
- 第一失敗：{'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 6, 'NONE': 1, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 8 | 40.5 | 56.2 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 3, 'NONE': 1} |
| SAG | 7 | 97.3 | 30.9 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 23R／PAPER発走前送信 20／正式試行 20・発走前送信 20（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 20／Signed FINAL 20／KRS5000 20／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 69.6%／正式推薦 44.7%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 20（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 15 | 40.0% | 66.7% | 40.0% | 13.3% | 6.7% | 26.7% | 26.7% | 1.47 |
| 正式推薦 | 15 | 26.7% | 60.0% | 60.0% | 86.7% | 100.0% | 60.0% | 26.7% | 1.53 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為9.4%、差+30.6）／P2 平均1.0頭 的中13.3%（無作為9.4%、差+3.9）／P3 平均1.0頭 的中6.7%（無作為9.4%、差-2.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為28.3%、差+31.7）／P2 平均6.0頭 的中86.7%（無作為56.6%、差+30.0）／P3 平均10.67頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.0/40（選択性補正込み）・能力順位 13.71/20（15R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.62/40（選択性補正込み）・能力順位 13.65/20（15R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（5.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 1R／的中 7R のうち的中赤字 3R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 31.5%（同じ15Rの実績 69.6%）／券種別 EXACTA 13点 PFS 14.6%／TRIFECTA 8点 PFS 358.8%／TRIO 77点 PFS 53.2%／WIDE 18点 PFS 43.9%／WIN 5点 PFS 94.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 50.5% 的中赤字 2/5／SOLID 5R PFS 100.7% 的中赤字 1/2／市場ミラーとの差 15R：実績 69.6% − ミラー 25.5% = Δ 44.1pt（95%区間 -19.3〜110.3、最高1R除き 10.9pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）15R：PARTIAL 15R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 15R、NO_PRE_RACE_ODDS_WIDE 9R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（15R）／組だけ的中（三連単は外れ）3R・着順まで的中 4R／的中 8R のうち的中赤字 7R／損益分岐の倍率 平均 58.9倍／同じ点数を無作為に選んだ場合の期待PFS 33.7%（同じ15Rの実績 43.8%）／券種別 EXACTA 225点 PFS 51.3%（返還 300円・1R、返還後の有効投資 22,200円で PFS 52.0%）／TRIFECTA 675点 PFS 41.3%（返還 1,400円・1R、返還後の有効投資 66,100円で PFS 42.2%）／荒れ度（発走前・1番人気オッズ）MID 10R PFS 54.3% 的中赤字 5/6／SOLID 5R PFS 24.4% 的中赤字 2/2／市場ミラーとの差 15R：実績 43.8% − ミラー 49.7% = Δ -5.8pt（95%区間 -62.9〜53.5、最高1R除き -30.1pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）15R：PARTIAL 15R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 15R、NO_PRE_RACE_ODDS_TRIFECTA 15R）
- PAPER 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 6／予算で削除 0／予想で除外 16／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 45}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 11／予算で削除 3／予想で除外 16／未生成・券種なし 15／役割馬の行き先 {'BUDGET_COMPRESSED': 49, 'PURCHASED': 111}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 9R、2着が P2 役割 1R）：STATIC 1/6（平均4.17位）／STYLE_COND 1/6（平均4.33位） 救済0・喪失0／MARKET_COND 2/6（平均3.17位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 6R、2着が P2 役割 7R）：STATIC 8/9（平均3.56位）／STYLE_COND 8/9（平均3.67位） 救済0・喪失0／MARKET_COND 9/9（平均3.56位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 20,910 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,460 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 15 | 62,910 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
