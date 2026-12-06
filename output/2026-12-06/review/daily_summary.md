# 地方版 2026-12-06 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 4／PAPER PFS 0.0%／正式推薦 PFS 17.3%
- 第一失敗：{'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 2 | 0.0 | 4.2 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| SAG | 2 | 0.0 | 30.5 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 23R／PAPER発走前送信 8／正式試行 8・発走前送信 8（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 8／Signed FINAL 8／KRS5000 8／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 0.0%／正式推薦 17.3%／実購入なし
5. Learning：RESULT署名検証 4／学習状態保存 4／前Raceの学習状態を結合した正式Race 8（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 4 | 50.0% | 50.0% | 50.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.5 |
| 正式推薦 | 4 | 25.0% | 50.0% | 50.0% | 75.0% | 100.0% | 100.0% | 0.0% | 1.0 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為9.9%、差+40.1）／P2 平均1.0頭 的中0.0%（無作為9.9%、差-9.9）／P3 平均1.0頭 的中0.0%（無作為9.9%、差-9.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為29.8%、差+20.2）／P2 平均6.0頭 的中75.0%（無作為59.7%、差+15.3）／P3 平均10.25頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 8.0/40（選択性補正込み）・能力順位 11.48/20（4R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.73/40（選択性補正込み）・能力順位 10.38/20（4R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 0R のうち的中赤字 0R／損益分岐の倍率 平均 7.0倍／同じ点数を無作為に選んだ場合の期待PFS 41.6%（同じ4Rの実績 0.0%）／券種別 TRIO 20点 PFS 0.0%／WIDE 8点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 0.0% 的中赤字 0/0／SOLID 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 4R：実績 0.0% − ミラー 37.1% = Δ -37.1pt（95%区間 -93.2〜0.0、最高1R除き -41.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（4R）／組だけ的中（三連単は外れ）1R・着順まで的中 0R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 33.0%（同じ4Rの実績 17.3%）／券種別 EXACTA 75点 PFS 55.5%／TRIFECTA 165点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 20.3% 的中赤字 1/1／SOLID 1R PFS 8.3% 的中赤字 1/1／市場ミラーとの差 4R：実績 17.3% − ミラー 122.2% = Δ -104.9pt（95%区間 -151.5〜-34.1、最高1R除き -99.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、4R×3券種）：購入 0／予算で削除 0／予想で除外 4／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 12}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、4R×3券種）：購入 2／予算で削除 2／予想で除外 5／未生成・券種なし 3／役割馬の行き先 {'PURCHASED': 33, 'BUDGET_COMPRESSED': 8}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 2R、2着が P2 役割 0R）：STATIC 0/2（平均6.5位）／STYLE_COND 0/2（平均6.0位） 救済0・喪失0／MARKET_COND 0/2（平均2.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 2R、2着が P2 役割 1R）：STATIC 1/2（平均6.5位）／STYLE_COND 1/2（平均6.5位） 救済0・喪失0／MARKET_COND 2/2（平均2.0位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 2 | 11,500 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 2 | 7,840 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 4 | 19,840 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
