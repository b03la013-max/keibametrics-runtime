# 地方版 2026-12-19 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 20／PAPER PFS 56.7%／正式推薦 PFS 40.3%
- 第一失敗：{'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 8, 'NONE': 1, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 10 | 38.6 | 52.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| SAG | 10 | 72.7 | 27.9 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 23R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 56.7%／正式推薦 40.3%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 20 | 30.0% | 60.0% | 30.0% | 15.0% | 15.0% | 20.0% | 25.0% | 1.5 |
| 正式推薦 | 20 | 25.0% | 60.0% | 60.0% | 85.0% | 100.0% | 60.0% | 30.0% | 1.55 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.0%（無作為9.7%、差+20.3）／P2 平均1.0頭 的中15.0%（無作為9.7%、差+5.3）／P3 平均1.0頭 的中15.0%（無作為9.7%、差+5.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為29.0%、差+31.0）／P2 平均6.0頭 的中85.0%（無作為58.1%、差+26.9）／P3 平均10.45頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.85/40（選択性補正込み）・能力順位 13.69/20（20R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.32/40（選択性補正込み）・能力順位 13.49/20（20R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 8R のうち的中赤字 4R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 35.3%（同じ20Rの実績 56.7%）／券種別 EXACTA 13点 PFS 14.6%／TRIFECTA 8点 PFS 358.8%／TRIO 102点 PFS 43.3%／WIDE 28点 PFS 32.1%／WIN 5点 PFS 94.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 44.0% 的中赤字 3/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 6R PFS 87.4% 的中赤字 1/2／市場ミラーとの差 20R：実績 56.7% − ミラー 26.7% = Δ 30.1pt（95%区間 -20.9〜87.4、最高1R除き 3.5pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）20R：PARTIAL 20R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 20R、NO_PRE_RACE_ODDS_WIDE 14R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（20R）／組だけ的中（三連単は外れ）4R・着順まで的中 6R／的中 10R のうち的中赤字 9R／損益分岐の倍率 平均 59.1倍／同じ点数を無作為に選んだ場合の期待PFS 40.3%（同じ20Rの実績 39.7%）／券種別 EXACTA 300点 PFS 46.1%（返還 300円・1R、返還後の有効投資 29,700円で PFS 46.6%）／TRIFECTA 900点 PFS 37.6%（返還 1,400円・1R、返還後の有効投資 88,600円で PFS 38.2%）／荒れ度（発走前・1番人気オッズ）MID 13R PFS 47.3% 的中赤字 6/7／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 6R PFS 31.3% 的中赤字 3/3／市場ミラーとの差 20R：実績 39.7% − ミラー 45.1% = Δ -5.4pt（95%区間 -47.7〜41.1、最高1R除き -23.3pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）20R：PARTIAL 20R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 20R、NO_PRE_RACE_ODDS_TRIFECTA 20R）
- PAPER 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 7／予算で削除 0／予想で除外 20／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 60}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 15／予算で削除 3／予想で除外 22／未生成・券種なし 20／役割馬の行き先 {'BUDGET_COMPRESSED': 59, 'PURCHASED': 150}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 14R、2着が P2 役割 1R）：STATIC 1/6（平均4.17位）／STYLE_COND 1/6（平均4.33位） 救済0・喪失0／MARKET_COND 2/6（平均3.17位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 8R、2着が P2 役割 9R）：STATIC 10/12（平均3.75位）／STYLE_COND 10/12（平均3.83位） 救済0・喪失0／MARKET_COND 12/12（平均3.33位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 24,720 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 48,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 12,460 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 20 | 84,720 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
