# 地方版 2026-12-19 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 23／PAPER PFS 77.6%／正式推薦 PFS 54.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 9, 'NONE': 2, 'PREDICTION_ROLE_P2': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 12 | 88.3 | 79.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5, 'NONE': 2} |
| SAG | 11 | 67.0 | 25.3 | {'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 23R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 77.6%／正式推薦 54.1%／実購入なし
5. Learning：RESULT署名検証 23／学習状態保存 23／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 23 | 30.4% | 60.9% | 30.4% | 13.0% | 17.4% | 17.4% | 26.1% | 1.48 |
| 正式推薦 | 23 | 21.7% | 60.9% | 60.9% | 82.6% | 100.0% | 60.9% | 30.4% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.4%（無作為9.6%、差+20.8）／P2 平均1.0頭 的中13.0%（無作為9.6%、差+3.4）／P3 平均1.0頭 的中17.4%（無作為9.6%、差+7.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.9%（無作為28.9%、差+32.0）／P2 平均6.0頭 的中82.6%（無作為57.8%、差+24.8）／P3 平均10.57頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.96/40（選択性補正込み）・能力順位 13.71/20（23R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.28/40（選択性補正込み）・能力順位 13.58/20（23R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 1R／的中 9R のうち的中赤字 4R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 37.1%（同じ23Rの実績 77.6%）／券種別 EXACTA 13点 PFS 14.6%／TRIFECTA 8点 PFS 358.8%／TRIO 119点 PFS 65.5%／WIDE 34点 PFS 75.6%／WIN 5点 PFS 94.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 37.7% 的中赤字 3/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 161.2% 的中赤字 1/3／市場ミラーとの差 23R：実績 77.6% − ミラー 29.6% = Δ 48.0pt（95%区間 -16.9〜123.3、最高1R除き 20.6pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）23R：PARTIAL 23R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 23R、NO_PRE_RACE_ODDS_WIDE 17R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（23R）／組だけ的中（三連単は外れ）4R・着順まで的中 7R／的中 11R のうち的中赤字 9R／損益分岐の倍率 平均 59.3倍／同じ点数を無作為に選んだ場合の期待PFS 40.0%（同じ23Rの実績 53.4%）／券種別 EXACTA 345点 PFS 43.8%（返還 300円・1R、返還後の有効投資 34,200円で PFS 44.2%）／TRIFECTA 1035点 PFS 56.7%（返還 1,400円・1R、返還後の有効投資 102,100円で PFS 57.4%）／荒れ度（発走前・1番人気オッズ）MID 15R PFS 41.0% 的中赤字 6/7／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 91.4% 的中赤字 3/4／市場ミラーとの差 23R：実績 53.4% − ミラー 45.2% = Δ 8.2pt（95%区間 -37.8〜63.3、最高1R除き -10.2pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）23R：PARTIAL 23R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 23R、NO_PRE_RACE_ODDS_TRIFECTA 23R）
- PAPER 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 8／予算で削除 0／予想で除外 22／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 69}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 17／予算で削除 3／予想で除外 26／未生成・券種なし 23／役割馬の行き先 {'BUDGET_COMPRESSED': 70, 'PURCHASED': 173}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 16R、2着が P2 役割 1R）：STATIC 1/7（平均4.29位）／STYLE_COND 1/7（平均4.43位） 救済0・喪失0／MARKET_COND 2/7（平均3.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 9R、2着が P2 役割 10R）：STATIC 11/14（平均3.86位）／STYLE_COND 11/14（平均4.0位） 救済0・喪失0／MARKET_COND 14/14（平均3.07位） 救済3・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 54,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 24,720 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 18,460 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 23 | 96,720 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
