# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 29／PAPER PFS 25.7%／正式推薦 PFS 190.1%
- 第一失敗：{'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 8, 'NONE': 6, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 5 | 29.2 | 85.1 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 2, 'NONE': 1} |
| KNZ | 4 | 42.4 | 72.2 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 3} |
| NGY | 8 | 11.2 | 136.0 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 5} |
| SON | 12 | 26.6 | 309.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 35／正式試行 35・発走前送信 35（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 25.7%／正式推薦 190.1%／実購入なし
5. Learning：RESULT署名検証 29／学習状態保存 29／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 29 | 27.6% | 58.6% | 27.6% | 31.0% | 6.9% | 6.9% | 17.2% | 1.66 |
| 正式推薦 | 29 | 34.5% | 55.2% | 55.2% | 89.7% | 100.0% | 55.2% | 31.0% | 1.69 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.6%（無作為10.4%、差+17.2）／P2 平均1.0頭 的中31.0%（無作為10.4%、差+20.6）／P3 平均1.0頭 的中6.9%（無作為10.4%、差-3.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.2%（無作為31.3%、差+23.9）／P2 平均6.0頭 的中89.7%（無作為62.5%、差+27.1）／P3 平均9.83頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.52/40（選択性補正込み）・能力順位 14.3/20（29R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.41/40（選択性補正込み）・能力順位 14.12/20（29R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（9.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 14R のうち的中赤字 12R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 36.3%（同じ29Rの実績 25.7%）／券種別 EXACTA 16点 PFS 25.6%／TRIFECTA 32点 PFS 0.0%／TRIO 154点 PFS 15.5%／WIDE 46点 PFS 78.7%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 19.5% 的中赤字 2/3／SOLID 15R PFS 33.5% 的中赤字 10/11／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 28R：実績 27.4% − ミラー 36.0% = Δ -8.6pt（95%区間 -40.4〜18.9、最高1R除き -14.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（29R）／組だけ的中（三連単は外れ）1R・着順まで的中 9R／的中 14R のうち的中赤字 8R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 58.4%（同じ29Rの実績 190.1%）／券種別 EXACTA 348点 PFS 153.8%／TRIFECTA 522点 PFS 214.4%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 46.4% 的中赤字 2/4／SOLID 15R PFS 327.4% 的中赤字 6/10／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 28R：実績 196.9% − ミラー 59.1% = Δ 137.9pt（95%区間 -37.1〜415.3、最高1R除き 18.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 6／予算で削除 0／予想で除外 33／未生成・券種なし 48／役割馬の行き先 {'PURCHASED': 87}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 23／予算で削除 7／予想で除外 30／未生成・券種なし 27／役割馬の行き先 {'BUDGET_COMPRESSED': 111, 'PURCHASED': 174}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 21R、2着が P2 役割 4R）：STATIC 4/8（平均3.0位）／STYLE_COND 4/8（平均2.75位） 救済0・喪失0／MARKET_COND 4/8（平均3.12位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 13R、2着が P2 役割 14R）：STATIC 15/16（平均2.69位）／STYLE_COND 15/16（平均2.81位） 救済0・喪失0／MARKET_COND 15/16（平均2.94位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 13 | 39,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 8 | 14,860 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 29 | 59,860 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
