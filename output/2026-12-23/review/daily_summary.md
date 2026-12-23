# 地方版 2026-12-23 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 43／PAPER PFS 56.4%／正式推薦 PFS 28.9%
- 第一失敗：{'PREDICTION_ROLE_W': 14, 'PREDICTION_ROLE_P2': 8, 'CAPITAL_EFFICIENCY': 17, 'TICKET_SELECTION': 2, 'NONE': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 11 | 79.7 | 21.1 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4} |
| NGY | 8 | 19.6 | 26.7 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 2} |
| SON | 12 | 81.3 | 48.8 | {'PREDICTION_ROLE_W': 4, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 2} |
| URW | 12 | 34.6 | 16.3 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4, 'TICKET_SELECTION': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 46／正式試行 46・発走前送信 46（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 46／Signed FINAL 46／KRS5000 46／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 56.4%／正式推薦 28.9%／実購入なし
5. Learning：RESULT署名検証 43／学習状態保存 43／前Raceの学習状態を結合した正式Race 46（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 43 | 34.9% | 62.8% | 34.9% | 18.6% | 11.6% | 16.3% | 25.6% | 1.49 |
| 正式推薦 | 43 | 27.9% | 67.4% | 67.4% | 74.4% | 100.0% | 67.4% | 23.3% | 1.49 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.9%（無作為9.7%、差+25.2）／P2 平均1.0頭 的中18.6%（無作為9.7%、差+8.9）／P3 平均1.0頭 的中11.6%（無作為9.7%、差+1.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中67.4%（無作為29.0%、差+38.4）／P2 平均6.0頭 的中74.4%（無作為58.1%、差+16.3）／P3 平均10.47頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.67/40（選択性補正込み）・能力順位 14.05/20（43R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.59/40（選択性補正込み）・能力順位 13.8/20（43R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（11.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 3R／的中 16R のうち的中赤字 8R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 56.4%（同じ43Rの実績 54.9%）／券種別 EXACTA 23点 PFS 67.0%／TRIFECTA 56点 PFS 74.3%／TRIO 227点 PFS 46.8%（返還 800円・3R、返還後の有効投資 21,900円で PFS 48.5%）／WIDE 70点 PFS 62.3%（返還 200円・1R、返還後の有効投資 6,800円で PFS 64.1%）／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 16.6% 的中赤字 1/4／OPEN 2R PFS 165.0% 的中赤字 0/1／SOLID 18R PFS 82.8% 的中赤字 6/10／UNKNOWN 1R PFS 51.4% 的中赤字 1/1／市場ミラーとの差 42R：実績 54.9% − ミラー 77.3% = Δ -22.4pt（95%区間 -113.2〜43.6、最高1R除き -37.6pt）／市場ミラー対象外 1/43R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）43R：PARTIAL 42R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 8R、NO_PRE_RACE_ODDS_TRIFECTA 7R、NO_PRE_RACE_ODDS_TRIO 43R、NO_PRE_RACE_ODDS_WIDE 35R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 8,200円（6.4%）／保護層の資金比率 0.0（43R）／組だけ的中（三連単は外れ）4R・着順まで的中 6R／的中 20R のうち的中赤字 18R／損益分岐の倍率 平均 29.0倍／同じ点数を無作為に選んだ場合の期待PFS 62.7%（同じ43Rの実績 27.9%）／券種別 EXACTA 509点 PFS 39.5%（返還 1,300円・3R、返還後の有効投資 49,600円で PFS 40.6%）／TRIFECTA 649点 PFS 17.6%（返還 2,000円・3R、返還後の有効投資 62,900円で PFS 18.2%）／TRIO 132点 PFS 33.0%（返還 1,200円・2R、返還後の有効投資 12,000円で PFS 36.3%）／荒れ度（発走前・1番人気オッズ）MID 22R PFS 37.2% 的中赤字 7/9／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 18R PFS 23.3% 的中赤字 11/11／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 42R：実績 28.5% − ミラー 29.1% = Δ -0.6pt（95%区間 -19.3〜15.8、最高1R除き -0.6pt）／市場ミラー対象外 1/43R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）43R：PARTIAL 32R・UNKNOWN 11R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 43R、NO_PRE_RACE_ODDS_TRIFECTA 43R、NO_PRE_RACE_ODDS_TRIO 11R）
- PAPER 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 18／予算で削除 0／予想で除外 40／未生成・券種なし 71／役割馬の行き先 {'PURCHASED': 129}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 30／予算で削除 18／予想で除外 44／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 259, 'BUDGET_COMPRESSED': 191}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 28R、2着が P2 役割 5R）：STATIC 5/15（平均2.93位）／STYLE_COND 7/15（平均2.73位） 救済2・喪失0／MARKET_COND 6/15（平均3.13位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 29R／W外 14R、2着が P2 役割 21R）：STATIC 24/29（平均3.9位）／STYLE_COND 25/29（平均3.62位） 救済1・喪失0／MARKET_COND 23/29（平均3.45位） 救済3・喪失4

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 18 | 30,280 | RECURRING |
| P1:ROLE_W_MISS | P1 | 14 | 37,480 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 8 | 23,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 43 | 94,780 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
