# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 49.1%／正式推薦 PFS 28.3%
- 第一失敗：{'PREDICTION_ROLE_W': 6, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 6, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KSM | 8 | 14.2 | 35.6 | {'PREDICTION_ROLE_W': 2, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 3} |
| SON | 8 | 86.4 | 24.5 | {'CAPITAL_EFFICIENCY': 3, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 20／正式試行 20・発走前送信 20（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 20／Signed FINAL 20／KRS5000 20／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 49.1%／正式推薦 28.3%／実購入なし
5. Learning：RESULT署名検証 14／学習状態保存 14／前Raceの学習状態を結合した正式Race 20（Production変更なし）
6. 障害・改善：停止 {'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 41.2% | 64.7% | 41.2% | 5.9% | 5.9% | 17.6% | 29.4% | 1.29 |
| 正式推薦 | 14 | 42.9% | 57.1% | 57.1% | 85.7% | 100.0% | 57.1% | 14.3% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中41.2%（無作為10.5%、差+30.6）／P2 平均1.0頭 的中5.9%（無作為10.5%、差-4.7）／P3 平均1.0頭 的中5.9%（無作為10.5%、差-4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.1%（無作為31.7%、差+25.4）／P2 平均6.0頭 的中85.7%（無作為63.5%、差+22.3）／P3 平均9.71頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.18/40（選択性補正込み）・能力順位 13.59/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.44/40（選択性補正込み）・能力順位 13.38/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,300円（14.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 9.2倍／同じ点数を無作為に選んだ場合の期待PFS 59.3%（同じ17Rの実績 48.2%）／券種別 EXACTA 16点 PFS 53.8%／TRIFECTA 32点 PFS 92.8%／TRIO 87点 PFS 38.7%（返還 300円・1R、返還後の有効投資 8,400円で PFS 40.1%）／WIDE 22点 PFS 20.9%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 18.7% 的中赤字 0/1／SOLID 9R PFS 11.1% 的中赤字 3/3／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 14R：実績 13.3% − ミラー 44.6% = Δ -31.2pt（95%区間 -104.5〜4.4、最高1R除き -33.1pt）／市場ミラー対象外 3/17R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）17R：PARTIAL 16R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 17R、NO_PRE_RACE_ODDS_WIDE 11R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）0R・着順まで的中 2R／的中 7R のうち的中赤字 6R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 70.5%（同じ14Rの実績 28.3%）／券種別 EXACTA 168点 PFS 41.1%／TRIFECTA 252点 PFS 19.8%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 8.1% 的中赤字 1/1／SOLID 9R PFS 36.5% 的中赤字 4/5／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 13R：実績 27.8% − ミラー 54.4% = Δ -26.7pt（95%区間 -66.7〜11.1、最高1R除き -28.9pt）／市場ミラー対象外 1/14R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）14R：PARTIAL 14R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 14R、NO_PRE_RACE_ODDS_TRIFECTA 14R）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 8／予算で削除 0／予想で除外 19／未生成・券種なし 24／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 9／予算で削除 7／予想で除外 12／未生成・券種なし 14／役割馬の行き先 {'BUDGET_COMPRESSED': 52, 'PURCHASED': 84}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 10R、2着が P2 役割 1R）：STATIC 1/7（平均2.71位）／STYLE_COND 0/7（平均3.29位） 救済0・喪失1／MARKET_COND 4/6（平均2.67位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 6R、2着が P2 役割 8R）：STATIC 8/8（平均2.38位）／STYLE_COND 8/8（平均2.25位） 救済0・喪失0／MARKET_COND 6/7（平均3.43位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 18,400 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 12,190 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 0 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 33,590 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
