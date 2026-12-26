# 地方版 2026-12-26 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 28／PAPER PFS 22.7%／正式推薦 PFS 150.1%
- 第一失敗：{'PREDICTION_ROLE_W': 14, 'NONE': 2, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 5}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 8 | 15.8 | 24.7 | {'PREDICTION_ROLE_W': 5, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| MIZ | 12 | 37.8 | 10.8 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 5} |
| SAG | 8 | 2.4 | 472.8 | {'NONE': 1, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 22.7%／正式推薦 150.1%／実購入なし
5. Learning：RESULT署名検証 29／学習状態保存 29／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 28 | 7.1% | 50.0% | 7.1% | 7.1% | 3.6% | 3.6% | 17.9% | 1.5 |
| 正式推薦 | 28 | 25.0% | 50.0% | 50.0% | 78.6% | 100.0% | 53.6% | 17.9% | 1.46 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中7.1%（無作為9.8%、差-2.6）／P2 平均1.0頭 的中7.1%（無作為9.8%、差-2.6）／P3 平均1.0頭 的中3.6%（無作為9.8%、差-6.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為29.3%、差+20.7）／P2 平均6.0頭 的中78.6%（無作為58.6%、差+20.0）／P3 平均10.43頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 9.5/40（選択性補正込み）・能力順位 13.25/20（28R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.0/40（選択性補正込み）・能力順位 13.39/20（28R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 7.4倍／同じ点数を無作為に選んだ場合の期待PFS 42.6%（同じ28Rの実績 21.7%）／券種別 EXACTA 7点 PFS 24.3%／TRIFECTA 8点 PFS 105.0%／TRIO 148点 PFS 20.3%（返還 600円・2R、返還後の有効投資 14,200円で PFS 21.1%）／WIDE 50点 PFS 13.2%（返還 300円・2R、返還後の有効投資 4,700円で PFS 14.0%）／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 15.0% 的中赤字 2/3／SOLID 11R PFS 23.1% 的中赤字 2/2／UNKNOWN 1R PFS 147.1% 的中赤字 0/1／市場ミラーとの差 27R：実績 17.5% − ミラー 47.8% = Δ -30.3pt（95%区間 -77.4〜5.5、最高1R除き -39.9pt）／市場ミラー対象外 1/28R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）28R：PARTIAL 27R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 28R、NO_PRE_RACE_ODDS_WIDE 25R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（28R）／組だけ的中（三連単は外れ）6R・着順まで的中 4R／的中 11R のうち的中赤字 9R／損益分岐の倍率 平均 58.4倍／同じ点数を無作為に選んだ場合の期待PFS 65.8%（同じ28Rの実績 146.2%）／券種別 EXACTA 433点 PFS 188.9%（返還 700円・1R、返還後の有効投資 42,600円で PFS 192.0%）／TRIFECTA 1224点 PFS 133.2%（返還 3,600円・1R、返還後の有効投資 118,800円で PFS 137.2%）／TRIO 23点 PFS 31.3%（返還 100円・1R、返還後の有効投資 2,200円で PFS 32.7%）／荒れ度（発走前・1番人気オッズ）MID 16R PFS 248.0% 的中赤字 4/6／SOLID 11R PFS 4.2% 的中赤字 4/4／UNKNOWN 1R PFS 81.3% 的中赤字 1/1／市場ミラーとの差 27R：実績 148.6% − ミラー 34.8% = Δ 113.8pt（95%区間 -45.2〜410.0、最高1R除き -26.7pt）／市場ミラー対象外 1/28R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）28R：PARTIAL 27R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 28R、NO_PRE_RACE_ODDS_TRIFECTA 28R）
- PAPER 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 7／予算で削除 0／予想で除外 25／未生成・券種なし 52／役割馬の行き先 {'PURCHASED': 84}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 15／予算で削除 6／予想で除外 37／未生成・券種なし 26／役割馬の行き先 {'BUDGET_COMPRESSED': 75, 'PURCHASED': 217}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 26R、2着が P2 役割 1R）：STATIC 1/2（平均1.5位）／STYLE_COND 1/2（平均1.5位） 救済0・喪失0／MARKET_COND 1/2（平均2.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 14R、2着が P2 役割 9R）：STATIC 11/14（平均3.93位）／STYLE_COND 10/14（平均4.07位） 救済0・喪失1／MARKET_COND 11/13（平均3.92位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 14 | 78,250 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 41,070 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 28 | 138,670 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
