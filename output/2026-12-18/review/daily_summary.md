# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 35／PAPER PFS 66.2%／正式推薦 PFS 37.2%
- 第一失敗：{'PREDICTION_ROLE_W': 18, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_P2': 2, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 11 | 81.5 | 9.2 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| KSM | 12 | 62.2 | 64.2 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 56.6 | 36.0 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 66.2%／正式推薦 37.2%／実購入なし
5. Learning：RESULT署名検証 35／学習状態保存 35／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 35 | 31.4% | 57.1% | 31.4% | 22.9% | 20.0% | 14.3% | 28.6% | 1.69 |
| 正式推薦 | 35 | 25.7% | 48.6% | 48.6% | 80.0% | 100.0% | 48.6% | 31.4% | 1.63 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.4%（無作為11.2%、差+20.2）／P2 平均1.0頭 的中22.9%（無作為11.2%、差+11.7）／P3 平均1.0頭 的中20.0%（無作為11.2%、差+8.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中48.6%（無作為33.5%、差+15.0）／P2 平均5.97頭 的中80.0%（無作為66.5%、差+13.5）／P3 平均9.4頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.09/40（選択性補正込み）・能力順位 13.76/20（35R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.18/40（選択性補正込み）・能力順位 13.3/20（35R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（11.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 2R／的中 14R のうち的中赤字 8R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 36.7%（同じ35Rの実績 66.2%）／券種別 EXACTA 20点 PFS 46.5%／TRIFECTA 48点 PFS 29.8%／TRIO 179点 PFS 91.2%／WIDE 55点 PFS 24.7%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 61.0% 的中赤字 0/2／OPEN 4R PFS 172.3% 的中赤字 0/2／SOLID 12R PFS 49.0% 的中赤字 4/5／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 28R：実績 69.0% − ミラー 79.2% = Δ -10.2pt（95%区間 -59.9〜48.1、最高1R除き -10.5pt）／市場ミラー対象外 7/35R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）35R：PARTIAL 34R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 6R、NO_PRE_RACE_ODDS_TRIO 35R、NO_PRE_RACE_ODDS_WIDE 28R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（35R）／組だけ的中（三連単は外れ）11R・着順まで的中 11R／的中 15R のうち的中赤字 13R／損益分岐の倍率 平均 59.7倍／同じ点数を無作為に選んだ場合の期待PFS 39.6%（同じ35Rの実績 37.2%）／券種別 EXACTA 522点 PFS 37.7%／TRIFECTA 1566点 PFS 37.1%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 24.7% 的中赤字 2/3／OPEN 4R PFS 0.0% 的中赤字 0/0／SOLID 12R PFS 79.5% 的中赤字 8/9／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 28R：実績 44.7% − ミラー 108.1% = Δ -63.4pt（95%区間 -158.9〜-7.4、最高1R除き -65.8pt）／市場ミラー対象外 7/35R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）35R：PARTIAL 35R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 35R、NO_PRE_RACE_ODDS_TRIFECTA 35R）
- PAPER 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 14／予算で削除 0／予想で除外 34／未生成・券種なし 57／役割馬の行き先 {'PURCHASED': 105}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 26／予算で削除 5／予想で除外 40／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 260, 'BUDGET_COMPRESSED': 69}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 24R、2着が P2 役割 2R）：STATIC 2/11（平均3.09位）／STYLE_COND 1/11（平均3.36位） 救済0・喪失1／MARKET_COND 2/8（平均2.62位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 18R、2着が P2 役割 15R）：STATIC 16/17（平均2.94位）／STYLE_COND 16/17（平均3.12位） 救済0・喪失0／MARKET_COND 13/14（平均2.71位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 18 | 106,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 13 | 51,710 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 35 | 170,510 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 15,800 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
