# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 26.3%／正式推薦 PFS 183.8%
- 第一失敗：{'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 8, 'NONE': 6, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 5 | 29.2 | 85.1 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 2, 'NONE': 1} |
| KNZ | 4 | 42.4 | 72.2 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 3} |
| NGY | 9 | 15.0 | 120.9 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 5, 'TICKET_SELECTION': 1} |
| SON | 12 | 26.6 | 309.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 35／正式試行 35・発走前送信 35（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 26.3%／正式推薦 183.8%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 26.7% | 60.0% | 26.7% | 30.0% | 6.7% | 6.7% | 20.0% | 1.67 |
| 正式推薦 | 30 | 33.3% | 56.7% | 56.7% | 90.0% | 100.0% | 56.7% | 30.0% | 1.7 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.7%（無作為10.4%、差+16.3）／P2 平均1.0頭 的中30.0%（無作為10.4%、差+19.6）／P3 平均1.0頭 的中6.7%（無作為10.4%、差-3.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中56.7%（無作為31.1%、差+25.6）／P2 平均6.0頭 的中90.0%（無作為62.1%、差+27.9）／P3 平均9.9頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.4/40（選択性補正込み）・能力順位 14.4/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.71/40（選択性補正込み）・能力順位 14.17/20（30R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（9.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 15R のうち的中赤字 13R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 35.4%（同じ30Rの実績 26.3%）／券種別 EXACTA 16点 PFS 25.6%／TRIFECTA 32点 PFS 0.0%／TRIO 159点 PFS 16.4%／WIDE 48点 PFS 77.7%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 21.3% 的中赤字 3/4／SOLID 15R PFS 33.5% 的中赤字 10/11／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 29R：実績 28.0% − ミラー 36.3% = Δ -8.3pt（95%区間 -37.7〜19.1、最高1R除き -14.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（30R）／組だけ的中（三連単は外れ）1R・着順まで的中 9R／的中 14R のうち的中赤字 8R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 56.5%（同じ30Rの実績 183.8%）／券種別 EXACTA 360点 PFS 148.6%／TRIFECTA 540点 PFS 207.2%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 43.1% 的中赤字 2/4／SOLID 15R PFS 327.4% 的中赤字 6/10／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 29R：実績 190.1% − ミラー 60.0% = Δ 130.1pt（95%区間 -36.4〜402.3、最高1R除き 14.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 7／予算で削除 0／予想で除外 33／未生成・券種なし 50／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 23／予算で削除 9／予想で除外 30／未生成・券種なし 28／役割馬の行き先 {'BUDGET_COMPRESSED': 117, 'PURCHASED': 180}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 22R、2着が P2 役割 4R）：STATIC 4/8（平均3.0位）／STYLE_COND 4/8（平均2.75位） 救済0・喪失0／MARKET_COND 4/8（平均3.12位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 13R、2着が P2 役割 15R）：STATIC 16/17（平均2.82位）／STYLE_COND 16/17（平均3.0位） 救済0・喪失0／MARKET_COND 16/17（平均2.88位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 13 | 39,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 8 | 14,860 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 62,860 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
