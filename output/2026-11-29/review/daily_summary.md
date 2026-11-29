# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 26／PAPER PFS 39.7%／正式推薦 PFS 44.1%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 7, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 7 | 75.0 | 36.1 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2} |
| KOC | 5 | 41.5 | 9.6 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 10 | 4.9 | 67.9 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 5} |
| SAG | 4 | 62.3 | 41.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 33／正式試行 33・発走前送信 33／本人確認 0
2. 計算完走：Full29 33／Signed FINAL 33／KRS5000 33／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 39.7%／正式推薦 44.1%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 33（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 26 | 15.4% | 61.5% | 15.4% | 0.0% | 11.5% | 0.0% | 23.1% | 1.42 |
| 正式推薦 | 26 | 26.9% | 53.8% | 53.8% | 73.1% | 100.0% | 92.3% | 30.8% | 1.35 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中15.4%（無作為10.2%、差+5.2）／P2 平均1.0頭 的中0.0%（無作為10.2%、差-10.2）／P3 平均1.0頭 的中11.5%（無作為10.2%、差+1.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中53.8%（無作為30.7%、差+23.2）／P2 平均5.96頭 的中73.1%（無作為60.6%、差+12.5）／P3 平均10.12頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.35/40（選択性補正込み）・能力順位 13.22/20（26R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.28/40（選択性補正込み）・能力順位 12.26/20（26R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 10R のうち的中赤字 5R／損益分岐の倍率 平均 7.2倍／同じ点数を無作為に選んだ場合の期待PFS 89.4%（同じ26Rの実績 39.7%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 134点 PFS 39.4%／WIDE 49点 PFS 42.9%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 15.6% 的中赤字 2/3／OPEN 1R PFS 63.8% 的中赤字 1/1／SOLID 12R PFS 64.9% 的中赤字 2/6／市場ミラーとの差 26R：実績 39.7% − ミラー 40.6% = Δ -0.9pt（95%区間 -23.9〜23.0、最高1R除き -0.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（26R）／組だけ的中（三連単は外れ）6R・着順まで的中 8R／的中 15R のうち的中赤字 11R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 181.7%（同じ26Rの実績 44.1%）／券種別 EXACTA 459点 PFS 47.0%／TRIFECTA 1100点 PFS 42.9%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 34.6% 的中赤字 5/7／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 12R PFS 58.2% 的中赤字 6/8／市場ミラーとの差 26R：実績 44.1% − ミラー 29.4% = Δ 14.8pt（95%区間 -15.0〜56.1、最高1R除き -3.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 6／予算で削除 0／予想で除外 21／未生成・券種なし 51／役割馬の行き先 {'PURCHASED': 78}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 22／予算で削除 5／予想で除外 26／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 200, 'BUDGET_COMPRESSED': 63}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 22R、2着が P2 役割 0R）：STATIC 0/4（平均4.5位）／STYLE_COND 0/4（平均4.75位） 救済0・喪失0／MARKET_COND 2/4（平均3.5位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 12R、2着が P2 役割 9R）：STATIC 11/14（平均4.36位）／STYLE_COND 10/14（平均4.43位） 救済0・喪失1／MARKET_COND 12/14（平均4.07位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 12 | 56,980 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 11 | 45,910 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 26 | 111,810 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
