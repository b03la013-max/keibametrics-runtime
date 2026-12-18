# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 25／PAPER PFS 75.8%／正式推薦 PFS 39.5%
- 第一失敗：{'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 11, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 3 | 176.4 | 5.6 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |
| KSM | 11 | 67.2 | 70.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| SON | 11 | 61.3 | 17.7 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 4} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 75.8%／正式推薦 39.5%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 36.0% | 60.0% | 36.0% | 20.0% | 20.0% | 16.0% | 32.0% | 1.76 |
| 正式推薦 | 25 | 20.0% | 48.0% | 48.0% | 84.0% | 100.0% | 48.0% | 32.0% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.0%（無作為12.1%、差+23.9）／P2 平均1.0頭 的中20.0%（無作為12.1%、差+7.9）／P3 平均1.0頭 的中20.0%（無作為12.1%、差+7.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中48.0%（無作為36.2%、差+11.8）／P2 平均5.96頭 的中84.0%（無作為71.5%、差+12.5）／P3 平均8.64頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.52/40（選択性補正込み）・能力順位 13.52/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.22/40（選択性補正込み）・能力順位 12.82/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（13.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 2R／的中 12R のうち的中赤字 8R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 28.5%（同じ25Rの実績 75.8%）／券種別 EXACTA 17点 PFS 54.7%／TRIFECTA 40点 PFS 35.8%／TRIO 125点 PFS 107.3%／WIDE 37点 PFS 24.6%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 74.8% 的中赤字 0/1／OPEN 1R PFS 481.4% 的中赤字 0/1／SOLID 10R PFS 60.6% 的中赤字 4/5／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 18R：実績 84.4% − ミラー 98.2% = Δ -13.8pt（95%区間 -85.3〜82.9、最高1R除き -14.5pt）／市場ミラー対象外 7/25R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）25R：PARTIAL 24R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 5R、NO_PRE_RACE_ODDS_TRIO 25R、NO_PRE_RACE_ODDS_WIDE 19R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）7R・着順まで的中 8R／的中 12R のうち的中赤字 11R／損益分岐の倍率 平均 59.5倍／同じ点数を無作為に選んだ場合の期待PFS 40.1%（同じ25Rの実績 39.5%）／券種別 EXACTA 372点 PFS 41.9%／TRIFECTA 1116点 PFS 38.6%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 2.0% 的中赤字 1/1／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 92.0% 的中赤字 7/8／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 18R：実績 51.9% − ミラー 133.4% = Δ -81.5pt（95%区間 -225.5〜-0.0、最高1R除き -86.3pt）／市場ミラー対象外 7/25R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）25R：PARTIAL 25R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 25R、NO_PRE_RACE_ODDS_TRIFECTA 25R）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 12／予算で削除 0／予想で除外 24／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 20／予算で削除 4／予想で除外 26／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 185, 'BUDGET_COMPRESSED': 31}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 16R、2着が P2 役割 2R）：STATIC 2/9（平均2.89位）／STYLE_COND 1/9（平均3.11位） 救済0・喪失1／MARKET_COND 2/6（平均2.17位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 13R、2着が P2 役割 12R）：STATIC 12/12（平均2.17位）／STYLE_COND 12/12（平均2.33位） 救済0・喪失0／MARKET_COND 9/9（平均2.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 13 | 76,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 11 | 44,750 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 121,550 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 15,800 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
