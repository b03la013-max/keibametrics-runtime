# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 8／PAPER PFS 77.3%／正式推薦 PFS 24.3%
- 第一失敗：{'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 7 | 86.3 | 27.8 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |
| NGY | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 16／正式試行 16・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 16／Signed FINAL 16／KRS5000 16／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 77.3%／正式推薦 24.3%／実購入なし
5. Learning：RESULT署名検証 8／学習状態保存 8／前Raceの学習状態を結合した正式Race 16（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 8 | 12.5% | 50.0% | 12.5% | 0.0% | 37.5% | 0.0% | 25.0% | 1.75 |
| 正式推薦 | 8 | 37.5% | 50.0% | 50.0% | 75.0% | 100.0% | 62.5% | 37.5% | 1.38 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中12.5%（無作為9.7%、差+2.8）／P2 平均1.0頭 的中0.0%（無作為9.7%、差-9.7）／P3 平均1.0頭 的中37.5%（無作為9.7%、差+27.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為29.1%、差+20.9）／P2 平均6.0頭 的中75.0%（無作為58.3%、差+16.7）／P3 平均10.38頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.38/40（選択性補正込み）・能力順位 14.35/20（8R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.45/40（選択性補正込み）・能力順位 14.09/20（8R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（9.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 3R のうち的中赤字 2R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 131.1%（同じ8Rの実績 77.3%）／券種別 EXACTA 3点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 42点 PFS 101.2%／WIDE 14点 PFS 66.4%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 27.7% 的中赤字 1/1／SOLID 3R PFS 145.0% 的中赤字 1/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 7R：実績 86.3% − ミラー 256.0% = Δ -169.7pt（95%区間 -704.9〜129.5、最高1R除き -323.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（8R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 108.0%（同じ8Rの実績 24.3%）／券種別 EXACTA 132点 PFS 4.0%／TRIFECTA 348点 PFS 32.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 21.6% 的中赤字 1/1／SOLID 3R PFS 36.1% 的中赤字 2/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 7R：実績 27.8% − ミラー 2.5% = Δ 25.4pt（95%区間 0.0〜58.2、最高1R除き 13.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 2／予算で削除 0／予想で除外 8／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 24}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 5／予算で削除 0／予想で除外 11／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 58, 'BUDGET_COMPRESSED': 25}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 7R、2着が P2 役割 0R）：STATIC 0/1（平均3.0位）／STYLE_COND 0/1（平均3.0位） 救済0・喪失0／MARKET_COND 1/1（平均1.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 4R、2着が P2 役割 2R）：STATIC 3/4（平均3.75位）／STYLE_COND 3/4（平均3.5位） 救済0・喪失0／MARKET_COND 3/3（平均1.33位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 18,240 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 6,320 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 8 | 36,320 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
