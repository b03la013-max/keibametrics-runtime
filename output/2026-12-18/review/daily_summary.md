# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 29／PAPER PFS 66.2%／正式推薦 PFS 43.8%
- 第一失敗：{'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 12, 'NONE': 2, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 5 | 102.1 | 13.2 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |
| KSM | 12 | 62.2 | 64.2 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 56.6 | 36.0 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 66.2%／正式推薦 43.8%／実購入なし
5. Learning：RESULT署名検証 29／学習状態保存 29／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 29 | 31.0% | 58.6% | 31.0% | 20.7% | 17.2% | 13.8% | 27.6% | 1.66 |
| 正式推薦 | 29 | 24.1% | 51.7% | 51.7% | 79.3% | 100.0% | 51.7% | 34.5% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.0%（無作為11.7%、差+19.3）／P2 平均1.0頭 的中20.7%（無作為11.7%、差+8.9）／P3 平均1.0頭 的中17.2%（無作為11.7%、差+5.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中51.7%（無作為35.2%、差+16.5）／P2 平均5.97頭 的中79.3%（無作為69.8%、差+9.5）／P3 平均8.86頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.48/40（選択性補正込み）・能力順位 13.34/20（29R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.66/40（選択性補正込み）・能力順位 12.87/20（29R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（11.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 2R／的中 12R のうち的中赤字 8R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 42.0%（同じ29Rの実績 66.2%）／券種別 EXACTA 17点 PFS 54.7%／TRIFECTA 40点 PFS 35.8%／TRIO 149点 PFS 90.0%／WIDE 45点 PFS 20.2%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 56.7% 的中赤字 0/1／OPEN 2R PFS 210.6% 的中赤字 0/1／SOLID 11R PFS 56.5% 的中赤字 4/5／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 22R：実績 69.8% − ミラー 86.9% = Δ -17.0pt（95%区間 -74.3〜56.6、最高1R除き -17.7pt）／市場ミラー対象外 7/29R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）29R：PARTIAL 28R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 5R、NO_PRE_RACE_ODDS_TRIO 29R、NO_PRE_RACE_ODDS_WIDE 23R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（29R）／組だけ的中（三連単は外れ）7R・着順まで的中 10R／的中 14R のうち的中赤字 12R／損益分岐の倍率 平均 59.6倍／同じ点数を無作為に選んだ場合の期待PFS 45.5%（同じ29Rの実績 43.8%）／券種別 EXACTA 432点 PFS 44.1%／TRIFECTA 1296点 PFS 43.7%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 32.9% 的中赤字 2/3／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 11R PFS 83.6% 的中赤字 7/8／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 22R：実績 55.3% − ミラー 123.2% = Δ -68.0pt（95%区間 -187.1〜1.8、最高1R除き -71.2pt）／市場ミラー対象外 7/29R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）29R：PARTIAL 29R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 29R、NO_PRE_RACE_ODDS_TRIFECTA 29R）
- PAPER 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 12／予算で削除 0／予想で除外 28／未生成・券種なし 47／役割馬の行き先 {'PURCHASED': 87}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 24／予算で削除 4／予想で除外 30／未生成・券種なし 29／役割馬の行き先 {'PURCHASED': 215, 'BUDGET_COMPRESSED': 42}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 20R、2着が P2 役割 2R）：STATIC 2/9（平均2.89位）／STYLE_COND 1/9（平均3.11位） 救済0・喪失1／MARKET_COND 2/6（平均2.17位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 14R、2着が P2 役割 14R）：STATIC 14/15（平均2.67位）／STYLE_COND 14/15（平均2.93位） 救済0・喪失0／MARKET_COND 11/12（平均2.67位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 14 | 82,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 12 | 47,790 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 29 | 136,590 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 15,800 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
