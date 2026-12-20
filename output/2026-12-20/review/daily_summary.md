# 地方版 2026-12-20 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 18／PAPER PFS 19.7%／正式推薦 PFS 55.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 8, 'NONE': 2, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 3 | 51.3 | 99.6 | {'CAPITAL_EFFICIENCY': 2, 'NONE': 1} |
| MIZ | 11 | 11.8 | 54.8 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| SAG | 4 | 13.8 | 22.0 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 34R／PAPER発走前送信 22／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 19.7%／正式推薦 55.0%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 38.9% | 55.6% | 38.9% | 5.6% | 16.7% | 11.1% | 16.7% | 1.56 |
| 正式推薦 | 18 | 44.4% | 61.1% | 61.1% | 88.9% | 100.0% | 72.2% | 50.0% | 1.72 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.9%（無作為9.9%、差+29.0）／P2 平均1.0頭 的中5.6%（無作為9.9%、差-4.4）／P3 平均1.0頭 的中16.7%（無作為9.9%、差+6.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.1%（無作為29.7%、差+31.4）／P2 平均6.0頭 的中88.9%（無作為59.5%、差+29.4）／P3 平均10.44頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.83/40（選択性補正込み）・能力順位 13.79/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.05/40（選択性補正込み）・能力順位 14.86/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,700円（10.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 6R のうち的中赤字 5R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 25.6%（同じ18Rの実績 19.7%）／券種別 EXACTA 15点 PFS 42.0%／TRIFECTA 24点 PFS 0.0%／TRIO 92点 PFS 20.3%／WIDE 24点 PFS 20.4%／WIN 3点 PFS 40.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 4.2% 的中赤字 1/1／OPEN 2R PFS 56.5% 的中赤字 0/1／SOLID 7R PFS 31.7% 的中赤字 4/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 17R：実績 21.9% − ミラー 89.5% = Δ -67.6pt（95%区間 -138.5〜-12.4、最高1R除き -58.3pt）／市場ミラー対象外 1/18R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）18R：PARTIAL 18R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 3R、NO_PRE_RACE_ODDS_TRIO 18R、NO_PRE_RACE_ODDS_WIDE 12R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）3R・着順まで的中 9R／的中 12R のうち的中赤字 9R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 16.4%（同じ18Rの実績 55.0%）／券種別 EXACTA 282点 PFS 61.6%／TRIFECTA 798点 PFS 52.7%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 64.3% 的中赤字 3/5／OPEN 2R PFS 22.8% 的中赤字 1/1／SOLID 7R PFS 61.5% 的中赤字 5/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 17R：実績 58.2% − ミラー 44.7% = Δ 13.6pt（95%区間 -26.9〜52.0、最高1R除き 4.7pt）／市場ミラー対象外 1/18R（2026-12-20:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）18R：PARTIAL 15R・UNKNOWN 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 18R、NO_PRE_RACE_ODDS_TRIFECTA 18R）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 4／予算で削除 0／予想で除外 23／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 20／予算で削除 3／予想で除外 14／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 130, 'BUDGET_COMPRESSED': 58}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 11R、2着が P2 役割 0R）：STATIC 0/7（平均4.43位）／STYLE_COND 0/7（平均4.43位） 救済0・喪失0／MARKET_COND 2/7（平均2.71位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 7R、2着が P2 役割 10R）：STATIC 10/11（平均3.09位）／STYLE_COND 10/11（平均3.36位） 救済0・喪失0／MARKET_COND 10/11（平均2.55位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 28,510 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 33,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 64,510 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
