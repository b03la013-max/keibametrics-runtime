# 地方版 2026-12-20 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 31.5%／正式推薦 PFS 58.3%
- 第一失敗：{'CAPITAL_EFFICIENCY': 10, 'NONE': 3, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 4 | 45.4 | 83.2 | {'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |
| MIZ | 12 | 33.6 | 57.6 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 5 | 11.1 | 40.2 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 2, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 34R／PAPER発走前送信 24／正式試行 25・発走前送信 25（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 25／Signed FINAL 25／KRS5000 25／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 31.5%／正式推薦 58.3%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 25（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 42.9% | 61.9% | 42.9% | 9.5% | 19.0% | 9.5% | 19.0% | 1.62 |
| 正式推薦 | 21 | 52.4% | 66.7% | 66.7% | 90.5% | 100.0% | 76.2% | 57.1% | 1.76 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.9%（無作為9.7%、差+33.1）／P2 平均1.0頭 的中9.5%（無作為9.7%、差-0.2）／P3 平均1.0頭 的中19.0%（無作為9.7%、差+9.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為29.2%、差+37.5）／P2 平均6.0頭 的中90.5%（無作為58.3%、差+32.1）／P3 平均10.62頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.19/40（選択性補正込み）・能力順位 14.26/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.89/40（選択性補正込み）・能力順位 15.16/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,700円（9.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 23.5%（同じ21Rの実績 31.5%）／券種別 EXACTA 15点 PFS 42.0%／TRIFECTA 24点 PFS 0.0%／TRIO 107点 PFS 32.6%／WIDE 30点 PFS 46.7%／WIN 3点 PFS 40.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 32.3% 的中赤字 2/3／OPEN 2R PFS 56.5% 的中赤字 0/1／SOLID 7R PFS 31.7% 的中赤字 4/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 34.6% − ミラー 88.6% = Δ -54.0pt（95%区間 -116.2〜5.0、最高1R除き -70.8pt）／市場ミラー対象外 1/21R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）21R：PARTIAL 21R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 3R、NO_PRE_RACE_ODDS_TRIO 21R、NO_PRE_RACE_ODDS_WIDE 15R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）3R・着順まで的中 12R／的中 15R のうち的中赤字 11R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 14.6%（同じ21Rの実績 58.3%）／券種別 EXACTA 327点 PFS 60.6%／TRIFECTA 933点 PFS 57.5%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 68.1% 的中赤字 5/8／OPEN 2R PFS 22.8% 的中赤字 1/1／SOLID 7R PFS 61.5% 的中赤字 5/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 61.2% − ミラー 45.7% = Δ 15.5pt（95%区間 -18.4〜48.4、最高1R除き 8.1pt）／市場ミラー対象外 1/21R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）21R：PARTIAL 18R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 21R、NO_PRE_RACE_ODDS_TRIFECTA 21R）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 5／予算で削除 0／予想で除外 25／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 26／予算で削除 3／予想で除外 14／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 152, 'BUDGET_COMPRESSED': 71}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 12R、2着が P2 役割 1R）：STATIC 1/9（平均4.0位）／STYLE_COND 1/9（平均4.0位） 救済0・喪失0／MARKET_COND 3/9（平均2.56位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 7R、2着が P2 役割 13R）：STATIC 13/14（平均3.0位）／STYLE_COND 13/14（平均3.29位） 救済0・喪失0／MARKET_COND 13/14（平均2.36位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 11 | 33,190 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 33,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 69,190 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
