# 地方版 2026-12-28 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 13／PAPER PFS 28.5%／正式推薦 PFS 49.3%
- 第一失敗：{'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 11 | 22.4 | 45.7 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| OHI | 2 | 70.0 | 69.2 | {'NONE': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 22R／PAPER発走前送信 15／正式試行 15・発走前送信 15（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 15／Signed FINAL 15／KRS5000 15／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 28.5%／正式推薦 49.3%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 15（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 13 | 30.8% | 53.8% | 30.8% | 15.4% | 30.8% | 15.4% | 23.1% | 1.46 |
| 正式推薦 | 13 | 30.8% | 53.8% | 53.8% | 76.9% | 100.0% | 53.8% | 38.5% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.8%（無作為12.0%、差+18.8）／P2 平均1.0頭 的中15.4%（無作為12.0%、差+3.4）／P3 平均1.0頭 的中30.8%（無作為12.0%、差+18.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中53.8%（無作為35.9%、差+17.9）／P2 平均6.0頭 的中76.9%（無作為71.8%、差+5.1）／P3 平均8.69頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.77/40（選択性補正込み）・能力順位 12.39/20（13R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.28/40（選択性補正込み）・能力順位 12.51/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（10.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 5R のうち的中赤字 2R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 59.8%（同じ13Rの実績 28.5%）／券種別 EXACTA 8点 PFS 61.2%／TRIFECTA 16点 PFS 0.0%／TRIO 65点 PFS 27.5%／WIDE 20点 PFS 32.5%／WIN 1点 PFS 200.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 32.4% 的中赤字 0/1／SOLID 8R PFS 29.6% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 12R：実績 30.4% − ミラー 71.8% = Δ -41.5pt（95%区間 -92.0〜-9.4、最高1R除き -44.5pt）／市場ミラー対象外 1/13R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）13R：PARTIAL 13R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 10R、NO_PRE_RACE_ODDS_WIDE 10R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 5,200円（6.7%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）0R・着順まで的中 5R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 50.3%（同じ13Rの実績 49.3%）／券種別 EXACTA 195点 PFS 48.6%／TRIFECTA 573点 PFS 49.2%／TRIO 12点 PFS 66.7%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 16.5% 的中赤字 2/2／SOLID 8R PFS 71.8% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 12R：実績 53.4% − ミラー 66.2% = Δ -12.8pt（95%区間 -72.0〜58.8、最高1R除き -43.6pt）／市場ミラー対象外 1/13R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）13R：COMPUTED 1R・PARTIAL 10R・UNKNOWN 2R、Q_min 平均 0.0・回収割れの決着を含む 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 12R、NO_PRE_RACE_ODDS_TRIFECTA 10R、NO_PRE_RACE_ODDS_TRIO 2R）
- PAPER 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 4／予算で削除 0／予想で除外 14／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 39}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 12／予算で削除 1／予想で除外 14／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 96, 'BUDGET_COMPRESSED': 17}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 9R、2着が P2 役割 2R）：STATIC 2/4（平均2.5位）／STYLE_COND 2/4（平均2.75位） 救済0・喪失0／MARKET_COND 1/4（平均3.5位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 6R、2着が P2 役割 6R）：STATIC 7/7（平均3.14位）／STYLE_COND 7/7（平均3.0位） 救済0・喪失0／MARKET_COND 7/7（平均3.14位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 13,410 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 13 | 55,410 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
