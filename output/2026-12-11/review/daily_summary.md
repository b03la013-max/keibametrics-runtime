# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 25／PAPER PFS 22.3%／正式推薦 PFS 205.2%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 6, 'NONE': 5, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 46.7 | 120.7 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1} |
| KNZ | 3 | 48.0 | 80.8 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| NGY | 8 | 11.2 | 136.0 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 5} |
| SON | 11 | 16.4 | 312.6 | {'PREDICTION_ROLE_W': 6, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 22.3%／正式推薦 205.2%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 28.0% | 60.0% | 28.0% | 32.0% | 8.0% | 8.0% | 16.0% | 1.68 |
| 正式推薦 | 25 | 32.0% | 52.0% | 52.0% | 92.0% | 100.0% | 52.0% | 28.0% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.0%（無作為10.3%、差+17.7）／P2 平均1.0頭 的中32.0%（無作為10.3%、差+21.7）／P3 平均1.0頭 的中8.0%（無作為10.3%、差-2.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中52.0%（無作為30.8%、差+21.2）／P2 平均6.0頭 的中92.0%（無作為61.7%、差+30.3）／P3 平均9.96頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.64/40（選択性補正込み）・能力順位 14.57/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.31/40（選択性補正込み）・能力順位 14.14/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（11.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 11R のうち的中赤字 10R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 31.2%（同じ25Rの実績 22.3%）／券種別 EXACTA 16点 PFS 25.6%／TRIFECTA 32点 PFS 0.0%／TRIO 129点 PFS 10.8%／WIDE 38点 PFS 80.0%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 7.9% 的中赤字 2/2／SOLID 13R PFS 35.2% 的中赤字 8/9／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 24R：実績 24.1% − ミラー 34.7% = Δ -10.6pt（95%区間 -40.7〜16.0、最高1R除き -16.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）1R・着順まで的中 7R／的中 11R のうち的中赤字 6R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 52.3%（同じ25Rの実績 205.2%）／券種別 EXACTA 300点 PFS 164.9%／TRIFECTA 450点 PFS 232.1%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 30.0% 的中赤字 2/3／SOLID 13R PFS 369.3% 的中赤字 4/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 24R：実績 213.8% − ミラー 66.1% = Δ 147.7pt（95%区間 -55.8〜467.9、最高1R除き 7.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 5／予算で削除 0／予想で除外 30／未生成・券種なし 40／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 18／予算で削除 6／予想で除外 28／未生成・券種なし 23／役割馬の行き先 {'BUDGET_COMPRESSED': 99, 'PURCHASED': 150}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 18R、2着が P2 役割 3R）：STATIC 3/7（平均3.29位）／STYLE_COND 3/7（平均3.0位） 救済0・喪失0／MARKET_COND 3/7（平均3.43位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 12R、2着が P2 役割 11R）：STATIC 12/13（平均2.92位）／STYLE_COND 12/13（平均3.08位） 救済0・喪失0／MARKET_COND 12/13（平均3.38位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 12 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 12,150 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 54,150 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 2,810 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
