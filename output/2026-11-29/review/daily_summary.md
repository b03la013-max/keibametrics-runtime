# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 7／PAPER PFS 0.0%／正式推薦 PFS 6.5%
- 第一失敗：{'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 2 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 5 | 0.0 | 9.1 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 11／正式試行 11・発走前送信 11／本人確認 0
2. 計算完走：Full29 11／Signed FINAL 11／KRS5000 11／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 0.0%／正式推薦 6.5%／実購入なし
5. Learning：RESULT署名検証 7／学習状態保存 7／前Raceの学習状態を結合した正式Race 11（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '100R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 7 | 14.3% | 42.9% | 14.3% | 0.0% | 14.3% | 0.0% | 0.0% | 1.14 |
| 正式推薦 | 7 | 0.0% | 28.6% | 28.6% | 57.1% | 100.0% | 100.0% | 0.0% | 0.86 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中14.3%（無作為9.7%、差+4.6）／P2 平均1.0頭 的中0.0%（無作為9.7%、差-9.7）／P3 平均1.0頭 的中14.3%（無作為9.7%、差+4.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中28.6%（無作為29.1%、差-0.5）／P2 平均6.0頭 的中57.1%（無作為58.1%、差-1.0）／P3 平均10.43頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 8.29/40（選択性補正込み）・能力順位 12.4/20（7R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.23/40（選択性補正込み）・能力順位 10.18/20（7R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 0R のうち的中赤字 0R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 40.5%（同じ7Rの実績 0.0%）／券種別 TRIO 37点 PFS 0.0%／WIDE 14点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 0.0% 的中赤字 0/0／SOLID 4R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 7R：実績 0.0% − ミラー 44.7% = Δ -44.7pt（95%区間 -74.9〜-14.0、最高1R除き -42.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（7R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 27.4%（同じ7Rの実績 6.5%）／券種別 EXACTA 132点 PFS 20.8%／TRIFECTA 288点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 13.2% 的中赤字 1/1／SOLID 4R PFS 1.5% 的中赤字 1/1／市場ミラーとの差 7R：実績 6.5% − ミラー 17.7% = Δ -11.1pt（95%区間 -40.2〜11.3、最高1R除き -19.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 0／予算で削除 0／予想で除外 7／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 21}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 2／予算で削除 1／予想で除外 11／未生成・券種なし 7／役割馬の行き先 {'PURCHASED': 57, 'BUDGET_COMPRESSED': 16}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 6R、2着が P2 役割 0R）：STATIC 0/1（平均7.0位）／STYLE_COND 0/1（平均7.0位） 救済0・喪失0／MARKET_COND 0/1（平均7.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 5R、2着が P2 役割 1R）：STATIC 2/2（平均4.5位）／STYLE_COND 1/2（平均5.0位） 救済0・喪失1／MARKET_COND 2/2（平均5.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 5 | 29,640 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 2 | 9,260 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 7 | 39,260 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
