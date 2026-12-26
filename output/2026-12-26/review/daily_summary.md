# 地方版 2026-12-26 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 33／PAPER PFS 19.4%／正式推薦 PFS 138.2%
- 第一失敗：{'PREDICTION_ROLE_W': 17, 'NONE': 4, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 5}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 10 | 12.5 | 46.5 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2} |
| MIZ | 12 | 37.8 | 10.8 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 5} |
| SAG | 11 | 1.7 | 354.5 | {'NONE': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 19.4%／正式推薦 138.2%／実購入なし
5. Learning：RESULT署名検証 34／学習状態保存 34／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 33 | 9.1% | 45.5% | 9.1% | 6.1% | 3.0% | 3.0% | 15.2% | 1.39 |
| 正式推薦 | 33 | 24.2% | 48.5% | 48.5% | 81.8% | 100.0% | 51.5% | 18.2% | 1.45 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中9.1%（無作為9.9%、差-0.8）／P2 平均1.0頭 的中6.1%（無作為9.9%、差-3.9）／P3 平均1.0頭 的中3.0%（無作為9.9%、差-6.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中48.5%（無作為29.8%、差+18.7）／P2 平均6.0頭 的中81.8%（無作為59.6%、差+22.2）／P3 平均10.27頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 8.97/40（選択性補正込み）・能力順位 12.89/20（33R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.66/40（選択性補正込み）・能力順位 13.03/20（33R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 40.2%（同じ33Rの実績 18.7%）／券種別 EXACTA 7点 PFS 24.3%／TRIFECTA 8点 PFS 105.0%／TRIO 173点 PFS 17.3%（返還 600円・2R、返還後の有効投資 16,700円で PFS 18.0%）／WIDE 60点 PFS 11.0%（返還 300円・2R、返還後の有効投資 5,700円で PFS 11.6%）／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 12.8% 的中赤字 2/3／SOLID 13R PFS 19.7% 的中赤字 2/2／UNKNOWN 1R PFS 147.1% 的中赤字 0/1／市場ミラーとの差 32R：実績 15.0% − ミラー 56.1% = Δ -41.2pt（95%区間 -86.7〜-3.7、最高1R除き -50.0pt）／市場ミラー対象外 1/33R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）33R：PARTIAL 32R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 33R、NO_PRE_RACE_ODDS_WIDE 30R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（33R）／組だけ的中（三連単は外れ）8R・着順まで的中 5R／的中 13R のうち的中赤字 9R／損益分岐の倍率 平均 58.7倍／同じ点数を無作為に選んだ場合の期待PFS 60.4%（同じ33Rの実績 135.2%）／券種別 EXACTA 508点 PFS 193.1%（返還 700円・1R、返還後の有効投資 50,100円で PFS 195.8%）／TRIFECTA 1449点 PFS 116.5%（返還 3,600円・1R、返還後の有効投資 141,300円で PFS 119.5%）／TRIO 23点 PFS 31.3%（返還 100円・1R、返還後の有効投資 2,200円で PFS 32.7%）／荒れ度（発走前・1番人気オッズ）MID 19R PFS 228.2% 的中赤字 4/8／SOLID 13R PFS 3.5% 的中赤字 4/4／UNKNOWN 1R PFS 81.3% 的中赤字 1/1／市場ミラーとの差 32R：実績 136.8% − ミラー 38.1% = Δ 98.8pt（95%区間 -39.4〜353.3、最高1R除き -19.5pt）／市場ミラー対象外 1/33R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）33R：PARTIAL 32R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 33R、NO_PRE_RACE_ODDS_TRIFECTA 33R）
- PAPER 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 7／予算で削除 0／予想で除外 30／未生成・券種なし 62／役割馬の行き先 {'PURCHASED': 99}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 18／予算で削除 8／予想で除外 43／未生成・券種なし 30／役割馬の行き先 {'BUDGET_COMPRESSED': 86, 'PURCHASED': 253}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 30R、2着が P2 役割 1R）：STATIC 1/3（平均2.33位）／STYLE_COND 1/3（平均2.67位） 救済0・喪失0／MARKET_COND 1/3（平均3.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 17R、2着が P2 役割 11R）：STATIC 13/16（平均3.94位）／STYLE_COND 12/16（平均4.12位） 救済0・喪失1／MARKET_COND 13/15（平均3.93位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 17 | 96,250 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 41,070 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 33 | 156,670 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
