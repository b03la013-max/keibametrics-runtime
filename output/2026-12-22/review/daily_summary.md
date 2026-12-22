# 地方版 2026-12-22 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 45／PAPER PFS 95.1%／正式推薦 PFS 42.0%
- 第一失敗：{'PREDICTION_ROLE_W': 19, 'NONE': 5, 'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_P2': 7}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 12 | 229.2 | 76.6 | {'PREDICTION_ROLE_W': 3, 'NONE': 3, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 1} |
| NGY | 9 | 12.9 | 79.4 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 3} |
| SON | 12 | 95.0 | 14.0 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2, 'NONE': 1} |
| URW | 12 | 27.7 | 5.5 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 7} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 95.1%／正式推薦 42.0%／実購入なし
5. Learning：RESULT署名検証 45／学習状態保存 45／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 45 | 42.2% | 73.3% | 42.2% | 22.2% | 26.7% | 22.2% | 33.3% | 1.73 |
| 正式推薦 | 45 | 35.6% | 57.8% | 57.8% | 82.2% | 100.0% | 62.2% | 28.9% | 1.64 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.2%（無作為9.5%、差+32.8）／P2 平均1.0頭 的中22.2%（無作為9.5%、差+12.8）／P3 平均1.0頭 的中26.7%（無作為9.5%、差+17.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.8%（無作為28.4%、差+29.4）／P2 平均6.0頭 的中82.2%（無作為56.8%、差+25.4）／P3 平均10.69頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.36/40（選択性補正込み）・能力順位 14.73/20（45R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.69/40（選択性補正込み）・能力順位 14.48/20（45R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（10.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）13R・着順まで的中 2R／的中 21R のうち的中赤字 14R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 54.8%（同じ45Rの実績 93.7%）／券種別 EXACTA 35点 PFS 126.3%／TRIFECTA 56点 PFS 90.0%／TRIO 238点 PFS 100.1%（返還 500円・1R、返還後の有効投資 23,300円で PFS 102.3%）／WIDE 62点 PFS 46.9%（返還 100円・1R、返還後の有効投資 6,100円で PFS 47.7%）／WIN 7点 PFS 154.3%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 34.7% 的中赤字 4/6／SOLID 28R PFS 126.7% 的中赤字 10/15／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 44R：実績 95.3% − ミラー 34.4% = Δ 61.0pt（95%区間 -1.9〜157.3、最高1R除き 22.8pt）／市場ミラー対象外 1/45R（2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）45R：PARTIAL 43R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 14R、NO_PRE_RACE_ODDS_TRIFECTA 7R、NO_PRE_RACE_ODDS_TRIO 45R、NO_PRE_RACE_ODDS_WIDE 31R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 35,600円（13.2%）／保護層の資金比率 0.0（45R）／組だけ的中（三連単は外れ）11R・着順まで的中 11R／的中 21R のうち的中赤字 16R／損益分岐の倍率 平均 59.2倍／同じ点数を無作為に選んだ場合の期待PFS 48.6%（同じ45Rの実績 41.4%）／券種別 EXACTA 694点 PFS 49.4%（返還 700円・1R、返還後の有効投資 68,700円で PFS 49.9%）／TRIFECTA 1862点 PFS 31.6%（返還 2,900円・1R、返還後の有効投資 183,300円で PFS 32.1%）／TRIO 144点 PFS 129.9%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 11.4% 的中赤字 7/7／SOLID 28R PFS 61.3% 的中赤字 9/14／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 44R：実績 42.4% − ミラー 25.5% = Δ 16.8pt（95%区間 -12.1〜57.6、最高1R除き 1.6pt）／市場ミラー対象外 1/45R（2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）45R：PARTIAL 33R・UNKNOWN 12R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 45R、NO_PRE_RACE_ODDS_TRIFECTA 45R、NO_PRE_RACE_ODDS_TRIO 12R）
- PAPER 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 25／予算で削除 0／予想で除外 41／未生成・券種なし 69／役割馬の行き先 {'PURCHASED': 135}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 38／予算で削除 12／予想で除外 50／未生成・券種なし 35／役割馬の行き先 {'PURCHASED': 338, 'BUDGET_COMPRESSED': 143}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 26R、2着が P2 役割 8R）：STATIC 8/19（平均3.16位）／STYLE_COND 6/19（平均3.11位） 救済0・喪失2／MARKET_COND 5/19（平均3.68位） 救済1・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 26R／W外 19R、2着が P2 役割 19R）：STATIC 22/26（平均3.42位）／STYLE_COND 22/26（平均3.54位） 救済0・喪失0／MARKET_COND 21/26（平均3.38位） 救済2・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 19 | 108,640 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 16 | 74,010 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 45 | 214,410 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
