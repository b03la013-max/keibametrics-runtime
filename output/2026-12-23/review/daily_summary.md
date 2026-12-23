# 地方版 2026-12-23 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 41／PAPER PFS 60.1%／正式推薦 PFS 29.6%
- 第一失敗：{'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 7, 'CAPITAL_EFFICIENCY': 16, 'TICKET_SELECTION': 2, 'NONE': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 11 | 79.7 | 21.1 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4} |
| NGY | 7 | 25.0 | 30.5 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |
| SON | 12 | 81.3 | 48.8 | {'PREDICTION_ROLE_W': 4, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 2} |
| URW | 11 | 37.4 | 15.2 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 3, 'TICKET_SELECTION': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 45／正式試行 45・発走前送信 45（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 45／Signed FINAL 45／KRS5000 45／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 60.1%／正式推薦 29.6%／実購入なし
5. Learning：RESULT署名検証 43／学習状態保存 43／前Raceの学習状態を結合した正式Race 45（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 41 | 34.1% | 61.0% | 34.1% | 17.1% | 12.2% | 14.6% | 26.8% | 1.49 |
| 正式推薦 | 41 | 24.4% | 65.9% | 65.9% | 75.6% | 100.0% | 65.9% | 24.4% | 1.49 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.1%（無作為9.7%、差+24.5）／P2 平均1.0頭 的中17.1%（無作為9.7%、差+7.4）／P3 平均1.0頭 的中12.2%（無作為9.7%、差+2.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.9%（無作為29.0%、差+36.8）／P2 平均6.0頭 的中75.6%（無作為58.1%、差+17.5）／P3 平均10.46頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.56/40（選択性補正込み）・能力順位 14.09/20（41R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.52/40（選択性補正込み）・能力順位 13.79/20（41R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（10.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 3R／的中 16R のうち的中赤字 8R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 56.9%（同じ41Rの実績 58.4%）／券種別 EXACTA 20点 PFS 77.0%／TRIFECTA 48点 PFS 86.7%／TRIO 217点 PFS 49.0%（返還 800円・3R、返還後の有効投資 20,900円で PFS 50.9%）／WIDE 68点 PFS 64.1%（返還 200円・1R、返還後の有効投資 6,600円で PFS 66.1%）／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 17.4% 的中赤字 1/4／OPEN 2R PFS 165.0% 的中赤字 0/1／SOLID 17R PFS 90.8% 的中赤字 6/10／UNKNOWN 1R PFS 51.4% 的中赤字 1/1／市場ミラーとの差 40R：実績 58.6% − ミラー 81.8% = Δ -23.3pt（95%区間 -119.2〜49.7、最高1R除き -39.6pt）／市場ミラー対象外 1/41R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）41R：PARTIAL 40R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 6R、NO_PRE_RACE_ODDS_TRIO 41R、NO_PRE_RACE_ODDS_WIDE 34R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 8,200円（6.7%）／保護層の資金比率 0.0（41R）／組だけ的中（三連単は外れ）4R・着順まで的中 6R／的中 19R のうち的中赤字 17R／損益分岐の倍率 平均 28.9倍／同じ点数を無作為に選んだ場合の期待PFS 64.2%（同じ41Rの実績 28.5%）／券種別 EXACTA 483点 PFS 40.0%（返還 1,300円・3R、返還後の有効投資 47,000円で PFS 41.1%）／TRIFECTA 615点 PFS 18.6%（返還 2,000円・3R、返還後の有効投資 59,500円で PFS 19.2%）／TRIO 132点 PFS 33.0%（返還 1,200円・2R、返還後の有効投資 12,000円で PFS 36.3%）／荒れ度（発走前・1番人気オッズ）MID 21R PFS 37.6% 的中赤字 6/8／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 17R PFS 24.8% 的中赤字 11/11／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 40R：実績 29.3% − ミラー 29.9% = Δ -0.6pt（95%区間 -20.8〜16.1、最高1R除き -0.6pt）／市場ミラー対象外 1/41R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）41R：PARTIAL 30R・UNKNOWN 11R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 41R、NO_PRE_RACE_ODDS_TRIFECTA 41R、NO_PRE_RACE_ODDS_TRIO 11R）
- PAPER 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 18／予算で削除 0／予想で除外 36／未生成・券種なし 69／役割馬の行き先 {'PURCHASED': 123}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 29／予算で削除 17／予想で除外 42／未生成・券種なし 35／役割馬の行き先 {'PURCHASED': 247, 'BUDGET_COMPRESSED': 182}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 27R、2着が P2 役割 5R）：STATIC 5/14（平均2.64位）／STYLE_COND 7/14（平均2.43位） 救済2・喪失0／MARKET_COND 6/14（平均2.79位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 27R／W外 14R、2着が P2 役割 20R）：STATIC 23/27（平均3.85位）／STYLE_COND 24/27（平均3.56位） 救済1・喪失0／MARKET_COND 22/27（平均3.37位） 救済3・喪失4

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 17 | 28,100 | RECURRING |
| P1:ROLE_W_MISS | P1 | 14 | 37,480 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 20,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 41 | 89,600 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
