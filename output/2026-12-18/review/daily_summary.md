# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 20／PAPER PFS 70.1%／正式推薦 PFS 45.8%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 8, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KSM | 10 | 71.6 | 77.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 3, 'NONE': 1} |
| SON | 9 | 75.5 | 15.6 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 25／正式試行 25・発走前送信 25（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 25／Signed FINAL 25／KRS5000 25／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 70.1%／正式推薦 45.8%／実購入なし
5. Learning：RESULT署名検証 20／学習状態保存 20／前Raceの学習状態を結合した正式Race 25（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 20 | 40.0% | 60.0% | 40.0% | 20.0% | 25.0% | 15.0% | 35.0% | 1.8 |
| 正式推薦 | 20 | 20.0% | 45.0% | 45.0% | 85.0% | 100.0% | 45.0% | 35.0% | 1.65 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為12.5%、差+27.5）／P2 平均1.0頭 的中20.0%（無作為12.5%、差+7.5）／P3 平均1.0頭 的中25.0%（無作為12.5%、差+12.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中45.0%（無作為37.6%、差+7.4）／P2 平均5.95頭 的中85.0%（無作為74.3%、差+10.7）／P3 平均8.25頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.4/40（選択性補正込み）・能力順位 13.54/20（20R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.35/40（選択性補正込み）・能力順位 12.64/20（20R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（13.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 2R／的中 9R のうち的中赤字 6R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 28.3%（同じ20Rの実績 70.1%）／券種別 EXACTA 12点 PFS 33.3%／TRIFECTA 32点 PFS 44.7%／TRIO 100点 PFS 96.7%／WIDE 31点 PFS 24.8%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 481.4% 的中赤字 0/1／SOLID 8R PFS 70.4% 的中赤字 2/3／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 13R：実績 78.7% − ミラー 100.6% = Δ -21.8pt（95%区間 -91.3〜67.0、最高1R除き -23.3pt）／市場ミラー対象外 7/20R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）20R：PARTIAL 19R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 4R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 20R、NO_PRE_RACE_ODDS_WIDE 16R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（20R）／組だけ的中（三連単は外れ）6R・着順まで的中 7R／的中 9R のうち的中赤字 8R／損益分岐の倍率 平均 59.4倍／同じ点数を無作為に選んだ場合の期待PFS 41.2%（同じ20Rの実績 45.8%）／券種別 EXACTA 297点 PFS 44.5%／TRIFECTA 891点 PFS 46.3%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 107.9% 的中赤字 5/6／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 13R：実績 66.4% − ミラー 81.0% = Δ -14.6pt（95%区間 -55.3〜18.4、最高1R除き -15.8pt）／市場ミラー対象外 7/20R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）20R：PARTIAL 20R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 20R、NO_PRE_RACE_ODDS_TRIFECTA 20R）
- PAPER 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 10／予算で削除 0／予想で除外 18／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 60}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 16／予算で削除 2／予想で除外 22／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 146, 'BUDGET_COMPRESSED': 19}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 12R、2着が P2 役割 2R）：STATIC 2/8（平均3.0位）／STYLE_COND 1/8（平均3.25位） 救済0・喪失1／MARKET_COND 2/5（平均2.2位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 11R、2着が P2 役割 9R）：STATIC 9/9（平均2.22位）／STYLE_COND 9/9（平均2.44位） 救済0・喪失0／MARKET_COND 6/6（平均2.33位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 64,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 8 | 31,010 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 20 | 95,810 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 10,800 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
