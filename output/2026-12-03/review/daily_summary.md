# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 6／PAPER PFS 88.8%／正式推薦 PFS 60.1%
- 第一失敗：{'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 3 | 142.3 | 106.4 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1} |
| SON | 3 | 32.9 | 13.7 | {'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 10／正式試行 10・発走前送信 10（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 10／Signed FINAL 10／KRS5000 10／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 88.8%／正式推薦 60.1%／実購入なし
5. Learning：RESULT署名検証 6／学習状態保存 6／前Raceの学習状態を結合した正式Race 10（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 6 | 50.0% | 83.3% | 50.0% | 16.7% | 16.7% | 16.7% | 50.0% | 2.0 |
| 正式推薦 | 6 | 50.0% | 66.7% | 66.7% | 83.3% | 100.0% | 100.0% | 66.7% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為11.2%、差+38.8）／P2 平均1.0頭 的中16.7%（無作為11.2%、差+5.5）／P3 平均1.0頭 的中16.7%（無作為11.2%、差+5.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為33.5%、差+33.2）／P2 平均6.0頭 的中83.3%（無作為67.0%、差+16.3）／P3 平均9.17頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.5/40（選択性補正込み）・能力順位 15.65/20（6R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.3/40（選択性補正込み）・能力順位 14.55/20（6R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 7.2倍／同じ点数を無作為に選んだ場合の期待PFS 18.0%（同じ6Rの実績 88.8%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 30点 PFS 114.0%／WIDE 10点 PFS 24.0%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 154.0% 的中赤字 0/1／SOLID 2R PFS 98.6% 的中赤字 1/2／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 2R：実績 98.6% − ミラー 60.0% = Δ 38.6pt（95%区間 0.0〜77.1、最高1R除き 0.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（6R）／組だけ的中（三連単は外れ）1R・着順まで的中 4R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 11.8%（同じ6Rの実績 60.1%）／券種別 EXACTA 108点 PFS 43.4%／TRIFECTA 252点 PFS 67.2%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 47.8% 的中赤字 2/2／SOLID 2R PFS 73.1% 的中赤字 1/2／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 2R：実績 73.1% − ミラー 8.8% = Δ 64.2pt（95%区間 12.3〜116.2、最高1R除き 12.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、6R×3券種）：購入 3／予算で削除 0／予想で除外 4／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 18}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、6R×3券種）：購入 8／予算で削除 0／予想で除外 4／未生成・券種なし 6／役割馬の行き先 {'PURCHASED': 47, 'BUDGET_COMPRESSED': 8}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 3R、2着が P2 役割 0R）：STATIC 0/3（平均2.67位）／STYLE_COND 0/3（平均2.67位） 救済0・喪失0／MARKET_COND 1/2（平均1.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 2R、2着が P2 役割 3R）：STATIC 3/4（平均3.75位）／STYLE_COND 3/4（平均3.75位） 救済0・喪失0／MARKET_COND 1/1（平均1.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 3 | 10,470 | RECURRING |
| P1:ROLE_W_MISS | P1 | 2 | 9,530 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 6 | 16,470 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
