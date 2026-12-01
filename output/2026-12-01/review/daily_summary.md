# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 23／PAPER PFS 123.8%／正式推薦 PFS 49.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_W': 9, 'NONE': 1, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 6 | 98.0 | 15.4 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 4} |
| MIZ | 11 | 190.4 | 74.0 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 3} |
| OHI | 6 | 27.5 | 40.3 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 28／正式試行 28・発走前送信 28／本人確認 0
2. 計算完走：Full29 28／Signed FINAL 28／KRS5000 28／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 123.8%／正式推薦 49.9%／実購入なし
5. Learning：RESULT署名検証 23／学習状態保存 23／前Raceの学習状態を結合した正式Race 28（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 23 | 30.4% | 60.9% | 30.4% | 13.0% | 8.7% | 13.0% | 26.1% | 1.48 |
| 正式推薦 | 23 | 39.1% | 60.9% | 60.9% | 82.6% | 100.0% | 82.6% | 21.7% | 1.35 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.4%（無作為9.7%、差+20.7）／P2 平均1.0頭 的中13.0%（無作為9.7%、差+3.4）／P3 平均1.0頭 的中8.7%（無作為9.7%、差-1.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.9%（無作為29.1%、差+31.8）／P2 平均6.0頭 的中82.6%（無作為58.1%、差+24.5）／P3 平均10.61頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.91/40（選択性補正込み）・能力順位 13.68/20（23R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.84/40（選択性補正込み）・能力順位 12.94/20（23R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（14.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 9.0倍／同じ点数を無作為に選んだ場合の期待PFS 38.9%（同じ23Rの実績 123.8%）／券種別 EXACTA 15点 PFS 94.0%／TRIFECTA 40点 PFS 123.0%／TRIO 117点 PFS 157.5%／WIDE 36点 PFS 27.5%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 206.8% 的中赤字 2/4／SOLID 14R PFS 78.0% 的中赤字 5/7／市場ミラーとの差 23R：実績 123.8% − ミラー 74.0% = Δ 49.8pt（95%区間 -76.4〜210.3、最高1R除き -13.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（23R）／組だけ的中（三連単は外れ）6R・着順まで的中 5R／的中 16R のうち的中赤字 14R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 36.3%（同じ23Rの実績 49.9%）／券種別 EXACTA 435点 PFS 64.6%／TRIFECTA 945点 PFS 43.1%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 18.0% 的中赤字 6/6／SOLID 14R PFS 70.4% 的中赤字 8/10／市場ミラーとの差 23R：実績 49.9% − ミラー 37.9% = Δ 11.9pt（95%区間 -30.4〜59.3、最高1R除き -6.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 11／予算で削除 0／予想で除外 22／未生成・券種なし 36／役割馬の行き先 {'PURCHASED': 69}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 21／予算で削除 10／予想で除外 16／未生成・券種なし 22／役割馬の行き先 {'BUDGET_COMPRESSED': 63, 'PURCHASED': 181}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 16R、2着が P2 役割 2R）：STATIC 2/7（平均1.86位）／STYLE_COND 2/7（平均2.14位） 救済0・喪失0／MARKET_COND 4/7（平均2.57位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 9R、2着が P2 役割 13R）：STATIC 14/14（平均2.86位）／STYLE_COND 14/14（平均2.86位） 救済0・喪失0／MARKET_COND 13/14（平均2.5位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 57,830 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 42,990 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 23 | 99,830 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
