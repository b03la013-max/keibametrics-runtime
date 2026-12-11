# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 22.1%／正式推薦 PFS 248.6%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 5, 'NONE': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 2 | 40.7 | 3.2 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| KNZ | 2 | 41.3 | 95.8 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| NGY | 6 | 15.3 | 181.3 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 3} |
| SON | 9 | 17.6 | 382.0 | {'PREDICTION_ROLE_W': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 26／正式試行 26・発走前送信 26（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 26／Signed FINAL 26／KRS5000 26／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 22.1%／正式推薦 248.6%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 26（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 26.3% | 63.2% | 26.3% | 26.3% | 10.5% | 10.5% | 15.8% | 1.68 |
| 正式推薦 | 19 | 36.8% | 57.9% | 57.9% | 89.5% | 100.0% | 57.9% | 26.3% | 1.79 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.3%（無作為10.2%、差+16.1）／P2 平均1.0頭 的中26.3%（無作為10.2%、差+16.1）／P3 平均1.0頭 的中10.5%（無作為10.2%、差+0.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.9%（無作為30.7%、差+27.2）／P2 平均6.0頭 的中89.5%（無作為61.4%、差+28.1）／P3 平均10.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.11/40（選択性補正込み）・能力順位 14.64/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.93/40（選択性補正込み）・能力順位 14.51/20（19R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（14.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 8R のうち的中赤字 7R／損益分岐の倍率 平均 9.0倍／同じ点数を無作為に選んだ場合の期待PFS 21.1%（同じ19Rの実績 22.1%）／券種別 EXACTA 16点 PFS 25.6%／TRIFECTA 32点 PFS 0.0%／TRIO 95点 PFS 10.9%／WIDE 26点 PFS 89.6%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 0.0% 的中赤字 0/0／SOLID 12R PFS 33.8% 的中赤字 7/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 18R：実績 24.4% − ミラー 40.4% = Δ -16.0pt（95%区間 -53.7〜17.9、最高1R除き -24.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（19R）／組だけ的中（三連単は外れ）1R・着順まで的中 5R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 39.1%（同じ19Rの実績 248.6%）／券種別 EXACTA 228点 PFS 209.8%／TRIFECTA 342点 PFS 274.5%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 46.5% 的中赤字 1/2／SOLID 12R PFS 370.4% 的中赤字 4/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 18R：実績 262.4% − ミラー 83.2% = Δ 179.3pt（95%区間 -93.1〜590.7、最高1R除き -8.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 4／予算で削除 0／予想で除外 25／未生成・券種なし 28／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 14／予算で削除 5／予想で除外 20／未生成・券種なし 18／役割馬の行き先 {'BUDGET_COMPRESSED': 76, 'PURCHASED': 114}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 14R、2着が P2 役割 1R）：STATIC 1/5（平均4.2位）／STYLE_COND 1/5（平均3.8位） 救済0・喪失0／MARKET_COND 3/5（平均3.4位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 8R、2着が P2 役割 9R）：STATIC 10/11（平均3.27位）／STYLE_COND 10/11（平均3.45位） 救済0・喪失0／MARKET_COND 10/11（平均3.36位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 24,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 10,670 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 40,670 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 2,810 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
