# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 68.2%／正式推薦 PFS 44.4%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 9, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 2 | 10.0 | 8.3 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| KSM | 10 | 71.6 | 77.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 3, 'NONE': 1} |
| SON | 9 | 75.5 | 15.6 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 28／正式試行 28・発走前送信 28（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 28／Signed FINAL 28／KRS5000 28／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 68.2%／正式推薦 44.4%／実購入なし
5. Learning：RESULT署名検証 22／学習状態保存 22／前Raceの学習状態を結合した正式Race 28（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 38.1% | 61.9% | 38.1% | 19.0% | 23.8% | 14.3% | 33.3% | 1.81 |
| 正式推薦 | 21 | 19.0% | 47.6% | 47.6% | 85.7% | 100.0% | 47.6% | 33.3% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.1%（無作為12.4%、差+25.7）／P2 平均1.0頭 的中19.0%（無作為12.4%、差+6.6）／P3 平均1.0頭 的中23.8%（無作為12.4%、差+11.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中47.6%（無作為37.3%、差+10.3）／P2 平均5.95頭 的中85.7%（無作為73.6%、差+12.1）／P3 平均8.33頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.29/40（選択性補正込み）・能力順位 13.59/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.67/40（選択性補正込み）・能力順位 12.76/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（13.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 2R／的中 10R のうち的中赤字 7R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 27.8%（同じ21Rの実績 68.2%）／券種別 EXACTA 12点 PFS 33.3%／TRIFECTA 32点 PFS 44.7%／TRIO 105点 PFS 92.1%／WIDE 33点 PFS 27.6%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 481.4% 的中赤字 0/1／SOLID 9R PFS 66.0% 的中赤字 3/4／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 14R：実績 75.2% − ミラー 94.5% = Δ -19.3pt（95%区間 -84.7〜59.8、最高1R除き -20.6pt）／市場ミラー対象外 7/21R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）21R：PARTIAL 20R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 4R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 21R、NO_PRE_RACE_ODDS_WIDE 17R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）7R・着順まで的中 7R／的中 10R のうち的中赤字 9R／損益分岐の倍率 平均 59.4倍／同じ点数を無作為に選んだ場合の期待PFS 39.8%（同じ21Rの実績 44.4%）／券種別 EXACTA 312点 PFS 45.6%／TRIFECTA 936点 PFS 44.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 9R PFS 97.7% 的中赤字 6/7／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 14R：実績 62.8% − ミラー 76.4% = Δ -13.6pt（95%区間 -51.3〜16.2、最高1R除き -14.6pt）／市場ミラー対象外 7/21R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）21R：PARTIAL 21R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 21R、NO_PRE_RACE_ODDS_TRIFECTA 21R）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 10／予算で削除 0／予想で除外 19／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 17／予算で削除 3／予想で除外 22／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 154, 'BUDGET_COMPRESSED': 21}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 13R、2着が P2 役割 2R）：STATIC 2/8（平均3.0位）／STYLE_COND 1/8（平均3.25位） 救済0・喪失1／MARKET_COND 2/5（平均2.2位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 11R、2着が P2 役割 10R）：STATIC 10/10（平均2.1位）／STYLE_COND 10/10（平均2.3位） 救済0・喪失0／MARKET_COND 7/7（平均2.14位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 64,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 36,010 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 100,810 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 15,800 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
