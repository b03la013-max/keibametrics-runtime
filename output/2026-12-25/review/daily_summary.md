# 地方版 2026-12-25 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 41／PAPER PFS 49.0%／正式推薦 PFS 71.0%
- 第一失敗：{'PREDICTION_ROLE_W': 22, 'CAPITAL_EFFICIENCY': 12, 'NONE': 3, 'PREDICTION_ROLE_P2': 3, 'TICKET_SELECTION': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 11 | 155.8 | 53.1 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| NGY | 11 | 11.1 | 9.0 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| OHI | 7 | 27.5 | 306.5 | {'PREDICTION_ROLE_W': 3, 'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |
| URW | 12 | 18.9 | 6.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 4, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 45／正式試行 45・発走前送信 45（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 45／Signed FINAL 45／KRS5000 45／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 49.0%／正式推薦 71.0%／実購入なし
5. Learning：RESULT署名検証 42／学習状態保存 42／前Raceの学習状態を結合した正式Race 45（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 41 | 39.0% | 58.5% | 39.0% | 19.5% | 14.6% | 9.8% | 17.1% | 1.54 |
| 正式推薦 | 41 | 31.7% | 46.3% | 46.3% | 80.5% | 100.0% | 46.3% | 24.4% | 1.34 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中39.0%（無作為10.2%、差+28.8）／P2 平均1.0頭 的中19.5%（無作為10.2%、差+9.3）／P3 平均1.0頭 的中14.6%（無作為10.2%、差+4.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中46.3%（無作為30.6%、差+15.7）／P2 平均6.0頭 的中80.5%（無作為61.2%、差+19.2）／P3 平均10.07頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.66/40（選択性補正込み）・能力順位 13.72/20（41R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.49/40（選択性補正込み）・能力順位 12.96/20（41R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（8.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 1R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 43.8%（同じ41Rの実績 49.0%）／券種別 EXACTA 19点 PFS 26.8%／TRIFECTA 40点 PFS 12.5%／TRIO 209点 PFS 53.2%／WIDE 68点 PFS 62.4%／WIN 2点 PFS 95.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 119.5% 的中赤字 1/3／OPEN 4R PFS 0.0% 的中赤字 0/0／SOLID 24R PFS 26.2% 的中赤字 6/9／市場ミラーとの差 41R：実績 49.0% − ミラー 49.8% = Δ -0.9pt（95%区間 -58.2〜76.1、最高1R除き -28.9pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）41R：PARTIAL 39R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 5R、NO_PRE_RACE_ODDS_TRIO 41R、NO_PRE_RACE_ODDS_WIDE 34R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 16,000円（13.0%）／保護層の資金比率 0.0（41R）／組だけ的中（三連単は外れ）9R・着順まで的中 3R／的中 17R のうち的中赤字 14R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 61.4%（同じ41Rの実績 71.0%）／券種別 EXACTA 492点 PFS 123.0%／TRIFECTA 564点 PFS 6.4%／TRIO 174点 PFS 133.3%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 20.7% 的中赤字 3/4／OPEN 4R PFS 0.0% 的中赤字 0/0／SOLID 24R PFS 110.1% 的中赤字 11/13／市場ミラーとの差 41R：実績 71.0% − ミラー 31.7% = Δ 39.3pt（95%区間 -31.4〜154.7、最高1R除き -9.7pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）41R：PARTIAL 26R・UNKNOWN 15R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 41R、NO_PRE_RACE_ODDS_TRIFECTA 41R、NO_PRE_RACE_ODDS_TRIO 18R）
- PAPER 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 10／予算で削除 0／予想で除外 43／未生成・券種なし 70／役割馬の行き先 {'PURCHASED': 123}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 24／予算で削除 17／予想で除外 50／未生成・券種なし 32／役割馬の行き先 {'BUDGET_COMPRESSED': 166, 'PURCHASED': 247}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 25R、2着が P2 役割 4R）：STATIC 4/16（平均4.0位）／STYLE_COND 4/16（平均3.88位） 救済0・喪失0／MARKET_COND 4/16（平均3.12位） 救済4・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 22R、2着が P2 役割 16R）：STATIC 17/19（平均3.68位）／STYLE_COND 17/19（平均3.68位） 救済0・喪失0／MARKET_COND 16/19（平均3.32位） 救済1・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 22 | 62,450 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 14 | 27,730 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 3 | 5,420 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 41 | 99,730 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 0 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
