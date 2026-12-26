# 地方版 2026-12-26 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 20／PAPER PFS 26.1%／正式推薦 PFS 203.7%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 3, 'NONE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 4 | 0.0 | 3.7 | {'PREDICTION_ROLE_W': 4} |
| MIZ | 11 | 40.7 | 11.8 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4} |
| SAG | 5 | 3.9 | 756.5 | {'NONE': 1, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 25／正式試行 25・発走前送信 25（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 25／Signed FINAL 25／KRS5000 25／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 26.1%／正式推薦 203.7%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 25（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 20 | 5.0% | 50.0% | 5.0% | 10.0% | 0.0% | 5.0% | 15.0% | 1.6 |
| 正式推薦 | 20 | 20.0% | 45.0% | 45.0% | 85.0% | 100.0% | 50.0% | 15.0% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中5.0%（無作為10.0%、差-5.0）／P2 平均1.0頭 的中10.0%（無作為10.0%、差+0.0）／P3 平均1.0頭 的中0.0%（無作為10.0%、差-10.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中45.0%（無作為30.0%、差+15.0）／P2 平均6.0頭 的中85.0%（無作為60.0%、差+25.0）／P3 平均10.2頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 9.75/40（選択性補正込み）・能力順位 13.16/20（20R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.94/40（選択性補正込み）・能力順位 13.47/20（20R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 1R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 45.8%（同じ20Rの実績 24.6%）／券種別 EXACTA 5点 PFS 34.0%／TRIFECTA 8点 PFS 105.0%／TRIO 106点 PFS 22.0%（返還 600円・2R、返還後の有効投資 10,000円で PFS 23.3%）／WIDE 36点 PFS 13.6%（返還 300円・2R、返還後の有効投資 3,300円で PFS 14.8%）／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 15.5% 的中赤字 1/2／SOLID 8R PFS 26.4% 的中赤字 1/1／UNKNOWN 1R PFS 147.1% 的中赤字 0/1／市場ミラーとの差 19R：実績 18.8% − ミラー 46.6% = Δ -27.9pt（95%区間 -89.0〜20.7、最高1R除き -41.4pt）／市場ミラー対象外 1/20R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）20R：PARTIAL 19R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 20R、NO_PRE_RACE_ODDS_WIDE 18R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（20R）／組だけ的中（三連単は外れ）6R・着順まで的中 2R／的中 8R のうち的中赤字 7R／損益分岐の倍率 平均 57.8倍／同じ点数を無作為に選んだ場合の期待PFS 80.6%（同じ20Rの実績 196.2%）／券種別 EXACTA 311点 PFS 238.7%（返還 700円・1R、返還後の有効投資 30,400円で PFS 244.2%）／TRIFECTA 877点 PFS 183.0%（返還 3,600円・1R、返還後の有効投資 84,100円で PFS 190.8%）／TRIO 12点 PFS 60.0%（返還 100円・1R、返還後の有効投資 1,100円で PFS 65.5%）／荒れ度（発走前・1番人気オッズ）MID 11R PFS 346.7% 的中赤字 3/4／SOLID 8R PFS 4.1% 的中赤字 3/3／UNKNOWN 1R PFS 81.3% 的中赤字 1/1／市場ミラーとの差 19R：実績 202.3% − ミラー 36.3% = Δ 166.0pt（95%区間 -59.5〜574.4、最高1R除き -34.1pt）／市場ミラー対象外 1/20R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）20R：PARTIAL 19R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 20R、NO_PRE_RACE_ODDS_TRIFECTA 20R）
- PAPER 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 5／予算で削除 0／予想で除外 18／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 60}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 10／予算で削除 5／予想で除外 27／未生成・券種なし 18／役割馬の行き先 {'BUDGET_COMPRESSED': 48, 'PURCHASED': 156}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 19R、2着が P2 役割 1R）：STATIC 1/1（平均1.0位）／STYLE_COND 1/1（平均1.0位） 救済0・喪失0／MARKET_COND 1/1（平均1.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 11R、2着が P2 役割 6R）：STATIC 6/9（平均4.0位）／STYLE_COND 6/9（平均4.33位） 救済0・喪失0／MARKET_COND 7/8（平均3.62位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 60,250 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 32,510 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 20 | 100,110 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
