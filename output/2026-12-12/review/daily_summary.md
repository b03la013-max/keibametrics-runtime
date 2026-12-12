# 地方版 2026-12-12 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 9／PAPER PFS 16.4%／正式推薦 PFS 82.4%
- 第一失敗：{'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 4 | 18.5 | 141.7 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SAG | 5 | 14.1 | 34.9 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 13／正式試行 13・発走前送信 13（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 13／Signed FINAL 13／KRS5000 13／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 16.4%／正式推薦 82.4%／実購入なし
5. Learning：RESULT署名検証 9／学習状態保存 9／前Raceの学習状態を結合した正式Race 13（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 9 | 11.1% | 33.3% | 11.1% | 33.3% | 33.3% | 11.1% | 22.2% | 1.56 |
| 正式推薦 | 9 | 11.1% | 55.6% | 55.6% | 77.8% | 100.0% | 55.6% | 33.3% | 1.78 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中11.1%（無作為11.0%、差+0.1）／P2 平均1.0頭 的中33.3%（無作為11.0%、差+22.3）／P3 平均1.0頭 的中33.3%（無作為11.0%、差+22.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.6%（無作為33.1%、差+22.5）／P2 平均6.0頭 的中77.8%（無作為66.2%、差+11.6）／P3 平均9.33頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.56/40（選択性補正込み）・能力順位 13.15/20（9R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.28/40（選択性補正込み）・能力順位 13.03/20（9R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（19.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 10.4倍／同じ点数を無作為に選んだ場合の期待PFS 37.4%（同じ9Rの実績 16.4%）／券種別 EXACTA 9点 PFS 55.6%／TRIFECTA 24点 PFS 0.0%／TRIO 49点 PFS 18.0%／WIDE 12点 PFS 13.3%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 14.1% 的中赤字 1/1／SOLID 3R PFS 18.5% 的中赤字 2/2／市場ミラーとの差 9R：実績 16.4% − ミラー 384.7% = Δ -368.3pt（95%区間 -1029.7〜-8.9、最高1R除き -405.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（9R）／組だけ的中（三連単は外れ）0R・着順まで的中 3R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 37.5%（同じ9Rの実績 82.4%）／券種別 EXACTA 108点 PFS 70.2%／TRIFECTA 162点 PFS 90.5%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 11.2% 的中赤字 1/1／SOLID 3R PFS 224.7% 的中赤字 1/3／市場ミラーとの差 9R：実績 82.4% − ミラー 124.2% = Δ -41.8pt（95%区間 -168.7〜132.7、最高1R除き -115.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 3／予算で削除 0／予想で除外 12／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 27}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 7／予算で削除 1／予想で除外 10／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 54, 'BUDGET_COMPRESSED': 30}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 8R、2着が P2 役割 1R）：STATIC 1/1（平均1.0位）／STYLE_COND 1/1（平均1.0位） 救済0・喪失0／MARKET_COND 0/1（平均2.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 4R、2着が P2 役割 4R）：STATIC 4/5（平均2.8位）／STYLE_COND 4/5（平均2.6位） 救済0・喪失0／MARKET_COND 5/5（平均2.4位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 12,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 2 | 3,480 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 9 | 18,480 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
