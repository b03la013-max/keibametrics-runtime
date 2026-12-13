# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 21／PAPER PFS 41.5%／正式推薦 PFS 60.5%
- 第一失敗：{'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 7, 'NONE': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 8 | 57.0 | 83.4 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 2, 'NONE': 2} |
| KOC | 7 | 35.3 | 9.9 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 6 | 21.2 | 89.2 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 25／正式試行 26・発走前送信 26（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 26／Signed FINAL 26／KRS5000 26／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 41.5%／正式推薦 60.5%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 26（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 21 | 47.6% | 66.7% | 47.6% | 23.8% | 9.5% | 9.5% | 28.6% | 1.67 |
| 正式推薦 | 21 | 38.1% | 66.7% | 66.7% | 90.5% | 100.0% | 66.7% | 28.6% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中47.6%（無作為10.8%、差+36.8）／P2 平均1.0頭 的中23.8%（無作為10.8%、差+13.0）／P3 平均1.0頭 的中9.5%（無作為10.8%、差-1.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為32.5%、差+34.2）／P2 平均6.0頭 的中90.5%（無作為64.9%、差+25.6）／P3 平均9.52頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.48/40（選択性補正込み）・能力順位 14.33/20（21R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.03/40（選択性補正込み）・能力順位 14.19/20（21R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（7.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 32.1%（同じ21Rの実績 41.5%）／券種別 EXACTA 6点 PFS 93.3%／TRIFECTA 16点 PFS 83.8%／TRIO 105点 PFS 32.4%／WIDE 38点 PFS 40.5%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 21.9% 的中赤字 1/2／SOLID 12R PFS 53.5% 的中赤字 4/7／市場ミラーとの差 21R：実績 41.5% − ミラー 61.0% = Δ -19.6pt（95%区間 -53.3〜8.6、最高1R除き -27.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（21R）／組だけ的中（三連単は外れ）1R・着順まで的中 6R／的中 12R のうち的中赤字 8R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 15.6%（同じ21Rの実績 60.5%）／券種別 EXACTA 273点 PFS 69.9%／TRIFECTA 357点 PFS 53.4%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 55.4% 的中赤字 4/5／SOLID 12R PFS 64.4% 的中赤字 4/7／市場ミラーとの差 21R：実績 60.5% − ミラー 45.7% = Δ 14.8pt（95%区間 -26.6〜63.6、最高1R除き -0.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 10／予算で削除 0／予想で除外 15／未生成・券種なし 38／役割馬の行き先 {'PURCHASED': 63}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、21R×3券種）：購入 18／予算で削除 6／予想で除外 18／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 127, 'BUDGET_COMPRESSED': 73}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 11R、2着が P2 役割 4R）：STATIC 4/10（平均3.3位）／STYLE_COND 5/10（平均3.2位） 救済1・喪失0／MARKET_COND 3/10（平均2.3位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 7R、2着が P2 役割 12R）：STATIC 12/14（平均3.43位）／STYLE_COND 12/14（平均3.57位） 救済0・喪失0／MARKET_COND 13/14（平均2.5位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 8 | 11,990 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 21,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 21 | 38,990 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
