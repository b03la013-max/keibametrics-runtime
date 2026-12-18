# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 62.2%／正式推薦 PFS 43.5%
- 第一失敗：{'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 13, 'NONE': 2, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 6 | 71.9 | 16.8 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3} |
| KSM | 12 | 62.2 | 64.2 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 56.6 | 36.0 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 62.2%／正式推薦 43.5%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 33.3% | 60.0% | 33.3% | 20.0% | 16.7% | 16.7% | 26.7% | 1.63 |
| 正式推薦 | 30 | 26.7% | 53.3% | 53.3% | 80.0% | 100.0% | 53.3% | 36.7% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為11.7%、差+21.7）／P2 平均1.0頭 的中20.0%（無作為11.7%、差+8.3）／P3 平均1.0頭 的中16.7%（無作為11.7%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中53.3%（無作為35.0%、差+18.4）／P2 平均5.97頭 的中80.0%（無作為69.3%、差+10.7）／P3 平均8.93頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.53/40（選択性補正込み）・能力順位 13.41/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.98/40（選択性補正込み）・能力順位 13.01/20（30R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（13.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 2R／的中 12R のうち的中赤字 8R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 39.7%（同じ30Rの実績 62.2%）／券種別 EXACTA 20点 PFS 46.5%／TRIFECTA 48点 PFS 29.8%／TRIO 154点 PFS 87.1%／WIDE 45点 PFS 20.2%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 56.7% 的中赤字 0/1／OPEN 2R PFS 210.6% 的中赤字 0/1／SOLID 12R PFS 49.0% 的中赤字 4/5／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 23R：実績 64.3% − ミラー 80.0% = Δ -15.7pt（95%区間 -68.7〜53.0、最高1R除き -16.3pt）／市場ミラー対象外 7/30R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）30R：PARTIAL 29R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 6R、NO_PRE_RACE_ODDS_TRIO 30R、NO_PRE_RACE_ODDS_WIDE 23R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（30R）／組だけ的中（三連単は外れ）7R・着順まで的中 11R／的中 15R のうち的中赤字 13R／損益分岐の倍率 平均 59.6倍／同じ点数を無作為に選んだ場合の期待PFS 44.1%（同じ30Rの実績 43.5%）／券種別 EXACTA 447点 PFS 44.1%／TRIFECTA 1341点 PFS 43.3%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 32.9% 的中赤字 2/3／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 12R PFS 79.5% 的中赤字 8/9／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 23R：実績 54.4% − ミラー 119.4% = Δ -65.0pt（95%区間 -174.9〜-0.6、最高1R除き -68.0pt）／市場ミラー対象外 7/30R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）30R：PARTIAL 30R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 30R、NO_PRE_RACE_ODDS_TRIFECTA 30R）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 12／予算で削除 0／予想で除外 31／未生成・券種なし 47／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 26／予算で削除 4／予想で除外 30／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 222, 'BUDGET_COMPRESSED': 46}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 20R、2着が P2 役割 2R）：STATIC 2/10（平均3.1位）／STYLE_COND 1/10（平均3.3位） 救済0・喪失1／MARKET_COND 2/7（平均2.43位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 14R、2着が P2 役割 15R）：STATIC 15/16（平均2.75位）／STYLE_COND 15/16（平均2.94位） 救済0・喪失0／MARKET_COND 12/13（平均2.77位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 14 | 82,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 13 | 51,710 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 140,510 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 15,800 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
