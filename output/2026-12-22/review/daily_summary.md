# 地方版 2026-12-22 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 43／PAPER PFS 97.8%／正式推薦 PFS 42.6%
- 第一失敗：{'PREDICTION_ROLE_W': 19, 'NONE': 5, 'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_P2': 7}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 11 | 252.6 | 79.6 | {'PREDICTION_ROLE_W': 3, 'NONE': 3, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1} |
| NGY | 8 | 6.8 | 87.8 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 12 | 95.0 | 14.0 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2, 'NONE': 1} |
| URW | 12 | 27.7 | 5.5 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 7} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 46／正式試行 46・発走前送信 46（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 46／Signed FINAL 46／KRS5000 46／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 97.8%／正式推薦 42.6%／実購入なし
5. Learning：RESULT署名検証 44／学習状態保存 44／前Raceの学習状態を結合した正式Race 46（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 43 | 41.9% | 74.4% | 41.9% | 18.6% | 27.9% | 23.3% | 32.6% | 1.74 |
| 正式推薦 | 43 | 37.2% | 55.8% | 55.8% | 81.4% | 100.0% | 60.5% | 30.2% | 1.63 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中41.9%（無作為9.5%、差+32.3）／P2 平均1.0頭 的中18.6%（無作為9.5%、差+9.1）／P3 平均1.0頭 的中27.9%（無作為9.5%、差+18.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.8%（無作為28.5%、差+27.3）／P2 平均6.0頭 的中81.4%（無作為57.1%、差+24.3）／P3 平均10.63頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.19/40（選択性補正込み）・能力順位 14.71/20（43R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.4/40（選択性補正込み）・能力順位 14.39/20（43R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（11.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）12R・着順まで的中 2R／的中 20R のうち的中赤字 13R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 56.7%（同じ43Rの実績 96.3%）／券種別 EXACTA 35点 PFS 126.3%／TRIFECTA 56点 PFS 90.0%／TRIO 226点 PFS 103.8%（返還 500円・1R、返還後の有効投資 22,100円で PFS 106.2%）／WIDE 58点 PFS 48.1%（返還 100円・1R、返還後の有効投資 5,700円で PFS 48.9%）／WIN 7点 PFS 154.3%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 37.4% 的中赤字 4/6／SOLID 27R PFS 128.3% 的中赤字 9/14／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 42R：実績 98.1% − ミラー 34.5% = Δ 63.6pt（95%区間 -1.8〜164.4、最高1R除き 23.8pt）／市場ミラー対象外 1/43R（2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）43R：PARTIAL 41R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 14R、NO_PRE_RACE_ODDS_TRIFECTA 7R、NO_PRE_RACE_ODDS_TRIO 43R、NO_PRE_RACE_ODDS_WIDE 29R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 32,600円（12.6%）／保護層の資金比率 0.0（43R）／組だけ的中（三連単は外れ）10R・着順まで的中 11R／的中 19R のうち的中赤字 14R／損益分岐の倍率 平均 59.2倍／同じ点数を無作為に選んだ場合の期待PFS 50.4%（同じ43Rの実績 42.0%）／券種別 EXACTA 658点 PFS 47.0%（返還 700円・1R、返還後の有効投資 65,100円で PFS 47.5%）／TRIFECTA 1790点 PFS 32.9%（返還 2,900円・1R、返還後の有効投資 176,100円で PFS 33.4%）／TRIO 132点 PFS 141.7%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 9.3% 的中赤字 6/6／SOLID 27R PFS 63.2% 的中赤字 8/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 42R：実績 43.0% − ミラー 26.4% = Δ 16.6pt（95%区間 -13.2〜57.8、最高1R除き 0.6pt）／市場ミラー対象外 1/43R（2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）43R：PARTIAL 32R・UNKNOWN 11R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 43R、NO_PRE_RACE_ODDS_TRIFECTA 43R、NO_PRE_RACE_ODDS_TRIO 11R）
- PAPER 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 24／予算で削除 0／予想で除外 40／未生成・券種なし 65／役割馬の行き先 {'PURCHASED': 129}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 36／予算で削除 10／予想で除外 50／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 325, 'BUDGET_COMPRESSED': 132}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 25R、2着が P2 役割 7R）：STATIC 7/18（平均3.28位）／STYLE_COND 5/18（平均3.22位） 救済0・喪失2／MARKET_COND 4/18（平均3.83位） 救済1・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 24R／W外 19R、2着が P2 役割 17R）：STATIC 20/24（平均3.54位）／STYLE_COND 20/24（平均3.62位） 救済0・喪失0／MARKET_COND 19/24（平均3.54位） 救済2・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 19 | 108,640 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 14 | 65,380 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 43 | 205,780 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
