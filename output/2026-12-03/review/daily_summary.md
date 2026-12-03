# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 24／PAPER PFS 128.3%／正式推薦 PFS 68.7%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 8}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 11 | 99.0 | 57.0 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 2} |
| OHI | 3 | 330.4 | 290.1 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 10 | 103.1 | 15.2 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 128.3%／正式推薦 68.7%／実購入なし
5. Learning：RESULT署名検証 24／学習状態保存 24／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 24 | 41.7% | 66.7% | 41.7% | 25.0% | 12.5% | 12.5% | 37.5% | 1.67 |
| 正式推薦 | 24 | 50.0% | 66.7% | 66.7% | 75.0% | 100.0% | 87.5% | 37.5% | 1.54 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中41.7%（無作為10.1%、差+31.5）／P2 平均1.0頭 的中25.0%（無作為10.1%、差+14.9）／P3 平均1.0頭 的中12.5%（無作為10.1%、差+2.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為30.4%、差+36.3）／P2 平均6.0頭 的中75.0%（無作為60.8%、差+14.2）／P3 平均10.12頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.08/40（選択性補正込み）・能力順位 14.09/20（24R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.06/40（選択性補正込み）・能力順位 13.78/20（24R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（6.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 0R／的中 14R のうち的中赤字 7R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 37.7%（同じ24Rの実績 128.3%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 126点 PFS 163.3%／WIDE 42点 PFS 62.6%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 215.1% 的中赤字 1/4／OPEN 2R PFS 115.0% 的中赤字 0/1／SOLID 11R PFS 86.5% 的中赤字 5/8／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 20R：実績 136.1% − ミラー 67.3% = Δ 68.8pt（95%区間 -44.9〜207.3、最高1R除き 25.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（24R）／組だけ的中（三連単は外れ）5R・着順まで的中 9R／的中 16R のうち的中赤字 11R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 22.1%（同じ24Rの実績 68.7%）／券種別 EXACTA 432点 PFS 51.5%／TRIFECTA 1008点 PFS 76.1%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 112.5% 的中赤字 5/6／OPEN 2R PFS 3.0% 的中赤字 1/1／SOLID 11R PFS 46.5% 的中赤字 5/8／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 20R：実績 71.7% − ミラー 40.6% = Δ 31.2pt（95%区間 -18.6〜114.2、最高1R除き -3.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 11／予算で削除 0／予想で除外 18／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 72}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、24R×3券種）：購入 24／予算で削除 7／予想で除外 20／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 185, 'BUDGET_COMPRESSED': 58}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 14R、2着が P2 役割 4R）：STATIC 4/10（平均2.8位）／STYLE_COND 4/10（平均2.8位） 救済0・喪失0／MARKET_COND 3/9（平均1.78位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 8R、2着が P2 役割 11R）：STATIC 12/16（平均3.94位）／STYLE_COND 12/16（平均4.0位） 救済0・喪失0／MARKET_COND 13/13（平均2.38位） 救済3・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 11 | 47,990 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 36,300 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 24 | 95,990 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,370 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
