# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 9／PAPER PFS 44.9%／正式推薦 PFS 22.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 4 | 56.5 | 15.8 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 2} |
| KOC | 3 | 49.5 | 14.6 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |
| SAG | 2 | 0.0 | 49.2 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 15／正式試行 15・発走前送信 15（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 15／Signed FINAL 15／KRS5000 15／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 44.9%／正式推薦 22.8%／実購入なし
5. Learning：RESULT署名検証 9／学習状態保存 9／前Raceの学習状態を結合した正式Race 15（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 9 | 55.6% | 66.7% | 55.6% | 33.3% | 22.2% | 22.2% | 33.3% | 1.89 |
| 正式推薦 | 9 | 22.2% | 55.6% | 55.6% | 88.9% | 100.0% | 55.6% | 22.2% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中55.6%（無作為11.6%、差+43.9）／P2 平均1.0頭 的中33.3%（無作為11.6%、差+21.7）／P3 平均1.0頭 的中22.2%（無作為11.6%、差+10.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.6%（無作為34.9%、差+20.6）／P2 平均6.0頭 的中88.9%（無作為69.9%、差+19.0）／P3 平均8.78頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 20.22/40（選択性補正込み）・能力順位 14.68/20（9R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.38/40（選択性補正込み）・能力順位 12.99/20（9R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（14.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）1R・着順まで的中 2R／的中 3R のうち的中赤字 1R／損益分岐の倍率 平均 9.0倍／同じ点数を無作為に選んだ場合の期待PFS 43.4%（同じ9Rの実績 44.9%）／券種別 EXACTA 6点 PFS 93.3%／TRIFECTA 16点 PFS 83.8%／TRIO 45点 PFS 33.1%／WIDE 14点 PFS 17.9%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 37.1% 的中赤字 0/1／SOLID 5R PFS 49.1% 的中赤字 1/2／市場ミラーとの差 9R：実績 44.9% − ミラー 33.8% = Δ 11.1pt（95%区間 -14.3〜31.4、最高1R除き 0.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（9R）／組だけ的中（三連単は外れ）0R・着順まで的中 2R／的中 4R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 19.3%（同じ9Rの実績 22.8%）／券種別 EXACTA 115点 PFS 41.9%／TRIFECTA 155点 PFS 8.6%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 35.5% 的中赤字 2/2／SOLID 5R PFS 12.7% 的中赤字 2/2／市場ミラーとの差 9R：実績 22.8% − ミラー 32.9% = Δ -10.0pt（95%区間 -53.4〜29.3、最高1R除き -23.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 7／予算で削除 0／予想で除外 6／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 27}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 6／予算で削除 2／予想で除外 10／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 54, 'BUDGET_COMPRESSED': 25}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 4R、2着が P2 役割 3R）：STATIC 3/5（平均2.4位）／STYLE_COND 3/5（平均2.4位） 救済0・喪失0／MARKET_COND 0/5（平均3.0位） 救済0・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 4R、2着が P2 役割 4R）：STATIC 4/5（平均3.0位）／STYLE_COND 4/5（平均3.2位） 救済0・喪失0／MARKET_COND 5/5（平均2.6位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 12,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 5,840 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 9 | 20,840 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
