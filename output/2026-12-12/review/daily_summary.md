# 地方版 2026-12-12 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 27.6%／正式推薦 PFS 64.4%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'CAPITAL_EFFICIENCY': 3, 'NONE': 5, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 10 | 25.2 | 95.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3, 'PREDICTION_ROLE_P2': 1} |
| SAG | 11 | 30.1 | 36.0 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 24／正式試行 24・発走前送信 24（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 27.6%／正式推薦 64.4%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 23.8% | 47.6% | 23.8% | 19.0% | 23.8% | 9.5% | 23.8% | 1.52 |
| 正式推薦 | 21 | 14.3% | 47.6% | 47.6% | 66.7% | 100.0% | 47.6% | 23.8% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中23.8%（無作為10.2%、差+13.6）／P2 平均1.0頭 的中19.0%（無作為10.2%、差+8.8）／P3 平均1.0頭 的中23.8%（無作為10.2%、差+13.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中47.6%（無作為30.7%、差+16.9）／P2 平均6.0頭 的中66.7%（無作為61.3%、差+5.3）／P3 平均10.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.14/40（選択性補正込み）・能力順位 13.5/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.97/40（選択性補正込み）・能力順位 13.39/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（9.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 9R のうち的中赤字 7R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 99.0%（同じ21Rの実績 27.6%）／券種別 EXACTA 13点 PFS 38.5%／TRIFECTA 24点 PFS 0.0%／TRIO 111点 PFS 25.7%／WIDE 32点 PFS 48.8%／WIN 2点 PFS 55.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 23.3% 的中赤字 2/3／SOLID 9R PFS 31.7% 的中赤字 5/6／市場ミラーとの差 21R：実績 27.6% − ミラー 261.5% = Δ -233.9pt（95%区間 -559.8〜-35.4、最高1R除き -247.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）1R・着順まで的中 5R／的中 8R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 205.6%（同じ21Rの実績 64.4%）／券種別 EXACTA 252点 PFS 65.5%／TRIFECTA 378点 PFS 63.6%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 38.0% 的中赤字 1/3／SOLID 9R PFS 99.5% 的中赤字 2/5／市場ミラーとの差 21R：実績 64.4% − ミラー 93.5% = Δ -29.2pt（95%区間 -103.9〜59.6、最高1R除き -58.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 6／予算で削除 0／予想で除外 23／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 13／予算で削除 4／予想で除外 26／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 126, 'BUDGET_COMPRESSED': 84}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 16R、2着が P2 役割 2R）：STATIC 2/5（平均3.0位）／STYLE_COND 2/5（平均3.4位） 救済0・喪失0／MARKET_COND 0/5（平均2.8位） 救済0・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 11R、2着が P2 役割 8R）：STATIC 9/10（平均2.8位）／STYLE_COND 9/10（平均2.8位） 救済0・喪失0／MARKET_COND 10/10（平均2.6位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 33,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 5,120 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 44,120 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
