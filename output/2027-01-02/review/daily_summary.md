# 地方版 2027-01-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 35／PAPER PFS 26.5%／正式推薦 PFS 84.5%
- 第一失敗：{'CAPITAL_EFFICIENCY': 15, 'NONE': 5, 'PREDICTION_ROLE_W': 13, 'TICKET_SELECTION': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：4R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 12 | 37.9 | 179.3 | {'CAPITAL_EFFICIENCY': 2, 'NONE': 4, 'PREDICTION_ROLE_W': 6} |
| NGY | 11 | 20.5 | 47.0 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 5, 'TICKET_SELECTION': 2, 'NONE': 1} |
| SON | 12 | 19.9 | 24.2 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 26.5%／正式推薦 84.5%／実購入なし
5. Learning：RESULT署名検証 35／学習状態保存 35／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 35 | 25.7% | 57.1% | 25.7% | 17.1% | 25.7% | 0.0% | 20.0% | 1.51 |
| 正式推薦 | 35 | 28.6% | 62.9% | 62.9% | 88.6% | 100.0% | 82.9% | 28.6% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中25.7%（無作為8.7%、差+17.0）／P2 平均1.0頭 的中17.1%（無作為8.7%、差+8.5）／P3 平均1.0頭 的中25.7%（無作為8.7%、差+17.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.9%（無作為26.0%、差+36.8）／P2 平均6.0頭 的中88.6%（無作為52.1%、差+36.5）／P3 平均11.69頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.89/40（選択性補正込み）・能力順位 14.17/20（35R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.32/40（選択性補正込み）・能力順位 14.75/20（35R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 7R のうち的中赤字 1R／損益分岐の倍率 平均 7.7倍／同じ点数を無作為に選んだ場合の期待PFS 41.4%（同じ35Rの実績 26.5%）／券種別 EXACTA 7点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 187点 PFS 29.3%／WIDE 64点 PFS 25.5%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 23R PFS 30.1% 的中赤字 0/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 20.5% 的中赤字 0/2／UNKNOWN 1R PFS 35.7% 的中赤字 1/1／市場ミラーとの差 34R：実績 26.3% − ミラー 15.3% = Δ 11.0pt（95%区間 -7.9〜32.6、最高1R除き 5.2pt）／市場ミラー対象外 1/35R（2027-01-02:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）35R：COMPUTED 1R・PARTIAL 34R、Q_min 平均 0.0・回収割れの決着を含む 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 20R、NO_PRE_RACE_ODDS_WIDE 32R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（35R）／組だけ的中（三連単は外れ）6R・着順まで的中 10R／的中 24R のうち的中赤字 19R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 40.0%（同じ35Rの実績 84.5%）／券種別 EXACTA 657点 PFS 155.1%／TRIFECTA 1443点 PFS 52.4%／荒れ度（発走前・1番人気オッズ）MID 23R PFS 110.2% 的中赤字 11/15／OPEN 1R PFS 22.7% 的中赤字 1/1／SOLID 10R PFS 39.3% 的中赤字 6/7／UNKNOWN 1R PFS 9.8% 的中赤字 1/1／市場ミラーとの差 34R：実績 86.7% − ミラー 36.3% = Δ 50.4pt（95%区間 -16.2〜135.4、最高1R除き 23.5pt）／市場ミラー対象外 1/35R（2027-01-02:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）35R：COMPUTED 12R・PARTIAL 16R・UNKNOWN 7R、Q_min 平均 0.008・回収割れの決着を含む 12R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 23R、NO_PRE_RACE_ODDS_TRIFECTA 15R）
- PAPER 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 7／予算で削除 0／予想で除外 32／未生成・券種なし 66／役割馬の行き先 {'PURCHASED': 105}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 34／予算で削除 17／予想で除外 21／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 285, 'BUDGET_COMPRESSED': 124}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 26R、2着が P2 役割 2R）：STATIC 2/9（平均3.11位）／STYLE_COND 2/9（平均3.33位） 救済0・喪失0／MARKET_COND 0/8（平均4.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 13R、2着が P2 役割 22R）：STATIC 22/22（平均2.14位）／STYLE_COND 22/22（平均2.41位） 救済0・喪失0／MARKET_COND 19/21（平均3.29位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 19 | 70,990 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 68,580 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 35 | 136,990 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
