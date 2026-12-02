# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 18／PAPER PFS 82.4%／正式推薦 PFS 29.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 9 | 47.0 | 40.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |
| OHI | 1 | 55.0 | 19.5 | {'PREDICTION_ROLE_W': 1} |
| SON | 8 | 125.7 | 18.7 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 4} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 82.4%／正式推薦 29.8%／実購入なし
5. Learning：RESULT署名検証 18／学習状態保存 18／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 27.8% | 61.1% | 27.8% | 22.2% | 5.6% | 5.6% | 33.3% | 1.67 |
| 正式推薦 | 18 | 44.4% | 61.1% | 61.1% | 83.3% | 100.0% | 83.3% | 27.8% | 1.61 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.8%（無作為10.3%、差+17.5）／P2 平均1.0頭 的中22.2%（無作為10.3%、差+12.0）／P3 平均1.0頭 的中5.6%（無作為10.3%、差-4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.1%（無作為30.8%、差+30.3）／P2 平均6.0頭 的中83.3%（無作為61.6%、差+21.7）／P3 平均10.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.56/40（選択性補正込み）・能力順位 13.99/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.05/40（選択性補正込み）・能力順位 13.6/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（8.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 1R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 21.9%（同じ18Rの実績 82.4%）／券種別 EXACTA 6点 PFS 75.0%／TRIFECTA 16点 PFS 125.0%／TRIO 94点 PFS 83.3%／WIDE 32点 PFS 60.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 91.7% 的中赤字 1/2／SOLID 10R PFS 85.7% 的中赤字 4/7／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 15R：実績 92.6% − ミラー 30.2% = Δ 62.4pt（95%区間 -14.8〜148.3、最高1R除き 33.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）6R・着順まで的中 5R／的中 13R のうち的中赤字 12R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 15.2%（同じ18Rの実績 29.8%）／券種別 EXACTA 345点 PFS 39.3%／TRIFECTA 735点 PFS 25.4%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 35.2% 的中赤字 4/5／SOLID 10R PFS 25.1% 的中赤字 7/7／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 15R：実績 30.8% − ミラー 33.0% = Δ -2.1pt（95%区間 -23.4〜17.9、最高1R除き -5.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 8／予算で削除 0／予想で除外 14／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 17／予算で削除 6／予想で除外 13／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 139, 'BUDGET_COMPRESSED': 41}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 13R、2着が P2 役割 2R）：STATIC 2/5（平均1.8位）／STYLE_COND 3/5（平均1.6位） 救済1・喪失0／MARKET_COND 1/5（平均3.2位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 7R、2着が P2 役割 9R）：STATIC 10/11（平均3.18位）／STYLE_COND 11/11（平均3.18位） 救済1・喪失0／MARKET_COND 8/9（平均2.89位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 12 | 46,260 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 27,710 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 76,260 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
