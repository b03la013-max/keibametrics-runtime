# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 4／PAPER PFS 85.6%／正式推薦 PFS 25.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 2 | 122.2 | 35.3 | {'CAPITAL_EFFICIENCY': 2} |
| SON | 2 | 20.8 | 14.9 | {'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 8／正式試行 8・発走前送信 8（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 8／Signed FINAL 8／KRS5000 8／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 85.6%／正式推薦 25.1%／実購入なし
5. Learning：RESULT署名検証 4／学習状態保存 4／前Raceの学習状態を結合した正式Race 8（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 4 | 50.0% | 75.0% | 50.0% | 25.0% | 50.0% | 25.0% | 75.0% | 2.25 |
| 正式推薦 | 4 | 0.0% | 50.0% | 50.0% | 75.0% | 100.0% | 75.0% | 50.0% | 1.75 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為12.5%、差+37.5）／P2 平均1.0頭 的中25.0%（無作為12.5%、差+12.5）／P3 平均1.0頭 的中50.0%（無作為12.5%、差+37.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為37.5%、差+12.5）／P2 平均5.75頭 的中75.0%（無作為70.0%、差+5.0）／P3 平均8.75頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 23.0/40（選択性補正込み）・能力順位 15.95/20（4R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.49/40（選択性補正込み）・能力順位 11.93/20（4R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（16.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 3R のうち的中赤字 2R／損益分岐の倍率 平均 9.0倍／同じ点数を無作為に選んだ場合の期待PFS 19.8%（同じ4Rの実績 85.6%）／券種別 EXACTA 3点 PFS 133.3%／TRIFECTA 8点 PFS 0.0%／TRIO 20点 PFS 112.5%／WIDE 5点 PFS 86.0%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 247.1% 的中赤字 0/1／SOLID 1R PFS 45.0% 的中赤字 1/1／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 2R：実績 153.8% − ミラー 13.1% = Δ 140.8pt（95%区間 16.7〜247.1、最高1R除き 16.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（4R）／組だけ的中（三連単は外れ）1R・着順まで的中 2R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 21.7%（同じ4Rの実績 25.1%）／券種別 EXACTA 69点 PFS 36.8%／TRIFECTA 171点 PFS 20.4%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 35.7% 的中赤字 1/1／SOLID 1R PFS 29.8% 的中赤字 1/1／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 1R：実績 29.8% − ミラー 47.3% = Δ -17.5pt（95%区間 -17.5〜-17.5、最高1R除き Nonept）
- PAPER 実着順の組の行き先（B1・証拠のみ、4R×3券種）：購入 4／予算で削除 0／予想で除外 2／未生成・券種なし 6／役割馬の行き先 {'PURCHASED': 12}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、4R×3券種）：購入 4／予算で削除 1／予想で除外 3／未生成・券種なし 4／役割馬の行き先 {'PURCHASED': 26, 'BUDGET_COMPRESSED': 9}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 2R、2着が P2 役割 0R）：STATIC 0/2（平均2.5位）／STYLE_COND 0/2（平均2.5位） 救済0・喪失0／MARKET_COND 0/1（平均7.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 2R、2着が P2 役割 2R）：STATIC 2/2（平均2.0位）／STYLE_COND 2/2（平均2.0位） 救済0・喪失0／MARKET_COND 0/1（平均7.0位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 3 | 11,970 | RECURRING |
| P1:ROLE_W_MISS | P1 | 2 | 10,210 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 4 | 17,970 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,210 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
