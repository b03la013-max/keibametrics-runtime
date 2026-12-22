# 地方版 2026-12-22 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 132.0%／正式推薦 PFS 35.2%
- 第一失敗：{'PREDICTION_ROLE_W': 13, 'NONE': 4, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 5}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 8 | 324.5 | 107.6 | {'PREDICTION_ROLE_W': 2, 'NONE': 3, 'CAPITAL_EFFICIENCY': 3} |
| NGY | 4 | 15.7 | 0.0 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1} |
| SON | 11 | 102.8 | 15.2 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'NONE': 1} |
| URW | 8 | 41.0 | 7.8 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 38／正式試行 38・発走前送信 38（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 38／Signed FINAL 38／KRS5000 38／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 132.0%／正式推薦 35.2%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 38（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 51.6% | 74.2% | 51.6% | 25.8% | 29.0% | 32.3% | 41.9% | 1.87 |
| 正式推薦 | 31 | 45.2% | 58.1% | 58.1% | 80.6% | 100.0% | 64.5% | 32.3% | 1.74 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中51.6%（無作為9.7%、差+42.0）／P2 平均1.0頭 的中25.8%（無作為9.7%、差+16.1）／P3 平均1.0頭 的中29.0%（無作為9.7%、差+19.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.1%（無作為29.0%、差+29.1）／P2 平均6.0頭 的中80.6%（無作為57.9%、差+22.7）／P3 平均10.48頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 19.32/40（選択性補正込み）・能力順位 15.08/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.54/40（選択性補正込み）・能力順位 14.75/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（10.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）11R・着順まで的中 2R／的中 18R のうち的中赤字 11R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 23.2%（同じ31Rの実績 132.0%）／券種別 EXACTA 27点 PFS 163.7%／TRIFECTA 40点 PFS 126.0%／TRIO 162点 PFS 143.6%／WIDE 40点 PFS 62.5%／WIN 6点 PFS 180.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 51.7% 的中赤字 4/6／SOLID 19R PFS 173.7% 的中赤字 7/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 30R：実績 135.4% − ミラー 37.0% = Δ 98.4pt（95%区間 9.3〜242.2、最高1R除き 43.3pt）／市場ミラー対象外 1/31R（2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）31R：PARTIAL 30R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 11R、NO_PRE_RACE_ODDS_TRIFECTA 5R、NO_PRE_RACE_ODDS_TRIO 31R、NO_PRE_RACE_ODDS_WIDE 20R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 22,800円（12.3%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）9R・着順まで的中 8R／的中 15R のうち的中赤字 11R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 32.6%（同じ31Rの実績 35.2%）／券種別 EXACTA 480点 PFS 37.4%／TRIFECTA 1284点 PFS 22.6%／TRIO 96点 PFS 192.8%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 10.4% 的中赤字 5/5／SOLID 19R PFS 51.4% 的中赤字 6/10／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 30R：実績 36.4% − ミラー 31.9% = Δ 4.4pt（95%区間 -18.7〜34.2、最高1R除き -5.0pt）／市場ミラー対象外 1/31R（2026-12-22:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）31R：PARTIAL 23R・UNKNOWN 8R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 31R、NO_PRE_RACE_ODDS_TRIFECTA 31R、NO_PRE_RACE_ODDS_TRIO 8R）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 23／予算で削除 0／予想で除外 24／未生成・券種なし 46／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 28／予算で削除 7／予想で除外 34／未生成・券種なし 24／役割馬の行き先 {'PURCHASED': 233, 'BUDGET_COMPRESSED': 92}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 15R、2着が P2 役割 7R）：STATIC 7/16（平均3.12位）／STYLE_COND 5/16（平均3.12位） 救済0・喪失2／MARKET_COND 4/16（平均3.56位） 救済1・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 13R、2着が P2 役割 13R）：STATIC 15/18（平均3.33位）／STYLE_COND 15/18（平均3.39位） 救済0・喪失0／MARKET_COND 14/18（平均3.67位） 救済1・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 13 | 76,240 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 11 | 50,050 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 146,050 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
