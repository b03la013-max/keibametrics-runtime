# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 5／PAPER PFS 178.3%／正式推薦 PFS 6.4%
- 第一失敗：{'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 5 | 178.3 | 6.4 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 6／正式試行 6・発走前送信 6（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 6／Signed FINAL 6／KRS5000 6／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 178.3%／正式推薦 6.4%／実購入なし
5. Learning：RESULT署名検証 5／学習状態保存 5／前Raceの学習状態を結合した正式Race 6（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 5 | 80.0% | 80.0% | 80.0% | 60.0% | 0.0% | 40.0% | 60.0% | 2.0 |
| 正式推薦 | 5 | 60.0% | 80.0% | 80.0% | 60.0% | 100.0% | 80.0% | 0.0% | 1.4 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中80.0%（無作為9.1%、差+70.9）／P2 平均1.0頭 的中60.0%（無作為9.1%、差+50.9）／P3 平均1.0頭 的中0.0%（無作為9.1%、差-9.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中80.0%（無作為27.3%、差+52.7）／P2 平均6.0頭 的中60.0%（無作為54.5%、差+5.5）／P3 平均11.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 23.8/40（選択性補正込み）・能力順位 15.96/20（5R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.54/40（選択性補正込み）・能力順位 13.08/20（5R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（22.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）1R・着順まで的中 2R／的中 4R のうち的中赤字 1R／損益分岐の倍率 平均 10.6倍／同じ点数を無作為に選んだ場合の期待PFS 9.5%（同じ5Rの実績 178.3%）／券種別 EXACTA 6点 PFS 180.0%／TRIFECTA 16点 PFS 379.4%／TRIO 25点 PFS 70.8%／WIDE 6点 PFS 88.3%／荒れ度（発走前・1番人気オッズ）SOLID 4R PFS 205.4% 的中赤字 1/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 3R：実績 205.1% − ミラー 42.6% = Δ 162.6pt（95%区間 38.6〜268.8、最高1R除き 88.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（5R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 5.8%（同じ5Rの実績 6.4%）／券種別 EXACTA 67点 PFS 14.3%／TRIFECTA 83点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）SOLID 4R PFS 8.0% 的中赤字 2/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 3R：実績 10.7% − ミラー 39.4% = Δ -28.8pt（95%区間 -86.3〜0.0、最高1R除き -43.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、5R×3券種）：購入 6／予算で削除 0／予想で除外 3／未生成・券種なし 6／役割馬の行き先 {'PURCHASED': 15}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、5R×3券種）：購入 2／予算で削除 3／予想で除外 6／未生成・券種なし 4／役割馬の行き先 {'PURCHASED': 30, 'BUDGET_COMPRESSED': 25}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 1R、2着が P2 役割 3R）：STATIC 3/4（平均1.25位）／STYLE_COND 1/4（平均1.75位） 救済0・喪失2／MARKET_COND 0/3（平均3.33位） 救済0・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 1R、2着が P2 役割 2R）：STATIC 2/4（平均5.75位）／STYLE_COND 2/4（平均5.75位） 救済0・喪失0／MARKET_COND 3/3（平均3.33位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 2 | 5,040 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_W_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 5 | 14,040 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
