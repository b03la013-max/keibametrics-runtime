# 地方版 2026-12-12 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 14／PAPER PFS 19.5%／正式推薦 PFS 53.0%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 7 | 25.7 | 81.0 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SAG | 7 | 12.5 | 25.0 | {'PREDICTION_ROLE_W': 4, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 18／正式試行 18・発走前送信 18（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 19.5%／正式推薦 53.0%／実購入なし
5. Learning：RESULT署名検証 14／学習状態保存 14／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 14 | 14.3% | 35.7% | 14.3% | 21.4% | 28.6% | 14.3% | 21.4% | 1.5 |
| 正式推薦 | 14 | 14.3% | 42.9% | 42.9% | 64.3% | 100.0% | 42.9% | 21.4% | 1.71 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中14.3%（無作為10.6%、差+3.7）／P2 平均1.0頭 的中21.4%（無作為10.6%、差+10.9）／P3 平均1.0頭 的中28.6%（無作為10.6%、差+18.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中42.9%（無作為31.7%、差+11.2）／P2 平均6.0頭 的中64.3%（無作為63.3%、差+0.9）／P3 平均9.71頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.21/40（選択性補正込み）・能力順位 12.83/20（14R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.03/40（選択性補正込み）・能力順位 12.92/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（13.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 5R のうち的中赤字 4R／損益分岐の倍率 平均 9.4倍／同じ点数を無作為に選んだ場合の期待PFS 119.6%（同じ14Rの実績 19.5%）／券種別 EXACTA 13点 PFS 38.5%／TRIFECTA 24点 PFS 0.0%／TRIO 74点 PFS 21.9%／WIDE 18点 PFS 18.3%／WIN 2点 PFS 55.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 23.3% 的中赤字 1/2／SOLID 5R PFS 15.6% 的中赤字 3/3／市場ミラーとの差 14R：実績 19.5% − ミラー 306.7% = Δ -287.2pt（95%区間 -737.4〜-19.3、最高1R除き -303.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）1R・着順まで的中 3R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 290.5%（同じ14Rの実績 53.0%）／券種別 EXACTA 168点 PFS 45.1%／TRIFECTA 252点 PFS 58.2%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 7.5% 的中赤字 1/1／SOLID 5R PFS 134.8% 的中赤字 1/3／市場ミラーとの差 14R：実績 53.0% − ミラー 86.5% = Δ -33.6pt（95%区間 -116.5〜78.7、最高1R除き -78.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 4／予算で削除 0／予想で除外 18／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 42}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 7／予算で削除 2／予想で除外 20／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 84, 'BUDGET_COMPRESSED': 52}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 12R、2着が P2 役割 1R）：STATIC 1/2（平均3.0位）／STYLE_COND 1/2（平均3.5位） 救済0・喪失0／MARKET_COND 0/2（平均2.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 8R、2着が P2 役割 4R）：STATIC 5/6（平均3.33位）／STYLE_COND 5/6（平均3.17位） 救済0・喪失0／MARKET_COND 6/6（平均2.33位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 24,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 2 | 3,480 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 14 | 33,480 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
