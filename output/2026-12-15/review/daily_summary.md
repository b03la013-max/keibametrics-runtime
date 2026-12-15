# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 28／PAPER PFS 30.5%／正式推薦 PFS 90.3%
- 第一失敗：{'PREDICTION_ROLE_W': 15, 'NONE': 5, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 3 | 5.2 | 79.2 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| KNZ | 4 | 167.5 | 80.7 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| KSM | 10 | 20.4 | 47.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |
| MIZ | 11 | 2.1 | 136.2 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 33／正式試行 33・発走前送信 33（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 33／Signed FINAL 33／KRS5000 33／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 30.5%／正式推薦 90.3%／実購入なし
5. Learning：RESULT署名検証 29／学習状態保存 29／前Raceの学習状態を結合した正式Race 33（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 28 | 28.6% | 57.1% | 28.6% | 14.3% | 21.4% | 7.1% | 17.9% | 1.46 |
| 正式推薦 | 28 | 28.6% | 46.4% | 46.4% | 82.1% | 100.0% | 46.4% | 17.9% | 1.46 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.6%（無作為11.3%、差+17.3）／P2 平均1.0頭 的中14.3%（無作為11.3%、差+3.0）／P3 平均1.0頭 的中21.4%（無作為11.3%、差+10.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中46.4%（無作為33.9%、差+12.5）／P2 平均6.0頭 的中82.1%（無作為67.8%、差+14.3）／P3 平均9.11頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.21/40（選択性補正込み）・能力順位 13.2/20（28R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.08/40（選択性補正込み）・能力順位 12.78/20（28R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 12R のうち的中赤字 9R／損益分岐の倍率 平均 7.5倍／同じ点数を無作為に選んだ場合の期待PFS 29.8%（同じ28Rの実績 30.5%）／券種別 EXACTA 7点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 144点 PFS 32.3%／WIDE 50点 PFS 28.8%／WIN 2点 PFS 175.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 54.8% 的中赤字 2/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 17R PFS 21.9% 的中赤字 7/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 27R：実績 31.6% − ミラー 62.0% = Δ -30.4pt（95%区間 -64.8〜3.0、最高1R除き -40.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（28R）／組だけ的中（三連単は外れ）1R・着順まで的中 5R／的中 10R のうち的中赤字 5R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 28.6%（同じ28Rの実績 90.3%）／券種別 EXACTA 367点 PFS 67.5%／TRIFECTA 473点 PFS 108.1%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 55.0% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 17R PFS 119.6% 的中赤字 4/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 27R：実績 93.7% − ミラー 81.3% = Δ 12.4pt（95%区間 -123.9〜153.6、最高1R除き -38.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 5／予算で削除 0／予想で除外 27／未生成・券種なし 52／役割馬の行き先 {'PURCHASED': 84}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 15／予算で削除 5／予想で除外 36／未生成・券種なし 28／役割馬の行き先 {'PURCHASED': 167, 'BUDGET_COMPRESSED': 88}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 20R、2着が P2 役割 3R）：STATIC 3/8（平均3.75位）／STYLE_COND 3/8（平均3.75位） 救済0・喪失0／MARKET_COND 2/8（平均3.88位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 15R、2着が P2 役割 10R）：STATIC 12/13（平均3.54位）／STYLE_COND 11/13（平均3.54位） 救済0・喪失1／MARKET_COND 11/13（平均3.69位） 救済1・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 15 | 45,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 10,280 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 28 | 64,280 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
