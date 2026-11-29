# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 32／PAPER PFS 40.9%／正式推薦 PFS 49.0%
- 第一失敗：{'PREDICTION_ROLE_W': 13, 'PREDICTION_ROLE_P2': 6, 'CAPITAL_EFFICIENCY': 10, 'NONE': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 8 | 74.6 | 31.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2} |
| KOC | 6 | 38.0 | 11.6 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |
| MIZ | 12 | 4.1 | 79.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 6 | 72.0 | 47.9 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 37／正式試行 37・発走前送信 37／本人確認 0
2. 計算完走：Full29 37／Signed FINAL 37／KRS5000 37／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 40.9%／正式推薦 49.0%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 37（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 32 | 18.8% | 65.6% | 18.8% | 3.1% | 15.6% | 0.0% | 25.0% | 1.47 |
| 正式推薦 | 32 | 34.4% | 59.4% | 59.4% | 75.0% | 100.0% | 93.8% | 31.2% | 1.38 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中18.8%（無作為10.1%、差+8.6）／P2 平均1.0頭 的中3.1%（無作為10.1%、差-7.0）／P3 平均1.0頭 的中15.6%（無作為10.1%、差+5.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.4%（無作為30.4%、差+28.9）／P2 平均5.97頭 的中75.0%（無作為60.3%、差+14.7）／P3 平均10.16頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.47/40（選択性補正込み）・能力順位 13.5/20（32R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.23/40（選択性補正込み）・能力順位 12.79/20（32R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 0R／的中 13R のうち的中赤字 7R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 82.2%（同じ32Rの実績 40.9%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 164点 PFS 41.9%／WIDE 61点 PFS 40.3%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 14.5% 的中赤字 2/3／OPEN 2R PFS 34.0% 的中赤字 1/1／SOLID 16R PFS 66.1% 的中赤字 4/9／市場ミラーとの差 32R：実績 40.9% − ミラー 33.1% = Δ 7.8pt（95%区間 -15.4〜30.6、最高1R除き 8.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（32R）／組だけ的中（三連単は外れ）6R・着順まで的中 10R／的中 20R のうち的中赤字 14R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 152.0%（同じ32Rの実績 49.0%）／券種別 EXACTA 570点 PFS 71.5%／TRIFECTA 1349点 PFS 39.5%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 41.1% 的中赤字 5/8／OPEN 2R PFS 76.0% 的中赤字 0/1／SOLID 16R PFS 52.6% 的中赤字 9/11／市場ミラーとの差 32R：実績 49.0% − ミラー 30.0% = Δ 19.1pt（95%区間 -8.8〜55.5、最高1R除き 4.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 8／予算で削除 0／予想で除外 25／未生成・券種なし 63／役割馬の行き先 {'PURCHASED': 96}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 29／予算で削除 7／予想で除外 29／未生成・券種なし 31／役割馬の行き先 {'PURCHASED': 247, 'BUDGET_COMPRESSED': 78}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 26R、2着が P2 役割 1R）：STATIC 1/6（平均3.67位）／STYLE_COND 1/6（平均3.83位） 救済0・喪失0／MARKET_COND 2/6（平均3.17位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 13R、2着が P2 役割 13R）：STATIC 16/19（平均4.0位）／STYLE_COND 15/19（平均3.89位） 救済0・喪失1／MARKET_COND 16/19（平均4.0位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 55,360 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 56,980 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 32 | 127,260 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
