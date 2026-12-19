# 地方版 2026-12-19 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 22／PAPER PFS 81.7%／正式推薦 PFS 56.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 8, 'NONE': 2, 'PREDICTION_ROLE_P2': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 11 | 98.2 | 87.0 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| SAG | 11 | 67.0 | 25.3 | {'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 23R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 81.7%／正式推薦 56.6%／実購入なし
5. Learning：RESULT署名検証 23／学習状態保存 23／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 22 | 31.8% | 63.6% | 31.8% | 13.6% | 18.2% | 18.2% | 27.3% | 1.55 |
| 正式推薦 | 22 | 22.7% | 63.6% | 63.6% | 81.8% | 100.0% | 63.6% | 31.8% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.8%（無作為9.7%、差+22.1）／P2 平均1.0頭 的中13.6%（無作為9.7%、差+3.9）／P3 平均1.0頭 的中18.2%（無作為9.7%、差+8.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為29.1%、差+34.6）／P2 平均6.0頭 的中81.8%（無作為58.1%、差+23.7）／P3 平均10.5頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.55/40（選択性補正込み）・能力順位 13.91/20（22R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.5/40（選択性補正込み）・能力順位 13.67/20（22R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 1R／的中 9R のうち的中赤字 4R／損益分岐の倍率 平均 7.7倍／同じ点数を無作為に選んだ場合の期待PFS 36.4%（同じ22Rの実績 81.7%）／券種別 EXACTA 13点 PFS 14.6%／TRIFECTA 8点 PFS 358.8%／TRIO 112点 PFS 69.6%／WIDE 32点 PFS 80.3%／WIN 5点 PFS 94.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 41.0% 的中赤字 3/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 161.2% 的中赤字 1/3／市場ミラーとの差 22R：実績 81.7% − ミラー 31.2% = Δ 50.5pt（95%区間 -19.0〜129.7、最高1R除き 21.8pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）22R：PARTIAL 22R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 22R、NO_PRE_RACE_ODDS_WIDE 16R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（22R）／組だけ的中（三連単は外れ）4R・着順まで的中 7R／的中 11R のうち的中赤字 9R／損益分岐の倍率 平均 59.2倍／同じ点数を無作為に選んだ場合の期待PFS 39.6%（同じ22Rの実績 55.9%）／券種別 EXACTA 330点 PFS 45.8%（返還 300円・1R、返還後の有効投資 32,700円で PFS 46.2%）／TRIFECTA 990点 PFS 59.2%（返還 1,400円・1R、返還後の有効投資 97,600円で PFS 60.1%）／荒れ度（発走前・1番人気オッズ）MID 14R PFS 44.0% 的中赤字 6/7／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 91.4% 的中赤字 3/4／市場ミラーとの差 22R：実績 55.9% − ミラー 47.3% = Δ 8.6pt（95%区間 -40.4〜68.6、最高1R除き -10.7pt）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）22R：PARTIAL 22R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 22R、NO_PRE_RACE_ODDS_TRIFECTA 22R）
- PAPER 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 8／予算で削除 0／予想で除外 21／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 66}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 17／予算で削除 3／予想で除外 24／未生成・券種なし 22／役割馬の行き先 {'BUDGET_COMPRESSED': 65, 'PURCHASED': 166}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 15R、2着が P2 役割 1R）：STATIC 1/7（平均4.29位）／STYLE_COND 1/7（平均4.43位） 救済0・喪失0／MARKET_COND 2/7（平均3.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 8R、2着が P2 役割 10R）：STATIC 11/14（平均3.86位）／STYLE_COND 11/14（平均4.0位） 救済0・喪失0／MARKET_COND 14/14（平均3.07位） 救済3・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 24,720 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 48,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 18,460 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 22 | 90,720 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
