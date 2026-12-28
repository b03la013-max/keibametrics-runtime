# 地方版 2026-12-28 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 15／PAPER PFS 23.5%／正式推薦 PFS 44.8%
- 第一失敗：{'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 20.9 | 41.8 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 2} |
| OHI | 3 | 32.7 | 56.6 | {'NONE': 1, 'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 22R／PAPER発走前送信 16／正式試行 16・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 16／Signed FINAL 16／KRS5000 16／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 23.5%／正式推薦 44.8%／実購入なし
5. Learning：RESULT署名検証 15／学習状態保存 15／前Raceの学習状態を結合した正式Race 16（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 15 | 40.0% | 60.0% | 40.0% | 13.3% | 40.0% | 20.0% | 20.0% | 1.53 |
| 正式推薦 | 15 | 40.0% | 60.0% | 60.0% | 73.3% | 100.0% | 60.0% | 40.0% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為11.8%、差+28.2）／P2 平均1.0頭 的中13.3%（無作為11.8%、差+1.6）／P3 平均1.0頭 的中40.0%（無作為11.8%、差+28.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為35.3%、差+24.7）／P2 平均6.0頭 的中73.3%（無作為70.7%、差+2.7）／P3 平均8.8頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.4/40（選択性補正込み）・能力順位 12.74/20（15R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.93/40（選択性補正込み）・能力順位 12.89/20（15R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（13.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 5R のうち的中赤字 2R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 50.2%（同じ15Rの実績 23.5%）／券種別 EXACTA 11点 PFS 44.5%／TRIFECTA 24点 PFS 0.0%／TRIO 75点 PFS 23.9%／WIDE 22点 PFS 29.5%／WIN 1点 PFS 200.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 26.1% 的中赤字 0/1／SOLID 9R PFS 24.3% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 14R：実績 24.8% − ミラー 77.2% = Δ -52.4pt（95%区間 -93.1〜-19.0、最高1R除き -55.5pt）／市場ミラー対象外 1/15R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）15R：PARTIAL 15R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 4R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 12R、NO_PRE_RACE_ODDS_WIDE 11R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 7,200円（8.0%）／保護層の資金比率 0.0（15R）／組だけ的中（三連単は外れ）0R・着順まで的中 6R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 44.1%（同じ15Rの実績 44.8%）／券種別 EXACTA 228点 PFS 42.9%／TRIFECTA 654点 PFS 44.7%／TRIO 18点 PFS 73.3%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 13.2% 的中赤字 2/2／SOLID 9R PFS 67.3% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 14R：実績 48.0% − ミラー 61.1% = Δ -13.1pt（95%区間 -63.3〜47.5、最高1R除き -39.2pt）／市場ミラー対象外 1/15R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）15R：COMPUTED 1R・PARTIAL 11R・UNKNOWN 3R、Q_min 平均 0.0・回収割れの決着を含む 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 14R、NO_PRE_RACE_ODDS_TRIFECTA 12R、NO_PRE_RACE_ODDS_TRIO 3R）
- PAPER 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 4／予算で削除 0／予想で除外 18／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 45}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 15／予算で削除 1／予想で除外 16／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 111, 'BUDGET_COMPRESSED': 21}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 9R、2着が P2 役割 2R）：STATIC 2/6（平均3.5位）／STYLE_COND 2/6（平均3.83位） 救済0・喪失0／MARKET_COND 1/6（平均3.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 6R、2着が P2 役割 7R）：STATIC 8/9（平均3.56位）／STYLE_COND 8/9（平均3.56位） 救済0・喪失0／MARKET_COND 9/9（平均2.89位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 17,540 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 15 | 65,540 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
