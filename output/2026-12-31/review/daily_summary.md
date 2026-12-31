# 地方版 2026-12-31 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 3／PAPER PFS 54.3%／正式推薦 PFS 92.5%
- 第一失敗：{'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| MIZ | 1 | 37.1 | 192.2 | {'NONE': 1} |
| SON | 1 | 125.7 | 85.3 | {'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 59R／PAPER発走前送信 11／正式試行 11・発走前送信 11（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 11／Signed FINAL 11／KRS5000 11／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 54.3%／正式推薦 92.5%／実購入なし
5. Learning：RESULT署名検証 4／学習状態保存 4／前Raceの学習状態を結合した正式Race 11（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 3 | 66.7% | 66.7% | 66.7% | 0.0% | 0.0% | 0.0% | 33.3% | 2.0 |
| 正式推薦 | 3 | 33.3% | 66.7% | 66.7% | 100.0% | 100.0% | 66.7% | 66.7% | 2.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中66.7%（無作為10.0%、差+56.7）／P2 平均1.0頭 的中0.0%（無作為10.0%、差-10.0）／P3 平均1.0頭 的中0.0%（無作為10.0%、差-10.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為29.9%、差+36.7）／P2 平均6.0頭 的中100.0%（無作為59.8%、差+40.2）／P3 平均10.33頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.0/40（選択性補正込み）・能力順位 14.06/20（3R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.15/40（選択性補正込み）・能力順位 17.31/20（3R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）1R・着順まで的中 0R／的中 2R のうち的中赤字 1R／損益分岐の倍率 平均 7.0倍／同じ点数を無作為に選んだ場合の期待PFS 17.9%（同じ3Rの実績 54.3%）／券種別 TRIO 15点 PFS 48.0%／WIDE 6点 PFS 70.0%／荒れ度（発走前・1番人気オッズ）UNKNOWN 3R PFS 54.3% 的中赤字 1/2／市場ミラー対象外 3/3R（2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）3R：PARTIAL 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_WIDE 3R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,200円（17.8%）／保護層の資金比率 0.0（3R）／組だけ的中（三連単は外れ）1R・着順まで的中 2R／的中 2R のうち的中赤字 1R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 80.5%（同じ3Rの実績 92.5%）／券種別 EXACTA 45点 PFS 71.8%／TRIFECTA 123点 PFS 95.1%／TRIO 12点 PFS 143.3%／荒れ度（発走前・1番人気オッズ）UNKNOWN 3R PFS 92.5% 的中赤字 1/2／市場ミラー対象外 3/3R（2026-12-31:KSM_01 NO_PREPOST_POPULARITY、2026-12-31:MIZ_01 NO_PREPOST_POPULARITY、2026-12-31:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）3R：COMPUTED 3R、Q_min 平均 0.121・回収割れの決着を含む 3R
- PAPER 実着順の組の行き先（B1・証拠のみ、3R×3券種）：購入 1／予算で削除 0／予想で除外 2／未生成・券種なし 6／役割馬の行き先 {'PURCHASED': 9}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、3R×3券種）：購入 5／予算で削除 0／予想で除外 2／未生成・券種なし 2／役割馬の行き先 {'BUDGET_COMPRESSED': 10, 'PURCHASED': 21}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 1R、2着が P2 役割 0R）：STATIC 0/2（平均5.5位）／STYLE_COND 0/2（平均5.5位） 救済0・喪失0／MARKET_COND 未検証
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 1R、2着が P2 役割 2R）：STATIC 2/2（平均1.5位）／STYLE_COND 2/2（平均2.0位） 救済0・喪失0／MARKET_COND 未検証

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 1 | 880 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 3 | 6,880 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 6,880 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
