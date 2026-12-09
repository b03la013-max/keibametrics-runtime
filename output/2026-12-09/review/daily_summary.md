# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 8.5%／正式推薦 PFS 59.3%
- 第一失敗：{'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 6 | 0.0 | 85.4 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1} |
| SON | 6 | 18.0 | 33.2 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 16／正式試行 16・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 16／Signed FINAL 16／KRS5000 16／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 8.5%／正式推薦 59.3%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 16（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 33.3% | 66.7% | 33.3% | 16.7% | 41.7% | 25.0% | 16.7% | 1.5 |
| 正式推薦 | 12 | 25.0% | 66.7% | 66.7% | 58.3% | 100.0% | 66.7% | 25.0% | 1.33 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.8%、差+23.5）／P2 平均1.0頭 的中16.7%（無作為9.8%、差+6.9）／P3 平均1.0頭 的中41.7%（無作為9.8%、差+31.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為29.4%、差+37.3）／P2 平均6.0頭 的中58.3%（無作為58.8%、差-0.4）／P3 平均10.42頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.0/40（選択性補正込み）・能力順位 13.08/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.63/40（選択性補正込み）・能力順位 12.46/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（15.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 9.8倍／同じ点数を無作為に選んだ場合の期待PFS 37.7%（同じ12Rの実績 8.5%）／券種別 EXACTA 13点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 64点 PFS 12.8%／WIDE 14点 PFS 0.0%／WIN 2点 PFS 85.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 14.3% 的中赤字 2/2／SOLID 1R PFS 0.0% 的中赤字 0/0／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 10R：実績 11.6% − ミラー 31.6% = Δ -20.0pt（95%区間 -54.6〜0.0、最高1R除き -22.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 34.3%（同じ12Rの実績 59.3%）／券種別 EXACTA 180点 PFS 43.2%／TRIFECTA 540点 PFS 64.7%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 79.1% 的中赤字 2/4／SOLID 1R PFS 0.0% 的中赤字 0/0／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 10R：実績 71.2% − ミラー 86.4% = Δ -15.3pt（95%区間 -153.6〜126.9、最高1R除き -67.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 2／予算で削除 0／予想で除外 18／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 7／予算で削除 2／予想で除外 16／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 91, 'BUDGET_COMPRESSED': 34}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 8R、2着が P2 役割 0R）：STATIC 0/4（平均4.5位）／STYLE_COND 0/4（平均4.25位） 救済0・喪失0／MARKET_COND 1/3（平均3.67位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 4R、2着が P2 役割 4R）：STATIC 6/8（平均4.75位）／STYLE_COND 6/8（平均4.62位） 救済0・喪失0／MARKET_COND 6/7（平均2.71位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 24,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 2 | 9,740 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 57,740 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
