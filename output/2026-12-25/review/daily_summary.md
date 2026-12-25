# 地方版 2026-12-25 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 46／PAPER PFS 56.7%／正式推薦 PFS 64.0%
- 第一失敗：{'PREDICTION_ROLE_W': 25, 'CAPITAL_EFFICIENCY': 13, 'NONE': 3, 'PREDICTION_ROLE_P2': 4, 'TICKET_SELECTION': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 12 | 182.2 | 48.7 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| NGY | 12 | 10.4 | 8.2 | {'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| OHI | 10 | 21.8 | 217.9 | {'PREDICTION_ROLE_W': 5, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| URW | 12 | 18.9 | 6.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 4, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 56.7%／正式推薦 64.0%／実購入なし
5. Learning：RESULT署名検証 46／学習状態保存 46／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 46 | 37.0% | 56.5% | 37.0% | 17.4% | 15.2% | 10.9% | 17.4% | 1.48 |
| 正式推薦 | 46 | 30.4% | 45.7% | 45.7% | 76.1% | 100.0% | 45.7% | 21.7% | 1.28 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.0%（無作為10.0%、差+26.9）／P2 平均1.0頭 的中17.4%（無作為10.0%、差+7.4）／P3 平均1.0頭 的中15.2%（無作為10.0%、差+5.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中45.7%（無作為30.0%、差+15.6）／P2 平均6.0頭 的中76.1%（無作為60.1%、差+16.0）／P3 平均10.3頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.02/40（選択性補正込み）・能力順位 13.33/20（46R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.02/40（選択性補正込み）・能力順位 12.63/20（46R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（9.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 1R／的中 14R のうち的中赤字 8R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 118.7%（同じ46Rの実績 56.4%）／券種別 EXACTA 22点 PFS 23.2%／TRIFECTA 48点 PFS 10.4%／TRIO 236点 PFS 68.0%（返還 100円・1R、返還後の有効投資 23,500円で PFS 68.3%）／WIDE 76点 PFS 58.0%（返還 100円・1R、返還後の有効投資 7,500円で PFS 58.8%）／WIN 2点 PFS 95.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 119.5% 的中赤字 1/3／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 28R PFS 42.5% 的中赤字 7/11／市場ミラーとの差 46R：実績 56.4% − ミラー 64.2% = Δ -7.8pt（95%区間 -61.8〜62.6、最高1R除き -32.5pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）46R：PARTIAL 44R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 8R、NO_PRE_RACE_ODDS_TRIFECTA 6R、NO_PRE_RACE_ODDS_TRIO 46R、NO_PRE_RACE_ODDS_WIDE 38R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 20,100円（14.6%）／保護層の資金比率 0.0（46R）／組だけ的中（三連単は外れ）9R・着順まで的中 3R／的中 18R のうち的中赤字 15R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 136.4%（同じ46Rの実績 64.0%）／券種別 EXACTA 554点 PFS 111.1%／TRIFECTA 622点 PFS 5.8%／TRIO 204点 PFS 113.7%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 20.7% 的中赤字 3/4／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 28R PFS 95.6% 的中赤字 12/14／市場ミラーとの差 46R：実績 64.0% − ミラー 36.1% = Δ 27.9pt（95%区間 -37.6〜132.7、最高1R除き -15.9pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）46R：PARTIAL 28R・UNKNOWN 18R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 46R、NO_PRE_RACE_ODDS_TRIFECTA 46R、NO_PRE_RACE_ODDS_TRIO 22R）
- PAPER 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 11／予算で削除 0／予想で除外 49／未生成・券種なし 78／役割馬の行き先 {'PURCHASED': 138}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 25／予算で削除 18／予想で除外 58／未生成・券種なし 37／役割馬の行き先 {'BUDGET_COMPRESSED': 196, 'PURCHASED': 278}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 29R、2着が P2 役割 4R）：STATIC 4/17（平均4.18位）／STYLE_COND 4/17（平均4.06位） 救済0・喪失0／MARKET_COND 4/17（平均3.35位） 救済4・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 25R、2着が P2 役割 17R）：STATIC 18/21（平均3.71位）／STYLE_COND 18/21（平均3.71位） 救済0・喪失0／MARKET_COND 17/21（平均3.43位） 救済1・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 25 | 71,450 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 15 | 29,710 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 12,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 3 | 5,420 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 46 | 113,710 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 0 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
