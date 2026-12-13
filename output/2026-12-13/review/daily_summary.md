# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 24／PAPER PFS 41.7%／正式推薦 PFS 53.5%
- 第一失敗：{'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_W': 9, 'NONE': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 61.8 | 75.6 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 2, 'NONE': 2} |
| KOC | 8 | 30.4 | 8.6 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 7 | 18.2 | 76.4 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 28／正式試行 28・発走前送信 28（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 28／Signed FINAL 28／KRS5000 28／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 41.7%／正式推薦 53.5%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 28（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 24 | 45.8% | 62.5% | 45.8% | 20.8% | 8.3% | 12.5% | 29.2% | 1.67 |
| 正式推薦 | 24 | 37.5% | 62.5% | 62.5% | 91.7% | 100.0% | 62.5% | 25.0% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中45.8%（無作為10.9%、差+35.0）／P2 平均1.0頭 的中20.8%（無作為10.9%、差+10.0）／P3 平均1.0頭 的中8.3%（無作為10.9%、差-2.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.5%（無作為32.6%、差+29.9）／P2 平均6.0頭 的中91.7%（無作為65.1%、差+26.5）／P3 平均9.46頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.04/40（選択性補正込み）・能力順位 14.44/20（24R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.66/40（選択性補正込み）・能力順位 14.11/20（24R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（9.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 3R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 30.5%（同じ24Rの実績 41.7%）／券種別 EXACTA 11点 PFS 86.4%／TRIFECTA 24点 PFS 87.1%／TRIO 120点 PFS 30.0%／WIDE 40点 PFS 38.5%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 17.7% 的中赤字 1/2／SOLID 13R PFS 57.6% 的中赤字 5/8／市場ミラーとの差 24R：実績 41.7% − ミラー 54.4% = Δ -12.7pt（95%区間 -41.6〜11.8、最高1R除き -18.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（24R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 13R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 20.3%（同じ24Rの実績 53.5%）／券種別 EXACTA 311点 PFS 62.6%／TRIFECTA 409点 PFS 46.6%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 45.3% 的中赤字 4/5／SOLID 13R PFS 60.4% 的中赤字 5/8／市場ミラーとの差 24R：実績 53.5% − ミラー 41.6% = Δ 11.9pt（95%区間 -22.4〜52.8、最高1R除き -1.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 13／予算で削除 0／予想で除外 18／未生成・券種なし 41／役割馬の行き先 {'PURCHASED': 72}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 19／予算で削除 7／予想で除外 22／未生成・券種なし 24／役割馬の行き先 {'PURCHASED': 145, 'BUDGET_COMPRESSED': 82}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 13R、2着が P2 役割 4R）：STATIC 4/11（平均3.18位）／STYLE_COND 6/11（平均3.0位） 救済2・喪失0／MARKET_COND 3/11（平均2.36位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 9R、2着が P2 役割 13R）：STATIC 13/15（平均3.47位）／STYLE_COND 13/15（平均3.53位） 救済0・喪失0／MARKET_COND 14/15（平均2.53位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 27,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 14,600 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 24 | 47,600 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
