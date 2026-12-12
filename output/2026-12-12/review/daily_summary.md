# 地方版 2026-12-12 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 22／PAPER PFS 26.6%／正式推薦 PFS 61.4%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 3, 'NONE': 5, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 11 | 23.4 | 86.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3, 'PREDICTION_ROLE_P2': 1} |
| SAG | 11 | 30.1 | 36.0 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 24／正式試行 24・発走前送信 24（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 26.6%／正式推薦 61.4%／実購入なし
5. Learning：RESULT署名検証 22／学習状態保存 22／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 22 | 27.3% | 50.0% | 27.3% | 18.2% | 22.7% | 9.1% | 22.7% | 1.55 |
| 正式推薦 | 22 | 13.6% | 45.5% | 45.5% | 68.2% | 100.0% | 45.5% | 22.7% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.3%（無作為10.2%、差+17.1）／P2 平均1.0頭 的中18.2%（無作為10.2%、差+8.0）／P3 平均1.0頭 的中22.7%（無作為10.2%、差+12.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中45.5%（無作為30.5%、差+14.9）／P2 平均6.0頭 的中68.2%（無作為61.0%、差+7.1）／P3 平均10.05頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.45/40（選択性補正込み）・能力順位 13.53/20（22R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.81/40（選択性補正込み）・能力順位 13.19/20（22R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（9.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 9R のうち的中赤字 7R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 96.8%（同じ22Rの実績 26.6%）／券種別 EXACTA 13点 PFS 38.5%／TRIFECTA 24点 PFS 0.0%／TRIO 116点 PFS 24.6%／WIDE 34点 PFS 45.9%／WIN 2点 PFS 55.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 23.3% 的中赤字 2/3／SOLID 10R PFS 29.5% 的中赤字 5/6／市場ミラーとの差 22R：実績 26.6% − ミラー 251.8% = Δ -225.2pt（95%区間 -541.2〜-31.0、最高1R除き -238.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（22R）／組だけ的中（三連単は外れ）1R・着順まで的中 5R／的中 8R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 196.7%（同じ22Rの実績 61.4%）／券種別 EXACTA 265点 PFS 62.3%／TRIFECTA 395点 PFS 60.9%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 38.0% 的中赤字 1/3／SOLID 10R PFS 89.6% 的中赤字 2/5／市場ミラーとの差 22R：実績 61.4% − ミラー 91.3% = Δ -29.8pt（95%区間 -100.8〜52.6、最高1R除き -57.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 6／予算で削除 0／予想で除外 24／未生成・券種なし 36／役割馬の行き先 {'PURCHASED': 66}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 13／予算で削除 4／予想で除外 28／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 132, 'BUDGET_COMPRESSED': 89}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 16R、2着が P2 役割 2R）：STATIC 2/6（平均2.83位）／STYLE_COND 2/6（平均3.17位） 救済0・喪失0／MARKET_COND 0/6（平均3.17位） 救済0・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 12R、2着が P2 役割 8R）：STATIC 9/10（平均2.8位）／STYLE_COND 9/10（平均2.8位） 救済0・喪失0／MARKET_COND 10/10（平均2.6位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 12 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 5,120 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 22 | 47,120 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
