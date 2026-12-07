# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 32／PAPER PFS 75.9%／正式推薦 PFS 27.4%
- 第一失敗：{'PREDICTION_ROLE_P2': 11, 'NONE': 2, 'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 11}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 6 | 209.3 | 39.4 | {'PREDICTION_ROLE_P2': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 12 | 86.3 | 35.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| NGY | 7 | 3.5 | 9.0 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2} |
| SAG | 7 | 20.0 | 20.6 | {'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 38／正式試行 38・発走前送信 38（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 38／Signed FINAL 38／KRS5000 38／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 75.9%／正式推薦 27.4%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 38（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 32 | 31.2% | 65.6% | 31.2% | 9.4% | 15.6% | 9.4% | 28.1% | 1.69 |
| 正式推薦 | 32 | 37.5% | 75.0% | 75.0% | 62.5% | 100.0% | 84.4% | 25.0% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.2%（無作為9.3%、差+21.9）／P2 平均1.0頭 的中9.4%（無作為9.3%、差+0.0）／P3 平均1.0頭 的中15.6%（無作為9.3%、差+6.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中75.0%（無作為28.0%、差+47.0）／P2 平均6.0頭 的中62.5%（無作為56.0%、差+6.5）／P3 平均10.81頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.66/40（選択性補正込み）・能力順位 14.49/20（32R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.08/40（選択性補正込み）・能力順位 14.18/20（32R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 0R／的中 14R のうち的中赤字 8R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 63.7%（同じ32Rの実績 73.8%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 162点 PFS 83.5%／WIDE 52点 PFS 96.7%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 99.8% 的中赤字 3/7／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 14R PFS 54.9% 的中赤字 5/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 31R：実績 75.9% − ミラー 111.8% = Δ -35.9pt（95%区間 -174.1〜74.9、最高1R除き -68.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（32R）／組だけ的中（三連単は外れ）8R・着順まで的中 8R／的中 16R のうち的中赤字 14R／損益分岐の倍率 平均 58.8倍／同じ点数を無作為に選んだ場合の期待PFS 47.5%（同じ32Rの実績 26.8%）／券種別 EXACTA 543点 PFS 30.7%／TRIFECTA 1377点 PFS 25.3%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 21.4% 的中赤字 5/6／OPEN 1R PFS 52.9% 的中赤字 1/1／SOLID 14R PFS 35.5% 的中赤字 8/9／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 31R：実績 27.7% − ミラー 55.3% = Δ -27.7pt（95%区間 -62.2〜-0.3、最高1R除き -28.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 9／予算で削除 0／予想で除外 32／未生成・券種なし 55／役割馬の行き先 {'PURCHASED': 96}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 22／予算で削除 8／予想で除外 35／未生成・券種なし 31／役割馬の行き先 {'PURCHASED': 244, 'BUDGET_COMPRESSED': 102}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 22R、2着が P2 役割 1R）：STATIC 1/10（平均3.8位）／STYLE_COND 1/10（平均4.0位） 救済0・喪失0／MARKET_COND 4/10（平均2.8位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 24R／W外 8R、2着が P2 役割 13R）：STATIC 18/24（平均4.21位）／STYLE_COND 17/24（平均4.17位） 救済1・喪失2／MARKET_COND 20/23（平均3.0位） 救済4・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 50,310 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 11 | 66,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 34,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 32 | 146,310 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
