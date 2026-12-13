# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 18／PAPER PFS 44.3%／正式推薦 PFS 65.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 6, 'NONE': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 7 | 57.9 | 84.6 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 2, 'NONE': 2} |
| KOC | 6 | 38.3 | 7.3 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |
| SAG | 5 | 25.4 | 107.0 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 44.3%／正式推薦 65.1%／実購入なし
5. Learning：RESULT署名検証 18／学習状態保存 18／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 55.6% | 72.2% | 55.6% | 27.8% | 11.1% | 11.1% | 33.3% | 1.72 |
| 正式推薦 | 18 | 38.9% | 66.7% | 66.7% | 88.9% | 100.0% | 66.7% | 33.3% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中55.6%（無作為10.9%、差+44.7）／P2 平均1.0頭 的中27.8%（無作為10.9%、差+16.9）／P3 平均1.0頭 的中11.1%（無作為10.9%、差+0.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為32.7%、差+34.0）／P2 平均6.0頭 的中88.9%（無作為65.4%、差+23.5）／P3 平均9.39頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.94/40（選択性補正込み）・能力順位 14.6/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.84/40（選択性補正込み）・能力順位 14.19/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（8.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 7R のうち的中赤字 3R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 35.1%（同じ18Rの実績 44.3%）／券種別 EXACTA 6点 PFS 93.3%／TRIFECTA 16点 PFS 83.8%／TRIO 90点 PFS 37.8%／WIDE 32点 PFS 33.8%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 18.6% 的中赤字 0/1／SOLID 10R PFS 60.7% 的中赤字 3/6／市場ミラーとの差 18R：実績 44.3% − ミラー 65.7% = Δ -21.4pt（95%区間 -59.6〜9.1、最高1R除き -31.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）1R・着順まで的中 6R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 16.4%（同じ18Rの実績 65.1%）／券種別 EXACTA 233点 PFS 69.0%／TRIFECTA 307点 PFS 62.1%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 53.0% 的中赤字 3/4／SOLID 10R PFS 74.7% 的中赤字 3/6／市場ミラーとの差 18R：実績 65.1% − ミラー 41.1% = Δ 24.0pt（95%区間 -21.4〜77.6、最高1R除き 6.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 10／予算で削除 0／予想で除外 12／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 16／予算で削除 4／予想で除外 16／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 108, 'BUDGET_COMPRESSED': 61}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 8R、2着が P2 役割 4R）：STATIC 4/10（平均3.3位）／STYLE_COND 5/10（平均3.2位） 救済1・喪失0／MARKET_COND 3/10（平均2.3位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 6R、2着が P2 役割 10R）：STATIC 10/12（平均3.5位）／STYLE_COND 10/12（平均3.67位） 救済0・喪失0／MARKET_COND 11/12（平均2.58位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 18,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 8,990 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 32,990 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
