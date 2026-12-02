# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 5／PAPER PFS 92.3%／正式推薦 PFS 14.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 3 | 11.0 | 24.8 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| SON | 2 | 166.5 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 9／正式試行 9・発走前送信 9（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 9／Signed FINAL 9／KRS5000 9／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 92.3%／正式推薦 14.9%／実購入なし
5. Learning：RESULT署名検証 5／学習状態保存 5／前Raceの学習状態を結合した正式Race 9（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 5 | 20.0% | 40.0% | 20.0% | 20.0% | 0.0% | 20.0% | 20.0% | 1.4 |
| 正式推薦 | 5 | 40.0% | 60.0% | 60.0% | 40.0% | 100.0% | 60.0% | 20.0% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中20.0%（無作為11.2%、差+8.8）／P2 平均1.0頭 的中20.0%（無作為11.2%、差+8.8）／P3 平均1.0頭 的中0.0%（無作為11.2%、差-11.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為33.7%、差+26.3）／P2 平均6.0頭 的中40.0%（無作為67.5%、差-27.5）／P3 平均9.2頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.4/40（選択性補正込み）・能力順位 12.48/20（5R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.15/40（選択性補正込み）・能力順位 12.45/20（5R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（13.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 1R／的中 3R のうち的中赤字 2R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 24.0%（同じ5Rの実績 92.3%）／券種別 EXACTA 3点 PFS 150.0%／TRIFECTA 8点 PFS 250.0%／TRIO 25点 PFS 46.8%／WIDE 8点 PFS 55.0%／荒れ度（発走前・1番人気オッズ）SOLID 3R PFS 120.7% 的中赤字 0/1／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 2R：実績 157.4% − ミラー 0.0% = Δ 157.4pt（95%区間 0.0〜226.2、最高1R除き 0.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（5R）／組だけ的中（三連単は外れ）1R・着順まで的中 1R／的中 1R のうち的中赤字 1R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 20.9%（同じ5Rの実績 14.9%）／券種別 EXACTA 93点 PFS 14.6%／TRIFECTA 207点 PFS 15.0%／荒れ度（発走前・1番人気オッズ）SOLID 3R PFS 0.0% 的中赤字 0/0／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 2R：実績 0.0% − ミラー 3.8% = Δ -3.8pt（95%区間 -7.5〜0.0、最高1R除き -7.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、5R×3券種）：購入 3／予算で削除 0／予想で除外 4／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 15}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、5R×3券種）：購入 2／予算で削除 0／予想で除外 8／未生成・券種なし 5／役割馬の行き先 {'PURCHASED': 38, 'BUDGET_COMPRESSED': 8}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 4R、2着が P2 役割 0R）：STATIC 0/1（平均2.0位）／STYLE_COND 0/1（平均2.0位） 救済0・喪失0／MARKET_COND 0/1（平均3.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 2R、2着が P2 役割 1R）：STATIC 2/3（平均4.67位）／STYLE_COND 3/3（平均4.0位） 救済1・喪失0／MARKET_COND 1/1（平均6.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_W_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 1 | 1,540 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 5 | 25,540 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
