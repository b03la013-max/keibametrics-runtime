# 地方版 2026-12-21 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 39／PAPER PFS 39.3%／正式推薦 PFS 48.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 16, 'PREDICTION_ROLE_P2': 6, 'NONE': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 12 | 12.8 | 13.2 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 1} |
| NGY | 8 | 53.0 | 4.4 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2} |
| SAG | 7 | 40.7 | 165.9 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |
| URW | 12 | 56.3 | 44.9 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 44／正式試行 44・発走前送信 44（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 44／Signed FINAL 44／KRS5000 44／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 39.3%／正式推薦 48.6%／実購入なし
5. Learning：RESULT署名検証 39／学習状態保存 39／前Raceの学習状態を結合した正式Race 44（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 39 | 28.2% | 59.0% | 28.2% | 25.6% | 5.1% | 2.6% | 17.9% | 1.51 |
| 正式推薦 | 39 | 33.3% | 59.0% | 59.0% | 76.9% | 100.0% | 61.5% | 30.8% | 1.46 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.2%（無作為9.5%、差+18.7）／P2 平均1.0頭 的中25.6%（無作為9.5%、差+16.1）／P3 平均1.0頭 的中5.1%（無作為9.5%、差-4.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.0%（無作為28.5%、差+30.5）／P2 平均6.0頭 的中76.9%（無作為57.0%、差+19.9）／P3 平均10.69頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.87/40（選択性補正込み）・能力順位 13.55/20（39R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.99/40（選択性補正込み）・能力順位 13.58/20（39R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（4.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 1R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 7.5倍／同じ点数を無作為に選んだ場合の期待PFS 36.2%（同じ39Rの実績 38.8%）／券種別 EXACTA 12点 PFS 20.0%／TRIFECTA 16点 PFS 95.0%／TRIO 197点 PFS 32.5%（返還 300円・1R、返還後の有効投資 19,400円で PFS 33.0%）／WIDE 68点 PFS 48.8%（返還 100円・1R、返還後の有効投資 6,700円で PFS 49.6%）／WIN 3点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 30.7% 的中赤字 4/6／SOLID 18R PFS 49.1% 的中赤字 2/5／UNKNOWN 1R PFS 15.7% 的中赤字 1/1／市場ミラーとの差 38R：実績 39.4% − ミラー 37.2% = Δ 2.2pt（95%区間 -17.8〜25.8、最高1R除き 2.3pt）／市場ミラー対象外 1/39R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）39R：PARTIAL 37R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 39R、NO_PRE_RACE_ODDS_WIDE 34R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（39R）／組だけ的中（三連単は外れ）11R・着順まで的中 12R／的中 18R のうち的中赤字 15R／損益分岐の倍率 平均 58.9倍／同じ点数を無作為に選んだ場合の期待PFS 35.1%（同じ39Rの実績 47.8%）／券種別 EXACTA 611点 PFS 48.1%（返還 700円・1R、返還後の有効投資 60,400円で PFS 48.7%）／TRIFECTA 1729点 PFS 47.7%（返還 3,400円・1R、返還後の有効投資 169,500円で PFS 48.6%）／荒れ度（発走前・1番人気オッズ）MID 20R PFS 20.4% 的中赤字 3/4／SOLID 18R PFS 83.5% 的中赤字 11/13／UNKNOWN 1R PFS 9.5% 的中赤字 1/1／市場ミラーとの差 38R：実績 48.8% − ミラー 58.4% = Δ -9.6pt（95%区間 -70.1〜54.8、最高1R除き -31.8pt）／市場ミラー対象外 1/39R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）39R：PARTIAL 37R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 39R、NO_PRE_RACE_ODDS_TRIFECTA 39R）
- PAPER 実着順の組の行き先（B1・証拠のみ、39R×3券種）：購入 9／予算で削除 0／予想で除外 37／未生成・券種なし 71／役割馬の行き先 {'PURCHASED': 117}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、39R×3券種）：購入 30／予算で削除 6／予想で除外 43／未生成・券種なし 38／役割馬の行き先 {'PURCHASED': 293, 'BUDGET_COMPRESSED': 124}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 28R、2着が P2 役割 2R）：STATIC 2/11（平均5.09位）／STYLE_COND 0/11（平均5.0位） 救済0・喪失2／MARKET_COND 4/10（平均3.0位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 16R、2着が P2 役割 17R）：STATIC 18/23（平均3.91位）／STYLE_COND 17/23（平均4.0位） 救済0・喪失1／MARKET_COND 18/22（平均2.95位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 95,370 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 15 | 48,250 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 39 | 174,250 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 8,790 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
