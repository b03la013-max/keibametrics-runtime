# 地方版 2026-12-19 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 10／PAPER PFS 36.0%／正式推薦 PFS 28.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 5 | 27.9 | 23.1 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 1} |
| SAG | 5 | 44.3 | 33.2 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 23R／PAPER発走前送信 14／正式試行 14・発走前送信 14（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 14／Signed FINAL 14／KRS5000 14／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 36.0%／正式推薦 28.0%／実購入なし
5. Learning：RESULT署名検証 11／学習状態保存 11／前Raceの学習状態を結合した正式Race 14（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 10 | 50.0% | 70.0% | 50.0% | 10.0% | 10.0% | 30.0% | 20.0% | 1.3 |
| 正式推薦 | 10 | 30.0% | 70.0% | 70.0% | 80.0% | 100.0% | 70.0% | 20.0% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為9.7%、差+40.3）／P2 平均1.0頭 的中10.0%（無作為9.7%、差+0.3）／P3 平均1.0頭 的中10.0%（無作為9.7%、差+0.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中70.0%（無作為29.0%、差+41.0）／P2 平均6.0頭 的中80.0%（無作為58.1%、差+21.9）／P3 平均10.4頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.4/40（選択性補正込み）・能力順位 13.29/20（10R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.02/40（選択性補正込み）・能力順位 13.41/20（10R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 7.5倍／同じ点数を無作為に選んだ場合の期待PFS 37.5%（同じ10Rの実績 36.0%）／券種別 EXACTA 10点 PFS 0.0%／TRIO 50点 PFS 34.8%／WIDE 10点 PFS 49.0%／WIN 5点 PFS 94.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 54.7% 的中赤字 2/4／SOLID 4R PFS 8.0% 的中赤字 1/1／市場ミラーとの差 10R：実績 36.0% − ミラー 28.8% = Δ 7.2pt（95%区間 -32.6〜59.5、最高1R除き -12.6pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）10R：PARTIAL 10R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIO 10R、NO_PRE_RACE_ODDS_WIDE 5R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（10R）／組だけ的中（三連単は外れ）2R・着順まで的中 2R／的中 6R のうち的中赤字 6R／損益分岐の倍率 平均 58.3倍／同じ点数を無作為に選んだ場合の期待PFS 19.8%（同じ10Rの実績 27.2%）／券種別 EXACTA 150点 PFS 43.3%（返還 300円・1R、返還後の有効投資 14,700円で PFS 44.2%）／TRIFECTA 450点 PFS 21.8%（返還 1,400円・1R、返還後の有効投資 43,600円で PFS 22.5%）／荒れ度（発走前・1番人気オッズ）MID 6R PFS 34.7% 的中赤字 5/5／SOLID 4R PFS 17.2% 的中赤字 1/1／市場ミラーとの差 10R：実績 27.2% − ミラー 64.2% = Δ -37.0pt（95%区間 -92.7〜2.6、最高1R除き -41.1pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）10R：PARTIAL 10R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 10R、NO_PRE_RACE_ODDS_TRIFECTA 10R）
- PAPER 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 2／予算で削除 0／予想で除外 13／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 30}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 7／予算で削除 3／予想で除外 10／未生成・券種なし 10／役割馬の行き先 {'BUDGET_COMPRESSED': 31, 'PURCHASED': 73}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 5R、2着が P2 役割 0R）：STATIC 0/5（平均4.8位）／STYLE_COND 0/5（平均5.0位） 救済0・喪失0／MARKET_COND 1/5（平均3.6位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 3R、2着が P2 役割 5R）：STATIC 6/7（平均3.86位）／STYLE_COND 6/7（平均3.71位） 救済0・喪失0／MARKET_COND 7/7（平均3.57位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 6 | 17,970 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,460 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 10 | 41,970 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
