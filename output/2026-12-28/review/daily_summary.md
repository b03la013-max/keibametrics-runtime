# 地方版 2026-12-28 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 43.2%／正式推薦 PFS 49.1%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 7, 'NONE': 3, 'PREDICTION_ROLE_P2': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 20.9 | 41.8 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 2} |
| OHI | 9 | 74.7 | 58.7 | {'NONE': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 22R／PAPER発走前送信 22／正式試行 22・発走前送信 22（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 43.2%／正式推薦 49.1%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 42.9% | 61.9% | 42.9% | 14.3% | 42.9% | 19.0% | 23.8% | 1.62 |
| 正式推薦 | 21 | 33.3% | 57.1% | 57.1% | 81.0% | 100.0% | 66.7% | 47.6% | 1.71 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.9%（無作為10.8%、差+32.1）／P2 平均1.0頭 的中14.3%（無作為10.8%、差+3.5）／P3 平均1.0頭 的中42.9%（無作為10.8%、差+32.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.1%（無作為32.4%、差+24.8）／P2 平均6.0頭 的中81.0%（無作為64.8%、差+16.2）／P3 平均9.76頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.33/40（選択性補正込み）・能力順位 13.56/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.95/40（選択性補正込み）・能力順位 13.22/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（10.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 7R のうち的中赤字 2R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 49.3%（同じ21Rの実績 43.2%）／券種別 EXACTA 13点 PFS 37.7%／TRIFECTA 24点 PFS 0.0%／TRIO 105点 PFS 57.2%／WIDE 32点 PFS 24.1%／WIN 2点 PFS 165.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 14.7% 的中赤字 0/1／SOLID 11R PFS 63.4% 的中赤字 2/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 45.0% − ミラー 79.6% = Δ -34.6pt（95%区間 -95.0〜30.9、最高1R除き -57.6pt）／市場ミラー対象外 1/21R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）21R：PARTIAL 21R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 17R、NO_PRE_RACE_ODDS_WIDE 16R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 20,500円（16.3%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）0R・着順まで的中 10R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 43.7%（同じ21Rの実績 49.1%）／券種別 EXACTA 327点 PFS 38.4%／TRIFECTA 879点 PFS 53.6%／TRIO 54点 PFS 39.1%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 28.8% 的中赤字 3/4／SOLID 11R PFS 70.2% 的中赤字 4/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 51.5% − ミラー 54.0% = Δ -2.5pt（95%区間 -40.0〜42.3、最高1R除き -19.7pt）／市場ミラー対象外 1/21R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）21R：COMPUTED 2R・PARTIAL 13R・UNKNOWN 6R、Q_min 平均 0.03・回収割れの決着を含む 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 19R、NO_PRE_RACE_ODDS_TRIFECTA 17R、NO_PRE_RACE_ODDS_TRIO 8R）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 6／予算で削除 0／予想で除外 23／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 24／予算で削除 1／予想で除外 20／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 155, 'BUDGET_COMPRESSED': 50}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 12R、2着が P2 役割 3R）：STATIC 3/9（平均3.0位）／STYLE_COND 3/9（平均3.22位） 救済0・喪失0／MARKET_COND 2/9（平均2.89位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 9R、2着が P2 役割 10R）：STATIC 11/12（平均3.0位）／STYLE_COND 11/12（平均3.0位） 救済0・喪失0／MARKET_COND 12/12（平均2.83位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 23,450 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 83,450 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
