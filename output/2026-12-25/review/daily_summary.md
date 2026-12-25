# 地方版 2026-12-25 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 45／PAPER PFS 57.8%／正式推薦 PFS 65.4%
- 第一失敗：{'PREDICTION_ROLE_W': 24, 'CAPITAL_EFFICIENCY': 13, 'NONE': 3, 'PREDICTION_ROLE_P2': 4, 'TICKET_SELECTION': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 12 | 182.2 | 48.7 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| NGY | 12 | 10.4 | 8.2 | {'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| OHI | 9 | 24.2 | 242.1 | {'PREDICTION_ROLE_W': 4, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| URW | 12 | 18.9 | 6.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 4, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 46／正式試行 46・発走前送信 46（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 46／Signed FINAL 46／KRS5000 46／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 57.8%／正式推薦 65.4%／実購入なし
5. Learning：RESULT署名検証 45／学習状態保存 45／前Raceの学習状態を結合した正式Race 46（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 45 | 37.8% | 57.8% | 37.8% | 17.8% | 15.6% | 11.1% | 17.8% | 1.51 |
| 正式推薦 | 45 | 31.1% | 46.7% | 46.7% | 75.6% | 100.0% | 46.7% | 22.2% | 1.31 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.8%（無作為10.1%、差+27.7）／P2 平均1.0頭 的中17.8%（無作為10.1%、差+7.7）／P3 平均1.0頭 的中15.6%（無作為10.1%、差+5.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中46.7%（無作為30.2%、差+16.4）／P2 平均6.0頭 的中75.6%（無作為60.5%、差+15.1）／P3 平均10.22頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.33/40（選択性補正込み）・能力順位 13.42/20（45R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.13/40（選択性補正込み）・能力順位 12.67/20（45R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（9.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 1R／的中 14R のうち的中赤字 8R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 120.8%（同じ45Rの実績 57.5%）／券種別 EXACTA 22点 PFS 23.2%／TRIFECTA 48点 PFS 10.4%／TRIO 231点 PFS 69.5%（返還 100円・1R、返還後の有効投資 23,000円で PFS 69.8%）／WIDE 74点 PFS 59.6%（返還 100円・1R、返還後の有効投資 7,300円で PFS 60.4%）／WIN 2点 PFS 95.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 119.5% 的中赤字 1/3／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 27R PFS 43.7% 的中赤字 7/11／市場ミラーとの差 45R：実績 57.5% − ミラー 61.0% = Δ -3.6pt（95%区間 -54.5〜67.5、最高1R除き -28.7pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）45R：PARTIAL 43R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 8R、NO_PRE_RACE_ODDS_TRIFECTA 6R、NO_PRE_RACE_ODDS_TRIO 45R、NO_PRE_RACE_ODDS_WIDE 37R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 19,300円（14.3%）／保護層の資金比率 0.0（45R）／組だけ的中（三連単は外れ）9R・着順まで的中 3R／的中 18R のうち的中赤字 15R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 139.3%（同じ45Rの実績 65.4%）／券種別 EXACTA 540点 PFS 113.9%／TRIFECTA 612点 PFS 5.9%／TRIO 198点 PFS 117.2%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 20.7% 的中赤字 3/4／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 27R PFS 99.1% 的中赤字 12/14／市場ミラーとの差 45R：実績 65.4% − ミラー 34.8% = Δ 30.6pt（95%区間 -34.6〜133.1、最高1R除き -14.1pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）45R：PARTIAL 27R・UNKNOWN 18R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 45R、NO_PRE_RACE_ODDS_TRIFECTA 45R、NO_PRE_RACE_ODDS_TRIO 21R）
- PAPER 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 11／予算で削除 0／予想で除外 48／未生成・券種なし 76／役割馬の行き先 {'PURCHASED': 135}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 25／予算で削除 18／予想で除外 56／未生成・券種なし 36／役割馬の行き先 {'BUDGET_COMPRESSED': 188, 'PURCHASED': 272}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 28R、2着が P2 役割 4R）：STATIC 4/17（平均4.18位）／STYLE_COND 4/17（平均4.06位） 救済0・喪失0／MARKET_COND 4/17（平均3.35位） 救済4・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 24R、2着が P2 役割 17R）：STATIC 18/21（平均3.71位）／STYLE_COND 18/21（平均3.71位） 救済0・喪失0／MARKET_COND 17/21（平均3.43位） 救済1・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 24 | 68,450 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 15 | 29,710 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 12,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 3 | 5,420 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 45 | 110,710 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 0 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
