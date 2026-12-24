# 地方版 2026-12-24 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 41／PAPER PFS 51.4%／正式推薦 PFS 65.1%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 15, 'NONE': 7, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 6}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| NGY | 9 | 103.5 | 111.5 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 6, 'NONE': 1} |
| OHI | 8 | 35.7 | 93.9 | {'PREDICTION_ROLE_W': 2, 'NONE': 3, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 12 | 53.6 | 46.9 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| URW | 12 | 23.2 | 28.1 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 45／正式試行 45・発走前送信 45（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 45／Signed FINAL 45／KRS5000 45／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 51.4%／正式推薦 65.1%／実購入なし
5. Learning：RESULT署名検証 41／学習状態保存 41／前Raceの学習状態を結合した正式Race 45（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 41 | 29.3% | 65.9% | 29.3% | 22.0% | 14.6% | 4.9% | 39.0% | 1.76 |
| 正式推薦 | 41 | 31.7% | 70.7% | 70.7% | 80.5% | 100.0% | 70.7% | 22.0% | 1.85 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.3%（無作為9.7%、差+19.6）／P2 平均1.0頭 的中22.0%（無作為9.7%、差+12.2）／P3 平均1.0頭 的中14.6%（無作為9.7%、差+4.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中70.7%（無作為29.1%、差+41.6）／P2 平均6.0頭 的中80.5%（無作為58.3%、差+22.2）／P3 平均10.68頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.61/40（選択性補正込み）・能力順位 14.94/20（41R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.41/40（選択性補正込み）・能力順位 14.82/20（41R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（1.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）16R・着順まで的中 0R／的中 22R のうち的中赤字 15R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 25.7%（同じ41Rの実績 49.7%）／券種別 EXACTA 7点 PFS 0.0%（返還 100円・1R、返還後の有効投資 600円で PFS 0.0%）／TRIFECTA 8点 PFS 0.0%／TRIO 217点 PFS 51.2%（返還 700円・2R、返還後の有効投資 21,000円で PFS 52.9%）／WIDE 76点 PFS 55.1%（返還 200円・1R、返還後の有効投資 7,400円で PFS 56.6%）／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 61.2% 的中赤字 7/9／OPEN 5R PFS 0.0% 的中赤字 0/0／SOLID 15R PFS 56.0% 的中赤字 8/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 40R：実績 50.9% − ミラー 59.2% = Δ -8.3pt（95%区間 -51.3〜35.8、最高1R除き -23.6pt）／市場ミラー対象外 1/41R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）41R：PARTIAL 40R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 41R、NO_PRE_RACE_ODDS_WIDE 38R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,400円（7.6%）／保護層の資金比率 0.0（41R）／組だけ的中（三連単は外れ）4R・着順まで的中 9R／的中 22R のうち的中赤字 15R／損益分岐の倍率 平均 29.7倍／同じ点数を無作為に選んだ場合の期待PFS 25.5%（同じ41Rの実績 64.5%）／券種別 EXACTA 503点 PFS 74.5%（返還 400円・2R、返還後の有効投資 49,900円で PFS 75.1%）／TRIFECTA 679点 PFS 59.5%（返還 800円・1R、返還後の有効投資 67,100円で PFS 60.2%）／TRIO 48点 PFS 29.4%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 69.5% 的中赤字 4/7／OPEN 5R PFS 33.0% 的中赤字 3/3／SOLID 15R PFS 69.4% 的中赤字 7/11／UNKNOWN 1R PFS 61.7% 的中赤字 1/1／市場ミラーとの差 40R：実績 64.5% − ミラー 53.6% = Δ 10.9pt（95%区間 -30.6〜63.8、最高1R除き -8.4pt）／市場ミラー対象外 1/41R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）41R：PARTIAL 34R・UNKNOWN 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 41R、NO_PRE_RACE_ODDS_TRIFECTA 41R、NO_PRE_RACE_ODDS_TRIO 8R）
- PAPER 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 16／予算で削除 0／予想で除外 29／未生成・券種なし 78／役割馬の行き先 {'PURCHASED': 123}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 33／予算で削除 17／予想で除外 36／未生成・券種なし 37／役割馬の行き先 {'BUDGET_COMPRESSED': 192, 'PURCHASED': 246}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 29R、2着が P2 役割 4R）：STATIC 4/12（平均3.67位）／STYLE_COND 2/12（平均3.75位） 救済0・喪失2／MARKET_COND 3/12（平均3.17位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 29R／W外 12R、2着が P2 役割 23R）：STATIC 25/29（平均3.21位）／STYLE_COND 25/29（平均3.17位） 救済0・喪失0／MARKET_COND 26/28（平均2.43位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 15 | 28,150 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 34,900 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 17,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 41 | 83,950 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
