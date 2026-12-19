# 地方版 2026-12-19 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 72.3%／正式推薦 PFS 56.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 6 | 23.6 | 75.0 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 1, 'NONE': 1} |
| SAG | 6 | 113.8 | 36.3 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 23R／PAPER発走前送信 16／正式試行 16・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 16／Signed FINAL 16／KRS5000 16／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 72.3%／正式推薦 56.1%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 16（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 50.0% | 75.0% | 50.0% | 16.7% | 8.3% | 33.3% | 25.0% | 1.42 |
| 正式推薦 | 12 | 33.3% | 75.0% | 75.0% | 83.3% | 100.0% | 75.0% | 33.3% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為9.7%、差+40.3）／P2 平均1.0頭 的中16.7%（無作為9.7%、差+7.0）／P3 平均1.0頭 的中8.3%（無作為9.7%、差-1.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中75.0%（無作為29.0%、差+46.0）／P2 平均6.0頭 的中83.3%（無作為57.9%、差+25.4）／P3 平均10.42頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.33/40（選択性補正込み）・能力順位 13.63/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.95/40（選択性補正込み）・能力順位 13.92/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（6.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 1R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 30.7%（同じ12Rの実績 72.3%）／券種別 EXACTA 13点 PFS 14.6%／TRIFECTA 8点 PFS 358.8%／TRIO 60点 PFS 51.2%／WIDE 12点 PFS 40.8%／WIN 5点 PFS 94.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 47.3% 的中赤字 2/4／SOLID 5R PFS 100.7% 的中赤字 1/2／市場ミラーとの差 12R：実績 72.3% − ミラー 24.0% = Δ 48.4pt（95%区間 -22.1〜123.4、最高1R除き 6.6pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）12R：PARTIAL 12R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 12R、NO_PRE_RACE_ODDS_WIDE 6R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）2R・着順まで的中 4R／的中 8R のうち的中赤字 7R／損益分岐の倍率 平均 58.6倍／同じ点数を無作為に選んだ場合の期待PFS 18.7%（同じ12Rの実績 54.8%）／券種別 EXACTA 180点 PFS 64.2%（返還 300円・1R、返還後の有効投資 17,700円で PFS 65.3%）／TRIFECTA 540点 PFS 51.7%（返還 1,400円・1R、返還後の有効投資 52,600円で PFS 53.1%）／荒れ度（発走前・1番人気オッズ）MID 7R PFS 77.5% 的中赤字 5/6／SOLID 5R PFS 24.4% 的中赤字 2/2／市場ミラーとの差 12R：実績 54.8% − ミラー 57.8% = Δ -3.0pt（95%区間 -72.6〜73.0、最高1R除き -33.6pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）12R：PARTIAL 12R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 12R、NO_PRE_RACE_ODDS_TRIFECTA 12R）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 5／予算で削除 0／予想で除外 14／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 11／予算で削除 3／予想で除外 10／未生成・券種なし 12／役割馬の行き先 {'BUDGET_COMPRESSED': 36, 'PURCHASED': 89}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 6R、2着が P2 役割 1R）：STATIC 1/6（平均4.17位）／STYLE_COND 1/6（平均4.33位） 救済0・喪失0／MARKET_COND 2/6（平均3.17位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 3R、2着が P2 役割 7R）：STATIC 8/9（平均3.56位）／STYLE_COND 8/9（平均3.67位） 救済0・喪失0／MARKET_COND 9/9（平均3.56位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 20,910 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,460 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 44,910 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
