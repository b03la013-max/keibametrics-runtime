# 地方版 2026-12-13 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 32／PAPER PFS 52.8%／正式推薦 PFS 80.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_W': 11, 'NONE': 9, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 61.8 | 75.6 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 2, 'NONE': 2} |
| KOC | 12 | 80.1 | 82.1 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'NONE': 3} |
| SAG | 11 | 13.9 | 82.1 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 3, 'NONE': 4, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 52.8%／正式推薦 80.2%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 32 | 43.8% | 65.6% | 43.8% | 15.6% | 12.5% | 12.5% | 31.2% | 1.69 |
| 正式推薦 | 32 | 34.4% | 65.6% | 65.6% | 93.8% | 100.0% | 65.6% | 31.2% | 1.81 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中43.8%（無作為10.6%、差+33.2）／P2 平均1.0頭 的中15.6%（無作為10.6%、差+5.0）／P3 平均1.0頭 的中12.5%（無作為10.6%、差+1.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.6%（無作為31.8%、差+33.9）／P2 平均6.0頭 的中93.8%（無作為63.5%、差+30.2）／P3 平均9.75頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.91/40（選択性補正込み）・能力順位 14.54/20（32R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.62/40（選択性補正込み）・能力順位 14.56/20（32R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（10.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 4R／的中 14R のうち的中赤字 8R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 29.1%（同じ32Rの実績 52.8%）／券種別 EXACTA 17点 PFS 104.7%／TRIFECTA 40点 PFS 111.5%／TRIO 164点 PFS 37.8%／WIDE 52点 PFS 39.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 14.7% 的中赤字 1/2／OPEN 2R PFS 95.6% 的中赤字 0/1／SOLID 17R PFS 70.5% 的中赤字 7/11／市場ミラーとの差 32R：実績 52.8% − ミラー 46.2% = Δ 6.6pt（95%区間 -32.2〜45.6、最高1R除き -9.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（32R）／組だけ的中（三連単は外れ）3R・着順まで的中 10R／的中 19R のうち的中赤字 10R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 23.7%（同じ32Rの実績 80.2%）／券種別 EXACTA 415点 PFS 104.0%／TRIFECTA 545点 PFS 62.1%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 39.9% 的中赤字 5/6／OPEN 2R PFS 404.5% 的中赤字 0/2／SOLID 17R PFS 72.9% 的中赤字 5/11／市場ミラーとの差 32R：実績 80.2% − ミラー 32.4% = Δ 47.9pt（95%区間 3.2〜103.1、最高1R除き 29.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 18／予算で削除 0／予想で除外 25／未生成・券種なし 53／役割馬の行き先 {'PURCHASED': 96}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 29／予算で削除 9／予想で除外 26／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 196, 'BUDGET_COMPRESSED': 116}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 18R、2着が P2 役割 4R）：STATIC 4/14（平均3.29位）／STYLE_COND 6/14（平均3.29位） 救済2・喪失0／MARKET_COND 4/14（平均2.64位） 救済3・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 11R、2着が P2 役割 19R）：STATIC 19/21（平均3.05位）／STYLE_COND 19/21（平均3.14位） 救済0・喪失0／MARKET_COND 18/21（平均2.86位） 救済2・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 33,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 17,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 32 | 56,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
