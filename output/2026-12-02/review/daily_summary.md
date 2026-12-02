# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 106.0%／正式推薦 PFS 17.7%
- 第一失敗：{'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 6 | 45.9 | 19.9 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| SON | 6 | 157.8 | 15.5 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 16／正式試行 16・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 16／Signed FINAL 16／KRS5000 16／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 106.0%／正式推薦 17.7%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 16（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 33.3% | 58.3% | 33.3% | 25.0% | 0.0% | 8.3% | 33.3% | 1.58 |
| 正式推薦 | 12 | 50.0% | 66.7% | 66.7% | 75.0% | 100.0% | 75.0% | 16.7% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.1%、差+23.2）／P2 平均1.0頭 的中25.0%（無作為10.1%、差+14.9）／P3 平均1.0頭 的中0.0%（無作為10.1%、差-10.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為30.4%、差+36.2）／P2 平均6.0頭 的中75.0%（無作為60.9%、差+14.1）／P3 平均10.17頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.42/40（選択性補正込み）・能力順位 13.69/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.28/40（選択性補正込み）・能力順位 13.81/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（6.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 1R／的中 7R のうち的中赤字 4R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 19.1%（同じ12Rの実績 106.0%）／券種別 EXACTA 3点 PFS 150.0%／TRIFECTA 8点 PFS 250.0%／TRIO 62点 PFS 101.8%／WIDE 22点 PFS 59.5%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 114.1% 的中赤字 1/2／SOLID 5R PFS 123.0% 的中赤字 1/3／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 9R：実績 130.1% − ミラー 27.3% = Δ 102.8pt（95%区間 -26.0〜224.0、最高1R除き 54.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 7R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 14.1%（同じ12Rの実績 17.7%）／券種別 EXACTA 225点 PFS 30.4%／TRIFECTA 495点 PFS 11.9%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 20.7% 的中赤字 4/4／SOLID 5R PFS 6.9% 的中赤字 2/2／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 9R：実績 15.4% − ミラー 24.6% = Δ -9.3pt（95%区間 -22.6〜1.1、最高1R除き -10.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 6／予算で削除 0／予想で除外 8／未生成・券種なし 22／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 9／予算で削除 4／予想で除外 11／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 93, 'BUDGET_COMPRESSED': 29}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 8R、2着が P2 役割 1R）：STATIC 1/4（平均2.0位）／STYLE_COND 2/4（平均1.75位） 救済1・喪失0／MARKET_COND 1/4（平均3.5位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 4R、2着が P2 役割 6R）：STATIC 7/8（平均3.12位）／STYLE_COND 8/8（平均3.12位） 救済1・喪失0／MARKET_COND 5/6（平均3.5位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 29,250 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 22,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 59,250 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
