# 地方版 2026-12-31 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 40／PAPER PFS 345.5%／正式推薦 PFS 90.6%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_P2': 4, 'NONE': 8}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：4R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 4 | 55.2 | 22.9 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 3} |
| KSM | 10 | 36.6 | 32.6 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| MIZ | 9 | 59.2 | 116.5 | {'NONE': 4, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |
| OHI | 8 | 1667.0 | 244.3 | {'PREDICTION_ROLE_W': 1, 'NONE': 3, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| SON | 9 | 39.1 | 22.7 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 59R／PAPER発走前送信 49／正式試行 49・発走前送信 49（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 49／Signed FINAL 49／KRS5000 49／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 345.5%／正式推薦 90.6%／実購入なし
5. Learning：RESULT署名検証 41／学習状態保存 41／前Raceの学習状態を結合した正式Race 49（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 40 | 32.5% | 75.0% | 32.5% | 5.0% | 12.5% | 5.0% | 30.0% | 1.7 |
| 正式推薦 | 40 | 25.0% | 72.5% | 72.5% | 82.5% | 100.0% | 82.5% | 37.5% | 1.8 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.5%（無作為10.3%、差+22.2）／P2 平均1.0頭 的中5.0%（無作為10.3%、差-5.3）／P3 平均1.0頭 的中12.5%（無作為10.3%、差+2.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中72.5%（無作為31.0%、差+41.5）／P2 平均6.0頭 的中82.5%（無作為62.1%、差+20.4）／P3 平均10.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.0/40（選択性補正込み）・能力順位 13.76/20（40R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.92/40（選択性補正込み）・能力順位 14.21/20（40R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）11R・着順まで的中 1R／的中 15R のうち的中赤字 9R／損益分岐の倍率 平均 7.7倍／同じ点数を無作為に選んだ場合の期待PFS 51.2%（同じ40Rの実績 345.5%）／券種別 EXACTA 14点 PFS 24.3%／TRIFECTA 16点 PFS 33.1%／TRIO 206点 PFS 426.9%／WIDE 68点 PFS 258.8%／WIN 4点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 39.8% 的中赤字 5/7／OPEN 2R PFS 6742.1% 的中赤字 0/1／SOLID 15R PFS 40.0% 的中赤字 3/5／UNKNOWN 3R PFS 54.3% 的中赤字 1/2／市場ミラーとの差 35R：実績 378.0% − ミラー 62.6% = Δ 315.4pt（95%区間 -55.3〜1063.7、最高1R除き -31.2pt）／市場ミラー対象外 5/40R（2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）40R：COMPUTED 3R・PARTIAL 35R・UNKNOWN 2R、Q_min 平均 0.0・回収割れの決着を含む 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 24R、NO_PRE_RACE_ODDS_WIDE 34R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 41,700円（17.4%）／保護層の資金比率 0.0（40R）／組だけ的中（三連単は外れ）10R・着順まで的中 14R／的中 29R のうち的中赤字 21R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 54.5%（同じ40Rの実績 90.6%）／券種別 EXACTA 722点 PFS 93.7%／TRIFECTA 1508点 PFS 90.6%／TRIO 170点 PFS 77.9%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 44.6% 的中赤字 13/14／OPEN 2R PFS 76.6% 的中赤字 1/2／SOLID 15R PFS 153.6% 的中赤字 6/11／UNKNOWN 3R PFS 92.5% 的中赤字 1/2／市場ミラーとの差 35R：実績 89.7% − ミラー 61.7% = Δ 27.9pt（95%区間 -60.1〜139.9、最高1R除き -14.8pt）／市場ミラー対象外 5/40R（2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:KSM_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_02 HORSE_NOT_IN_RANK_MAP、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）40R：COMPUTED 13R・PARTIAL 11R・UNKNOWN 16R、Q_min 平均 0.124・回収割れの決着を含む 13R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 27R、NO_PRE_RACE_ODDS_TRIFECTA 18R、NO_PRE_RACE_ODDS_TRIO 11R）
- PAPER 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 14／予算で削除 0／予想で除外 34／未生成・券種なし 72／役割馬の行き先 {'PURCHASED': 120}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 51／予算で削除 13／予想で除外 25／未生成・券種なし 31／役割馬の行き先 {'PURCHASED': 300, 'BUDGET_COMPRESSED': 100}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 27R、2着が P2 役割 2R）：STATIC 2/13（平均4.08位）／STYLE_COND 2/13（平均4.23位） 救済0・喪失0／MARKET_COND 4/11（平均2.82位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 29R／W外 11R、2着が P2 役割 25R）：STATIC 27/29（平均3.24位）／STYLE_COND 28/29（平均3.28位） 救済1・喪失0／MARKET_COND 24/26（平均3.15位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 21 | 84,490 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 56,510 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 40 | 150,490 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 6,880 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
