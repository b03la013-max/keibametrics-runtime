# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 28／PAPER PFS 124.8%／正式推薦 PFS 43.3%
- 第一失敗：{'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_W': 11, 'NONE': 1, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 8 | 136.8 | 17.1 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4} |
| MIZ | 12 | 177.6 | 67.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |
| OHI | 8 | 28.3 | 33.0 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 31／正式試行 31・発走前送信 31／本人確認 0
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 124.8%／正式推薦 43.3%／実購入なし
5. Learning：RESULT署名検証 28／学習状態保存 28／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 28 | 35.7% | 64.3% | 35.7% | 14.3% | 14.3% | 10.7% | 32.1% | 1.5 |
| 正式推薦 | 28 | 32.1% | 60.7% | 60.7% | 82.1% | 100.0% | 82.1% | 21.4% | 1.39 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.7%（無作為9.6%、差+26.1）／P2 平均1.0頭 的中14.3%（無作為9.6%、差+4.7）／P3 平均1.0頭 的中14.3%（無作為9.6%、差+4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.7%（無作為28.8%、差+31.9）／P2 平均6.0頭 的中82.1%（無作為57.6%、差+24.5）／P3 平均10.68頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.07/40（選択性補正込み）・能力順位 13.87/20（28R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.08/40（選択性補正込み）・能力順位 13.05/20（28R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（12.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 2R／的中 14R のうち的中赤字 9R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 48.5%（同じ28Rの実績 124.8%）／券種別 EXACTA 17点 PFS 82.9%／TRIFECTA 40点 PFS 123.0%／TRIO 142点 PFS 160.5%／WIDE 44点 PFS 30.5%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 204.6% 的中赤字 3/6／SOLID 16R PFS 73.1% 的中赤字 6/8／市場ミラーとの差 28R：実績 124.8% − ミラー 65.5% = Δ 59.3pt（95%区間 -51.3〜202.2、最高1R除き 6.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（28R）／組だけ的中（三連単は外れ）7R・着順まで的中 6R／的中 19R のうち的中赤字 17R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 78.8%（同じ28Rの実績 43.3%）／券種別 EXACTA 531点 PFS 58.4%／TRIFECTA 1149点 PFS 36.4%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 18.6% 的中赤字 8/8／SOLID 16R PFS 61.9% 的中赤字 9/11／市場ミラーとの差 28R：実績 43.3% − ミラー 31.9% = Δ 11.5pt（95%区間 -25.7〜53.5、最高1R除き -3.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 14／予算で削除 0／予想で除外 25／未生成・券種なし 45／役割馬の行き先 {'PURCHASED': 84}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 25／予算で削除 13／予想で除外 20／未生成・券種なし 26／役割馬の行き先 {'BUDGET_COMPRESSED': 79, 'PURCHASED': 220}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 18R、2着が P2 役割 3R）：STATIC 3/10（平均3.0位）／STYLE_COND 3/10（平均3.1位） 救済0・喪失0／MARKET_COND 4/10（平均3.1位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 11R、2着が P2 役割 15R）：STATIC 16/17（平均3.41位）／STYLE_COND 16/17（平均3.29位） 救済0・喪失0／MARKET_COND 15/17（平均2.82位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 17 | 71,850 | RECURRING |
| P1:ROLE_W_MISS | P1 | 11 | 53,670 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 28 | 125,850 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
