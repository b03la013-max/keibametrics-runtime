# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 28／PAPER PFS 26.9%／正式推薦 PFS 116.3%
- 第一失敗：{'NONE': 8, 'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 8, 'PREDICTION_ROLE_P2': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 163.8 | 88.6 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 10 | 15.9 | 168.0 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 4 | 0.0 | 53.8 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 11 | 15.7 | 99.7 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 35／正式試行 35・発走前送信 35（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 26.9%／正式推薦 116.3%／実購入なし
5. Learning：RESULT署名検証 28／学習状態保存 28／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 28 | 28.6% | 57.1% | 28.6% | 17.9% | 25.0% | 10.7% | 21.4% | 1.54 |
| 正式推薦 | 28 | 25.0% | 71.4% | 71.4% | 75.0% | 100.0% | 71.4% | 42.9% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.6%（無作為9.6%、差+19.0）／P2 平均1.0頭 的中17.9%（無作為9.6%、差+8.2）／P3 平均1.0頭 的中25.0%（無作為9.6%、差+15.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中71.4%（無作為28.9%、差+42.6）／P2 平均6.0頭 的中75.0%（無作為57.7%、差+17.3）／P3 平均10.57頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.75/40（選択性補正込み）・能力順位 13.57/20（28R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.58/40（選択性補正込み）・能力順位 14.13/20（28R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（10.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 43.7%（同じ28Rの実績 26.9%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 144点 PFS 37.5%／WIDE 42点 PFS 20.7%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 19.1% 的中赤字 3/4／SOLID 4R PFS 73.3% 的中赤字 1/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 26R：実績 31.1% − ミラー 32.4% = Δ -1.3pt（95%区間 -38.0〜36.7、最高1R除き -14.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（28R）／組だけ的中（三連単は外れ）4R・着順まで的中 12R／的中 14R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 32.9%（同じ28Rの実績 116.3%）／券種別 EXACTA 420点 PFS 121.9%／TRIFECTA 1260点 PFS 114.5%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 103.9% 的中赤字 6/12／SOLID 4R PFS 243.1% 的中赤字 0/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 26R：実績 125.3% − ミラー 48.8% = Δ 76.5pt（95%区間 -15.0〜180.8、最高1R除き 45.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 6／予算で削除 0／予想で除外 33／未生成・券種なし 45／役割馬の行き先 {'PURCHASED': 84}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 26／予算で削除 3／予想で除外 28／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 210, 'BUDGET_COMPRESSED': 86}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 20R、2着が P2 役割 1R）：STATIC 1/8（平均3.88位）／STYLE_COND 1/8（平均3.75位） 救済0・喪失0／MARKET_COND 3/7（平均3.43位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 8R、2着が P2 役割 14R）：STATIC 17/20（平均3.65位）／STYLE_COND 17/20（平均3.75位） 救済0・喪失0／MARKET_COND 17/19（平均2.68位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 48,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 22,980 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 28 | 106,980 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
