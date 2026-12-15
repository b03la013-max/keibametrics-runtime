# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 6／PAPER PFS 7.2%／正式推薦 PFS 223.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 3 | 5.7 | 4.6 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 3 | 8.6 | 441.7 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 10／正式試行 10・発走前送信 10（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 10／Signed FINAL 10／KRS5000 10／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 7.2%／正式推薦 223.1%／実購入なし
5. Learning：RESULT署名検証 6／学習状態保存 6／前Raceの学習状態を結合した正式Race 10（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 6 | 16.7% | 50.0% | 16.7% | 0.0% | 33.3% | 16.7% | 0.0% | 1.33 |
| 正式推薦 | 6 | 33.3% | 50.0% | 50.0% | 83.3% | 100.0% | 50.0% | 16.7% | 1.33 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中16.7%（無作為11.4%、差+5.3）／P2 平均1.0頭 的中0.0%（無作為11.4%、差-11.4）／P3 平均1.0頭 的中33.3%（無作為11.4%、差+21.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為34.2%、差+15.8）／P2 平均6.0頭 的中83.3%（無作為68.4%、差+15.0）／P3 平均9.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.33/40（選択性補正込み）・能力順位 11.72/20（6R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.21/40（選択性補正込み）・能力順位 11.6/20（6R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 7.2倍／同じ点数を無作為に選んだ場合の期待PFS 30.0%（同じ6Rの実績 7.2%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 30点 PFS 0.0%／WIDE 10点 PFS 12.0%／WIN 1点 PFS 190.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 12.7% 的中赤字 1/1／SOLID 3R PFS 5.7% 的中赤字 1/1／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 5R：実績 8.6% − ミラー 98.3% = Δ -89.7pt（95%区間 -156.6〜-23.6、最高1R除き -115.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（6R）／組だけ的中（三連単は外れ）0R・着順まで的中 1R／的中 2R のうち的中赤字 1R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 25.3%（同じ6Rの実績 223.1%）／券種別 EXACTA 80点 PFS 106.2%／TRIFECTA 100点 PFS 316.6%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 0.0% 的中赤字 0/0／SOLID 3R PFS 446.2% 的中赤字 1/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 5R：実績 267.7% − ミラー 33.5% = Δ 234.2pt（95%区間 -71.2〜784.4、最高1R除き -38.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、6R×3券種）：購入 0／予算で削除 0／予想で除外 7／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 18}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、6R×3券種）：購入 3／予算で削除 1／予想で除外 8／未生成・券種なし 6／役割馬の行き先 {'PURCHASED': 36, 'BUDGET_COMPRESSED': 18}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 5R、2着が P2 役割 0R）：STATIC 0/1（平均9.0位）／STYLE_COND 0/1（平均9.0位） 救済0・喪失0／MARKET_COND 0/1（平均10.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 3R、2着が P2 役割 2R）：STATIC 3/3（平均4.67位）／STYLE_COND 3/3（平均4.67位） 救済0・喪失0／MARKET_COND 2/3（平均6.33位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 3 | 9,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 1 | 2,590 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 6 | 14,590 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
