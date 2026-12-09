# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 22／PAPER PFS 31.2%／正式推薦 PFS 61.3%
- 第一失敗：{'NONE': 5, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 2 | 245.7 | 79.8 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 9 | 17.2 | 91.9 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2} |
| NGY | 2 | 0.0 | 60.1 | {'PREDICTION_ROLE_W': 1, 'NONE': 1} |
| SON | 9 | 12.9 | 26.8 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 31.2%／正式推薦 61.3%／実購入なし
5. Learning：RESULT署名検証 22／学習状態保存 22／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 22 | 31.8% | 63.6% | 31.8% | 18.2% | 31.8% | 13.6% | 22.7% | 1.55 |
| 正式推薦 | 22 | 27.3% | 68.2% | 68.2% | 68.2% | 100.0% | 68.2% | 36.4% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.8%（無作為9.7%、差+22.1）／P2 平均1.0頭 的中18.2%（無作為9.7%、差+8.4）／P3 平均1.0頭 的中31.8%（無作為9.7%、差+22.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中68.2%（無作為29.2%、差+39.0）／P2 平均6.0頭 的中68.2%（無作為58.4%、差+9.7）／P3 平均10.45頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.82/40（選択性補正込み）・能力順位 13.51/20（22R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.6/40（選択性補正込み）・能力順位 13.66/20（22R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（9.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 47.9%（同じ22Rの実績 31.2%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 114点 PFS 42.3%／WIDE 32点 PFS 27.2%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 24.4% 的中赤字 3/4／SOLID 3R PFS 93.0% 的中赤字 0/1／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 37.6% − ミラー 30.3% = Δ 7.3pt（95%区間 -30.4〜56.5、最高1R除き -9.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（22R）／組だけ的中（三連単は外れ）3R・着順まで的中 8R／的中 9R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 34.8%（同じ22Rの実績 61.3%）／券種別 EXACTA 330点 PFS 53.5%／TRIFECTA 990点 PFS 63.9%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 72.4% 的中赤字 4/8／SOLID 3R PFS 39.3% 的中赤字 0/1／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 20R：実績 67.4% − ミラー 53.3% = Δ 14.1pt（95%区間 -57.6〜90.8、最高1R除き -9.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 5／予算で削除 0／予想で除外 26／未生成・券種なし 35／役割馬の行き先 {'PURCHASED': 66}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 17／予算で削除 2／予想で除外 26／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 164, 'BUDGET_COMPRESSED': 66}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 15R、2着が P2 役割 1R）：STATIC 1/7（平均4.0位）／STYLE_COND 1/7（平均3.86位） 救済0・喪失0／MARKET_COND 2/6（平均3.83位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 7R、2着が P2 役割 9R）：STATIC 12/15（平均3.93位）／STYLE_COND 12/15（平均3.93位） 救済0・喪失0／MARKET_COND 12/14（平均3.0位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 16,680 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 22 | 94,680 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
