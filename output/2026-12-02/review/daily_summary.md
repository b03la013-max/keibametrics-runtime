# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 87.8%／正式推薦 PFS 25.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 8 | 54.3 | 32.5 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |
| OHI | 1 | 55.0 | 19.5 | {'PREDICTION_ROLE_W': 1} |
| SON | 8 | 125.7 | 18.7 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 4} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 87.8%／正式推薦 25.2%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 29.4% | 64.7% | 29.4% | 23.5% | 0.0% | 5.9% | 35.3% | 1.71 |
| 正式推薦 | 17 | 47.1% | 64.7% | 64.7% | 82.4% | 100.0% | 82.4% | 23.5% | 1.65 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.4%（無作為10.4%、差+19.0）／P2 平均1.0頭 的中23.5%（無作為10.4%、差+13.1）／P3 平均1.0頭 的中0.0%（無作為10.4%、差-10.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.7%（無作為31.1%、差+33.6）／P2 平均6.0頭 的中82.4%（無作為62.3%、差+20.1）／P3 平均9.88頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.71/40（選択性補正込み）・能力順位 14.05/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.32/40（選択性補正込み）・能力順位 13.73/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（8.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 1R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 23.0%（同じ17Rの実績 87.8%）／券種別 EXACTA 6点 PFS 75.0%／TRIFECTA 16点 PFS 125.0%／TRIO 87点 PFS 90.0%／WIDE 30点 PFS 64.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 114.1% 的中赤字 1/2／SOLID 10R PFS 85.7% 的中赤字 4/7／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 14R：実績 99.7% − ミラー 24.3% = Δ 75.3pt（95%区間 -1.6〜158.2、最高1R除き 44.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）6R・着順まで的中 4R／的中 12R のうち的中赤字 12R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 15.2%（同じ17Rの実績 25.2%）／券種別 EXACTA 324点 PFS 41.9%／TRIFECTA 696点 PFS 17.5%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 20.7% 的中赤字 4/4／SOLID 10R PFS 25.1% 的中赤字 7/7／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 14R：実績 25.3% − ミラー 30.3% = Δ -5.0pt（95%区間 -26.3〜15.8、最高1R除き -10.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 8／予算で削除 0／予想で除外 13／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 16／予算で削除 6／予想で除外 12／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 130, 'BUDGET_COMPRESSED': 38}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 12R、2着が P2 役割 2R）：STATIC 2/5（平均1.8位）／STYLE_COND 3/5（平均1.6位） 救済1・喪失0／MARKET_COND 1/5（平均3.2位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 6R、2着が P2 役割 9R）：STATIC 10/11（平均3.18位）／STYLE_COND 11/11（平均3.18位） 救済1・喪失0／MARKET_COND 8/9（平均2.89位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 12 | 46,260 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 27,710 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 76,260 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
