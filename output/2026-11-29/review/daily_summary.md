# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 24.6%／正式推薦 PFS 46.1%
- 第一失敗：{'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 4 | 17.6 | 0.0 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2} |
| KOC | 2 | 18.5 | 0.0 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 8 | 3.3 | 71.3 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3} |
| SAG | 2 | 133.6 | 83.2 | {'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 23／正式試行 23・発走前送信 23／本人確認 0
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 24.6%／正式推薦 46.1%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '100R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 12.5% | 68.8% | 12.5% | 0.0% | 12.5% | 0.0% | 18.8% | 1.44 |
| 正式推薦 | 16 | 25.0% | 37.5% | 37.5% | 68.8% | 100.0% | 87.5% | 25.0% | 1.31 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中12.5%（無作為10.5%、差+2.0）／P2 平均1.0頭 的中0.0%（無作為10.5%、差-10.5）／P3 平均1.0頭 的中12.5%（無作為10.5%、差+2.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中37.5%（無作為31.4%、差+6.1）／P2 平均5.94頭 的中68.8%（無作為61.6%、差+7.2）／P3 平均9.94頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 9.62/40（選択性補正込み）・能力順位 13.09/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.99/40（選択性補正込み）・能力順位 11.46/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 27.7%（同じ16Rの実績 24.6%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 82点 PFS 27.4%／WIDE 29点 PFS 19.3%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 23.1% 的中赤字 1/2／OPEN 1R PFS 63.8% 的中赤字 1/1／SOLID 8R PFS 20.4% 的中赤字 1/2／市場ミラーとの差 16R：実績 24.6% − ミラー 40.7% = Δ -16.1pt（95%区間 -44.9〜11.7、最高1R除き -21.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）4R・着順まで的中 4R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 59.9倍／同じ点数を無作為に選んだ場合の期待PFS 26.3%（同じ16Rの実績 46.1%）／券種別 EXACTA 288点 PFS 22.4%／TRIFECTA 671点 PFS 56.3%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 33.3% 的中赤字 2/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 63.2% 的中赤字 3/4／市場ミラーとの差 16R：実績 46.1% − ミラー 19.4% = Δ 26.7pt（95%区間 -15.9〜91.6、最高1R除き -2.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 3／予算で削除 0／予想で除外 14／未生成・券種なし 31／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 10／予算で削除 3／予想で除外 20／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 124, 'BUDGET_COMPRESSED': 35}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 14R、2着が P2 役割 0R）：STATIC 0/2（平均5.5位）／STYLE_COND 0/2（平均5.5位） 救済0・喪失0／MARKET_COND 1/2（平均4.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 10R、2着が P2 役割 3R）：STATIC 5/6（平均4.67位）／STYLE_COND 4/6（平均4.83位） 救済0・喪失1／MARKET_COND 5/6（平均4.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 45,590 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 21,470 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 75,370 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
