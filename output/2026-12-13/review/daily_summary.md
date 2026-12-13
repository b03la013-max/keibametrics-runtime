# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 31／PAPER PFS 48.5%／正式推薦 PFS 76.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_W': 11, 'NONE': 8, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 61.8 | 75.6 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 2, 'NONE': 2} |
| KOC | 11 | 69.2 | 71.5 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| SAG | 11 | 13.9 | 82.1 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 3, 'NONE': 4, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 48.5%／正式推薦 76.4%／実購入なし
5. Learning：RESULT署名検証 31／学習状態保存 31／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 31 | 41.9% | 64.5% | 41.9% | 16.1% | 12.9% | 12.9% | 29.0% | 1.68 |
| 正式推薦 | 31 | 35.5% | 64.5% | 64.5% | 93.5% | 100.0% | 64.5% | 29.0% | 1.77 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中41.9%（無作為10.7%、差+31.3）／P2 平均1.0頭 的中16.1%（無作為10.7%、差+5.5）／P3 平均1.0頭 的中12.9%（無作為10.7%、差+2.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.5%（無作為32.0%、差+32.5）／P2 平均6.0頭 的中93.5%（無作為63.9%、差+29.6）／P3 平均9.68頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.71/40（選択性補正込み）・能力順位 14.44/20（31R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.37/40（選択性補正込み）・能力順位 14.44/20（31R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（11.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 4R／的中 13R のうち的中赤字 8R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 29.6%（同じ31Rの実績 48.5%）／券種別 EXACTA 17点 PFS 104.7%／TRIFECTA 40点 PFS 111.5%／TRIO 159点 PFS 31.0%／WIDE 50点 PFS 35.4%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 14.7% 的中赤字 1/2／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 17R PFS 70.5% 的中赤字 7/11／市場ミラーとの差 31R：実績 48.5% − ミラー 47.4% = Δ 1.1pt（95%区間 -37.7〜39.0、最高1R除き -15.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（31R）／組だけ的中（三連単は外れ）3R・着順まで的中 9R／的中 18R のうち的中赤字 10R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 24.3%（同じ31Rの実績 76.4%）／券種別 EXACTA 402点 PFS 104.5%／TRIFECTA 528点 PFS 55.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 39.9% 的中赤字 5/6／OPEN 1R PFS 610.3% 的中赤字 0/1／SOLID 17R PFS 72.9% 的中赤字 5/11／市場ミラーとの差 31R：実績 76.4% − ミラー 33.4% = Δ 43.0pt（95%区間 -2.8〜100.2、最高1R除き 24.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 17／予算で削除 0／予想で除外 25／未生成・券種なし 51／役割馬の行き先 {'PURCHASED': 93}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、31R×3券種）：購入 27／予算で削除 9／予想で除外 26／未生成・券種なし 31／役割馬の行き先 {'PURCHASED': 190, 'BUDGET_COMPRESSED': 110}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 18R、2着が P2 役割 4R）：STATIC 4/13（平均3.23位）／STYLE_COND 6/13（平均3.23位） 救済2・喪失0／MARKET_COND 4/13（平均2.62位） 救済3・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 11R、2着が P2 役割 18R）：STATIC 18/20（平均3.15位）／STYLE_COND 18/20（平均3.25位） 救済0・喪失0／MARKET_COND 17/20（平均2.85位） 救済2・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 33,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 17,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 31 | 56,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
