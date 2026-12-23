# 地方版 2026-12-23 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 45／PAPER PFS 57.1%／正式推薦 PFS 29.0%
- 第一失敗：{'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 8, 'CAPITAL_EFFICIENCY': 18, 'TICKET_SELECTION': 2, 'NONE': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 12 | 74.0 | 19.2 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4} |
| NGY | 9 | 31.1 | 30.7 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 2} |
| SON | 12 | 81.3 | 48.8 | {'PREDICTION_ROLE_W': 4, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 2} |
| URW | 12 | 34.6 | 16.3 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4, 'TICKET_SELECTION': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 57.1%／正式推薦 29.0%／実購入なし
5. Learning：RESULT署名検証 45／学習状態保存 45／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 45 | 33.3% | 62.2% | 33.3% | 17.8% | 11.1% | 15.6% | 26.7% | 1.49 |
| 正式推薦 | 45 | 28.9% | 66.7% | 66.7% | 75.6% | 100.0% | 66.7% | 24.4% | 1.49 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.8%、差+23.6）／P2 平均1.0頭 的中17.8%（無作為9.8%、差+8.0）／P3 平均1.0頭 的中11.1%（無作為9.8%、差+1.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為29.3%、差+37.4）／P2 平均6.0頭 的中75.6%（無作為58.5%、差+17.0）／P3 平均10.42頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.51/40（選択性補正込み）・能力順位 14.0/20（45R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.46/40（選択性補正込み）・能力順位 13.76/20（45R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（10.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 3R／的中 17R のうち的中赤字 8R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 58.0%（同じ45Rの実績 55.7%）／券種別 EXACTA 23点 PFS 67.0%／TRIFECTA 56点 PFS 74.3%／TRIO 237点 PFS 47.4%（返還 800円・3R、返還後の有効投資 22,900円で PFS 49.0%）／WIDE 74点 PFS 65.3%（返還 200円・1R、返還後の有効投資 7,200円で PFS 67.1%）／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 16.6% 的中赤字 1/4／OPEN 2R PFS 165.0% 的中赤字 0/1／SOLID 20R PFS 82.3% 的中赤字 6/11／UNKNOWN 1R PFS 51.4% 的中赤字 1/1／市場ミラーとの差 44R：実績 55.7% − ミラー 74.8% = Δ -19.1pt（95%区間 -104.1〜45.7、最高1R除き -33.6pt）／市場ミラー対象外 1/45R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）45R：PARTIAL 44R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 8R、NO_PRE_RACE_ODDS_TRIFECTA 7R、NO_PRE_RACE_ODDS_TRIO 45R、NO_PRE_RACE_ODDS_WIDE 37R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,000円（6.7%）／保護層の資金比率 0.0（45R）／組だけ的中（三連単は外れ）4R・着順まで的中 7R／的中 21R のうち的中赤字 19R／損益分岐の倍率 平均 29.0倍／同じ点数を無作為に選んだ場合の期待PFS 72.3%（同じ45Rの実績 28.0%）／券種別 EXACTA 531点 PFS 38.6%（返還 1,300円・3R、返還後の有効投資 51,800円で PFS 39.6%）／TRIFECTA 675点 PFS 19.1%（返還 2,000円・3R、返還後の有効投資 65,500円で PFS 19.7%）／TRIO 144点 PFS 30.3%（返還 1,200円・2R、返還後の有効投資 13,200円で PFS 33.0%）／荒れ度（発走前・1番人気オッズ）MID 22R PFS 37.2% 的中赤字 7/9／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 20R PFS 24.2% 的中赤字 12/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 44R：実績 28.6% − ミラー 29.2% = Δ -0.6pt（95%区間 -19.1〜14.6、最高1R除き -0.6pt）／市場ミラー対象外 1/45R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）45R：PARTIAL 33R・UNKNOWN 12R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 45R、NO_PRE_RACE_ODDS_TRIFECTA 45R、NO_PRE_RACE_ODDS_TRIO 12R）
- PAPER 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 19／予算で削除 0／予想で除外 41／未生成・券種なし 75／役割馬の行き先 {'PURCHASED': 135}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 32／予算で削除 19／予想で除外 46／未生成・券種なし 38／役割馬の行き先 {'PURCHASED': 271, 'BUDGET_COMPRESSED': 198}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 30R、2着が P2 役割 5R）：STATIC 5/15（平均2.93位）／STYLE_COND 7/15（平均2.73位） 救済2・喪失0／MARKET_COND 6/15（平均3.13位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 30R／W外 15R、2着が P2 役割 22R）：STATIC 25/30（平均3.87位）／STYLE_COND 26/30（平均3.6位） 救済1・喪失0／MARKET_COND 24/30（平均3.37位） 救済3・喪失4

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 19 | 31,410 | RECURRING |
| P1:ROLE_W_MISS | P1 | 15 | 40,480 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 8 | 23,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 45 | 98,910 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
