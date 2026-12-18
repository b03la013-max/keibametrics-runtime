# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 23／PAPER PFS 63.1%／正式推薦 PFS 42.3%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 10, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 2 | 10.0 | 8.3 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| KSM | 11 | 67.2 | 70.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| SON | 10 | 66.8 | 18.1 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 63.1%／正式推薦 42.3%／実購入なし
5. Learning：RESULT署名検証 23／学習状態保存 23／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 23 | 39.1% | 60.9% | 39.1% | 21.7% | 21.7% | 17.4% | 30.4% | 1.78 |
| 正式推薦 | 23 | 21.7% | 47.8% | 47.8% | 87.0% | 100.0% | 47.8% | 34.8% | 1.65 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中39.1%（無作為12.3%、差+26.9）／P2 平均1.0頭 的中21.7%（無作為12.3%、差+9.5）／P3 平均1.0頭 的中21.7%（無作為12.3%、差+9.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中47.8%（無作為36.8%、差+11.1）／P2 平均5.96頭 的中87.0%（無作為72.7%、差+14.3）／P3 平均8.48頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.35/40（選択性補正込み）・能力順位 13.67/20（23R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.03/40（選択性補正込み）・能力順位 12.8/20（23R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（14.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 2R／的中 11R のうち的中赤字 8R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 25.7%（同じ23Rの実績 63.1%）／券種別 EXACTA 15点 PFS 62.0%／TRIFECTA 40点 PFS 35.8%／TRIO 115点 PFS 84.1%／WIDE 35点 PFS 26.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 481.4% 的中赤字 0/1／SOLID 10R PFS 60.6% 的中赤字 4/5／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 16R：実績 66.5% − ミラー 107.6% = Δ -41.0pt（95%区間 -100.7〜37.0、最高1R除き -43.2pt）／市場ミラー対象外 7/23R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）23R：PARTIAL 22R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 5R、NO_PRE_RACE_ODDS_TRIO 23R、NO_PRE_RACE_ODDS_WIDE 18R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（23R）／組だけ的中（三連単は外れ）7R・着順まで的中 8R／的中 11R のうち的中赤字 10R／損益分岐の倍率 平均 59.5倍／同じ点数を無作為に選んだ場合の期待PFS 36.7%（同じ23Rの実績 42.3%）／券種別 EXACTA 342点 PFS 43.2%／TRIFECTA 1026点 PFS 42.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 92.0% 的中赤字 7/8／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 16R：実績 57.5% − ミラー 72.2% = Δ -14.8pt（95%区間 -46.3〜12.5、最高1R除き -15.7pt）／市場ミラー対象外 7/23R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）23R：PARTIAL 23R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 23R、NO_PRE_RACE_ODDS_TRIFECTA 23R）
- PAPER 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 11／予算で削除 0／予想で除外 22／未生成・券種なし 36／役割馬の行き先 {'PURCHASED': 69}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 19／予算で削除 3／予想で除外 24／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 170, 'BUDGET_COMPRESSED': 25}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 14R、2着が P2 役割 2R）：STATIC 2/9（平均2.89位）／STYLE_COND 1/9（平均3.11位） 救済0・喪失1／MARKET_COND 2/6（平均2.17位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 12R、2着が P2 役割 11R）：STATIC 11/11（平均2.0位）／STYLE_COND 11/11（平均2.18位） 救済0・喪失0／MARKET_COND 8/8（平均2.12位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 12 | 70,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 39,590 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 23 | 110,390 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 15,800 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
