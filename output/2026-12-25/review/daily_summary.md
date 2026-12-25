# 地方版 2026-12-25 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 43／PAPER PFS 59.5%／正式推薦 PFS 67.7%
- 第一失敗：{'PREDICTION_ROLE_W': 23, 'CAPITAL_EFFICIENCY': 12, 'NONE': 3, 'PREDICTION_ROLE_P2': 4, 'TICKET_SELECTION': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 12 | 182.2 | 48.7 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| NGY | 12 | 10.4 | 8.2 | {'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| OHI | 7 | 27.5 | 306.5 | {'PREDICTION_ROLE_W': 3, 'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |
| URW | 12 | 18.9 | 6.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 4, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 45／正式試行 45・発走前送信 45（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 45／Signed FINAL 45／KRS5000 45／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 59.5%／正式推薦 67.7%／実購入なし
5. Learning：RESULT署名検証 44／学習状態保存 44／前Raceの学習状態を結合した正式Race 45（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 43 | 39.5% | 58.1% | 39.5% | 18.6% | 16.3% | 11.6% | 18.6% | 1.53 |
| 正式推薦 | 43 | 32.6% | 46.5% | 46.5% | 76.7% | 100.0% | 46.5% | 23.3% | 1.33 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中39.5%（無作為10.2%、差+29.4）／P2 平均1.0頭 的中18.6%（無作為10.2%、差+8.4）／P3 平均1.0頭 的中16.3%（無作為10.2%、差+6.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中46.5%（無作為30.6%、差+16.0）／P2 平均6.0頭 的中76.7%（無作為61.1%、差+15.6）／P3 平均10.09頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.67/40（選択性補正込み）・能力順位 13.6/20（43R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.27/40（選択性補正込み）・能力順位 12.82/20（43R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（10.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 1R／的中 13R のうち的中赤字 7R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 43.9%（同じ43Rの実績 59.5%）／券種別 EXACTA 22点 PFS 23.2%／TRIFECTA 48点 PFS 10.4%／TRIO 219点 PFS 73.3%／WIDE 70点 PFS 60.6%／WIN 2点 PFS 95.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 119.5% 的中赤字 1/3／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 25R PFS 45.6% 的中赤字 6/10／市場ミラーとの差 43R：実績 59.5% − ミラー 60.3% = Δ -0.8pt（95%区間 -57.7〜68.5、最高1R除き -27.0pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）43R：PARTIAL 41R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 8R、NO_PRE_RACE_ODDS_TRIFECTA 6R、NO_PRE_RACE_ODDS_TRIO 43R、NO_PRE_RACE_ODDS_WIDE 35R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 16,900円（13.1%）／保護層の資金比率 0.0（43R）／組だけ的中（三連単は外れ）9R・着順まで的中 3R／的中 17R のうち的中赤字 14R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 61.3%（同じ43Rの実績 67.7%）／券種別 EXACTA 516点 PFS 117.3%／TRIFECTA 588点 PFS 6.1%／TRIO 186点 PFS 124.7%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 20.7% 的中赤字 3/4／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 25R PFS 105.7% 的中赤字 11/13／市場ミラーとの差 43R：実績 67.7% − ミラー 30.2% = Δ 37.4pt（95%区間 -30.1〜146.4、最高1R除き -9.2pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）43R：PARTIAL 27R・UNKNOWN 16R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 43R、NO_PRE_RACE_ODDS_TRIFECTA 43R、NO_PRE_RACE_ODDS_TRIO 19R）
- PAPER 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 11／予算で削除 0／予想で除外 46／未生成・券種なし 72／役割馬の行き先 {'PURCHASED': 129}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 24／予算で削除 17／予想で除外 54／未生成・券種なし 34／役割馬の行き先 {'BUDGET_COMPRESSED': 174, 'PURCHASED': 260}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 26R、2着が P2 役割 4R）：STATIC 4/17（平均4.18位）／STYLE_COND 4/17（平均4.06位） 救済0・喪失0／MARKET_COND 4/17（平均3.35位） 救済4・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 23R、2着が P2 役割 16R）：STATIC 17/20（平均3.85位）／STYLE_COND 17/20（平均3.85位） 救済0・喪失0／MARKET_COND 16/20（平均3.55位） 救済1・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 23 | 65,450 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 14 | 27,730 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 12,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 3 | 5,420 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 43 | 105,730 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 0 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
