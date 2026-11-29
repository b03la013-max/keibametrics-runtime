# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 13／PAPER PFS 17.6%／正式推薦 PFS 53.9%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 4 | 17.6 | 0.0 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2} |
| KOC | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| MIZ | 7 | 3.7 | 80.9 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2} |
| SAG | 1 | 134.3 | 133.8 | {'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 18／正式試行 18・発走前送信 18／本人確認 0
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 17.6%／正式推薦 53.9%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '100R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 13 | 15.4% | 61.5% | 15.4% | 0.0% | 15.4% | 0.0% | 15.4% | 1.38 |
| 正式推薦 | 13 | 15.4% | 30.8% | 30.8% | 69.2% | 100.0% | 84.6% | 23.1% | 1.15 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中15.4%（無作為10.8%、差+4.6）／P2 平均1.0頭 的中0.0%（無作為10.8%、差-10.8）／P3 平均1.0頭 的中15.4%（無作為10.8%、差+4.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中30.8%（無作為32.3%、差-1.6）／P2 平均5.92頭 的中69.2%（無作為63.1%、差+6.1）／P3 平均9.69頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 9.69/40（選択性補正込み）・能力順位 12.9/20（13R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.14/40（選択性補正込み）・能力順位 10.87/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 3R のうち的中赤字 2R／損益分岐の倍率 平均 7.2倍／同じ点数を無作為に選んだ場合の期待PFS 27.9%（同じ13Rの実績 17.6%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 67点 PFS 19.7%／WIDE 23点 PFS 13.9%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 21.4% 的中赤字 0/1／OPEN 1R PFS 63.8% 的中赤字 1/1／SOLID 6R PFS 4.6% 的中赤字 1/1／市場ミラーとの差 13R：実績 17.6% − ミラー 48.3% = Δ -30.6pt（95%区間 -60.0〜-1.8、最高1R除き -39.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）4R・着順まで的中 3R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 59.9倍／同じ点数を無作為に選んだ場合の期待PFS 25.0%（同じ13Rの実績 53.9%）／券種別 EXACTA 231点 PFS 25.5%／TRIFECTA 548点 PFS 65.9%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 38.8% 的中赤字 2/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 6R PFS 78.1% 的中赤字 1/2／市場ミラーとの差 13R：実績 53.9% − ミラー 21.1% = Δ 32.8pt（95%区間 -18.7〜109.6、最高1R除き -2.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 2／予算で削除 0／予想で除外 12／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 39}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 7／予算で削除 1／予想で除外 18／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 102, 'BUDGET_COMPRESSED': 24}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 11R、2着が P2 役割 0R）：STATIC 0/2（平均5.5位）／STYLE_COND 0/2（平均5.5位） 救済0・喪失0／MARKET_COND 1/2（平均4.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 9R、2着が P2 役割 2R）：STATIC 4/4（平均4.25位）／STYLE_COND 3/4（平均4.5位） 救済0・喪失1／MARKET_COND 4/4（平均3.5位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 41,540 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 11,700 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 13 | 59,600 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
