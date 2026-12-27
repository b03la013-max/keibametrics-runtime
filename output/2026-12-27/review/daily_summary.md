# 地方版 2026-12-27 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 15／PAPER PFS 13.7%／正式推薦 PFS 30.5%
- 第一失敗：{'NONE': 2, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 5}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 2 | 82.9 | 84.9 | {'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 11 | 4.1 | 26.2 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| SAG | 2 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 33R／PAPER発走前送信 22／正式試行 22・発走前送信 22（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 13.7%／正式推薦 30.5%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 15 | 20.0% | 60.0% | 20.0% | 6.7% | 6.7% | 0.0% | 6.7% | 1.2 |
| 正式推薦 | 15 | 53.3% | 66.7% | 66.7% | 46.7% | 100.0% | 73.3% | 26.7% | 1.4 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中20.0%（無作為9.4%、差+10.6）／P2 平均1.0頭 的中6.7%（無作為9.4%、差-2.7）／P3 平均1.0頭 的中6.7%（無作為9.4%、差-2.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為28.1%、差+38.5）／P2 平均6.0頭 的中46.7%（無作為56.2%、差-9.6）／P3 平均10.87頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 9.53/40（選択性補正込み）・能力順位 13.05/20（15R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.59/40（選択性補正込み）・能力順位 13.67/20（15R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）1R・着順まで的中 0R／的中 3R のうち的中赤字 2R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 62.3%（同じ15Rの実績 13.7%）／券種別 TRIO 79点 PFS 14.7%／WIDE 30点 PFS 11.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 16.1% 的中赤字 0/1／OPEN 2R PFS 13.8% 的中赤字 1/1／SOLID 2R PFS 7.9% 的中赤字 1/1／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 14R：実績 14.6% − ミラー 37.5% = Δ -22.9pt（95%区間 -62.8〜0.0、最高1R除き -20.7pt）／市場ミラー対象外 1/15R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）15R：PARTIAL 14R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_TRIO 15R、NO_PRE_RACE_ODDS_WIDE 15R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 5,700円（6.3%）／保護層の資金比率 0.0（15R）／組だけ的中（三連単は外れ）3R・着順まで的中 4R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 34.7%（同じ15Rの実績 30.5%）／券種別 EXACTA 246点 PFS 28.7%／TRIFECTA 630点 PFS 30.6%／TRIO 24点 PFS 48.3%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 27.7% 的中赤字 2/3／OPEN 2R PFS 51.7% 的中赤字 0/1／SOLID 2R PFS 31.6% 的中赤字 1/1／UNKNOWN 1R PFS 14.5% 的中赤字 1/1／市場ミラーとの差 14R：実績 31.7% − ミラー 91.9% = Δ -60.2pt（95%区間 -221.3〜40.6、最高1R除き -76.4pt）／市場ミラー対象外 1/15R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）15R：PARTIAL 12R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 15R、NO_PRE_RACE_ODDS_TRIFECTA 15R、NO_PRE_RACE_ODDS_TRIO 2R）
- PAPER 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 1／予算で削除 0／予想で除外 14／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 45}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 11／予算で削除 3／予想で除外 19／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 109, 'BUDGET_COMPRESSED': 54}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 12R、2着が P2 役割 1R）：STATIC 1/3（平均6.33位）／STYLE_COND 1/3（平均6.33位） 救済0・喪失0／MARKET_COND 2/3（平均2.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 5R、2着が P2 役割 5R）：STATIC 5/10（平均4.7位）／STYLE_COND 6/10（平均4.9位） 救済1・喪失0／MARKET_COND 6/9（平均4.44位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 28,160 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 12,910 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 15 | 66,910 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
