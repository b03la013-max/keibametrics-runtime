# 地方版 2026-12-23 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 29／PAPER PFS 68.1%／正式推薦 PFS 21.2%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 11, 'TICKET_SELECTION': 2, 'NONE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 7 | 91.7 | 18.2 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |
| NGY | 3 | 25.0 | 18.9 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SON | 11 | 78.2 | 26.6 | {'PREDICTION_ROLE_W': 4, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| URW | 8 | 52.2 | 16.5 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2, 'TICKET_SELECTION': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 68.1%／正式推薦 21.2%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 29 | 34.5% | 62.1% | 34.5% | 13.8% | 13.8% | 17.2% | 20.7% | 1.48 |
| 正式推薦 | 29 | 24.1% | 69.0% | 69.0% | 72.4% | 100.0% | 69.0% | 17.2% | 1.41 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.5%（無作為9.7%、差+24.8）／P2 平均1.0頭 的中13.8%（無作為9.7%、差+4.1）／P3 平均1.0頭 的中13.8%（無作為9.7%、差+4.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中69.0%（無作為29.1%、差+39.9）／P2 平均6.0頭 的中72.4%（無作為58.2%、差+14.2）／P3 平均10.45頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.48/40（選択性補正込み）・能力順位 14.11/20（29R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.57/40（選択性補正込み）・能力順位 13.56/20（29R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（11.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 3R／的中 11R のうち的中赤字 6R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 50.8%（同じ29Rの実績 65.4%）／券種別 EXACTA 17点 PFS 90.6%／TRIFECTA 40点 PFS 104.0%／TRIO 153点 PFS 48.1%（返還 800円・3R、返還後の有効投資 14,500円で PFS 50.8%）／WIDE 46点 PFS 81.5%（返還 200円・1R、返還後の有効投資 4,400円で PFS 85.2%）／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 10.3% 的中赤字 1/2／OPEN 1R PFS 293.3% 的中赤字 0/1／SOLID 12R PFS 104.8% 的中赤字 4/7／UNKNOWN 1R PFS 51.4% 的中赤字 1/1／市場ミラーとの差 28R：実績 65.8% − ミラー 94.6% = Δ -28.8pt（95%区間 -158.8〜66.7、最高1R除き -52.4pt）／市場ミラー対象外 1/29R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）29R：PARTIAL 28R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 5R、NO_PRE_RACE_ODDS_TRIO 29R、NO_PRE_RACE_ODDS_WIDE 23R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 5,200円（6.0%）／保護層の資金比率 0.0（29R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 12R のうち的中赤字 11R／損益分岐の倍率 平均 28.4倍／同じ点数を無作為に選んだ場合の期待PFS 61.7%（同じ29Rの実績 20.1%）／券種別 EXACTA 340点 PFS 37.0%（返還 1,300円・3R、返還後の有効投資 32,700円で PFS 38.5%）／TRIFECTA 446点 PFS 5.5%（返還 2,000円・3R、返還後の有効投資 42,600円で PFS 5.7%）／TRIO 84点 PFS 29.2%（返還 1,200円・2R、返還後の有効投資 7,200円で PFS 34.0%）／荒れ度（発走前・1番人気オッズ）MID 15R PFS 22.4% 的中赤字 4/5／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 12R PFS 23.4% 的中赤字 7/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 28R：実績 20.8% − ミラー 18.0% = Δ 2.8pt（95%区間 -12.7〜19.5、最高1R除き -1.4pt）／市場ミラー対象外 1/29R（2026-12-23:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）29R：PARTIAL 22R・UNKNOWN 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 29R、NO_PRE_RACE_ODDS_TRIFECTA 29R、NO_PRE_RACE_ODDS_TRIO 7R）
- PAPER 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 13／予算で削除 0／予想で除外 27／未生成・券種なし 47／役割馬の行き先 {'PURCHASED': 87}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 17／予算で削除 13／予想で除外 30／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 174, 'BUDGET_COMPRESSED': 129}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 19R、2着が P2 役割 3R）：STATIC 3/10（平均2.6位）／STYLE_COND 5/10（平均2.2位） 救済2・喪失0／MARKET_COND 5/10（平均1.8位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 9R、2着が P2 役割 14R）：STATIC 17/20（平均4.1位）／STYLE_COND 18/20（平均3.75位） 救済1・喪失0／MARKET_COND 17/20（平均3.2位） 救済3・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 11 | 18,970 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 23,500 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 17,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 29 | 65,470 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
