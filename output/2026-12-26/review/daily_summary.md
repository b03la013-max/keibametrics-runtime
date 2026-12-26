# 地方版 2026-12-26 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 36／PAPER PFS 32.0%／正式推薦 PFS 127.5%
- 第一失敗：{'PREDICTION_ROLE_W': 18, 'NONE': 4, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_P2': 6}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 12 | 27.9 | 41.4 | {'PREDICTION_ROLE_W': 7, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3} |
| MIZ | 12 | 37.8 | 10.8 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 5} |
| SAG | 12 | 29.2 | 325.0 | {'NONE': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 32.0%／正式推薦 127.5%／実購入なし
5. Learning：RESULT署名検証 36／学習状態保存 36／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 36 | 13.9% | 47.2% | 13.9% | 5.6% | 2.8% | 5.6% | 16.7% | 1.39 |
| 正式推薦 | 36 | 25.0% | 50.0% | 50.0% | 80.6% | 100.0% | 52.8% | 19.4% | 1.44 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中13.9%（無作為9.8%、差+4.1）／P2 平均1.0頭 的中5.6%（無作為9.8%、差-4.2）／P3 平均1.0頭 的中2.8%（無作為9.8%、差-7.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為29.4%、差+20.6）／P2 平均6.0頭 的中80.6%（無作為58.7%、差+21.8）／P3 平均10.44頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 9.42/40（選択性補正込み）・能力順位 12.88/20（36R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.86/40（選択性補正込み）・能力順位 13.05/20（36R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 1R／的中 8R のうち的中赤字 4R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 42.0%（同じ36Rの実績 30.9%）／券種別 EXACTA 9点 PFS 154.4%／TRIFECTA 8点 PFS 105.0%／TRIO 188点 PFS 25.2%（返還 600円・2R、返還後の有効投資 18,200円で PFS 26.0%）／WIDE 64点 PFS 18.9%（返還 300円・2R、返還後の有効投資 6,100円で PFS 19.8%）／WIN 3点 PFS 76.7%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 35.7% 的中赤字 2/5／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 13R PFS 19.7% 的中赤字 2/2／UNKNOWN 1R PFS 147.1% 的中赤字 0/1／市場ミラーとの差 35R：実績 27.8% − ミラー 52.1% = Δ -24.2pt（95%区間 -71.5〜17.3、最高1R除き -33.1pt）／市場ミラー対象外 1/36R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）36R：PARTIAL 35R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 4R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 36R、NO_PRE_RACE_ODDS_WIDE 32R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（36R）／組だけ的中（三連単は外れ）9R・着順まで的中 5R／的中 14R のうち的中赤字 10R／損益分岐の倍率 平均 58.8倍／同じ点数を無作為に選んだ場合の期待PFS 62.2%（同じ36Rの実績 124.9%）／券種別 EXACTA 552点 PFS 179.9%（返還 700円・1R、返還後の有効投資 54,500円で PFS 182.2%）／TRIFECTA 1550点 PFS 108.9%（返還 3,600円・1R、返還後の有効投資 151,400円で PFS 111.5%）／TRIO 58点 PFS 28.3%（返還 100円・1R、返還後の有効投資 5,700円で PFS 28.8%）／荒れ度（発走前・1番人気オッズ）MID 21R PFS 208.2% 的中赤字 5/9／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 13R PFS 3.5% 的中赤字 4/4／UNKNOWN 1R PFS 81.3% 的中赤字 1/1／市場ミラーとの差 35R：実績 126.1% − ミラー 39.2% = Δ 87.0pt（95%区間 -40.8〜322.4、最高1R除き -21.2pt）／市場ミラー対象外 1/36R（2026-12-26:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）36R：PARTIAL 35R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 36R、NO_PRE_RACE_ODDS_TRIFECTA 36R）
- PAPER 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 9／予算で削除 0／予想で除外 32／未生成・券種なし 67／役割馬の行き先 {'PURCHASED': 108}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 20／予算で削除 9／予想で除外 47／未生成・券種なし 32／役割馬の行き先 {'BUDGET_COMPRESSED': 95, 'PURCHASED': 281}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 31R、2着が P2 役割 1R）：STATIC 1/5（平均2.6位）／STYLE_COND 1/5（平均2.6位） 救済0・喪失0／MARKET_COND 2/5（平均2.8位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 18R、2着が P2 役割 12R）：STATIC 14/18（平均4.11位）／STYLE_COND 13/18（平均4.28位） 救済0・喪失1／MARKET_COND 15/17（平均3.76位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 18 | 102,250 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 44,930 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 36 | 172,530 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
