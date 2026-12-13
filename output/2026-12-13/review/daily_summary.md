# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 39.4%／正式推薦 PFS 47.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 6 | 48.3 | 39.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| KOC | 6 | 38.3 | 7.3 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |
| SAG | 5 | 25.4 | 107.0 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 22／正式試行 22・発走前送信 22（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 39.4%／正式推薦 47.8%／実購入なし
5. Learning：RESULT署名検証 18／学習状態保存 18／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 52.9% | 70.6% | 52.9% | 23.5% | 11.8% | 11.8% | 29.4% | 1.71 |
| 正式推薦 | 17 | 35.3% | 64.7% | 64.7% | 88.2% | 100.0% | 64.7% | 29.4% | 1.65 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中52.9%（無作為11.0%、差+41.9）／P2 平均1.0頭 的中23.5%（無作為11.0%、差+12.5）／P3 平均1.0頭 的中11.8%（無作為11.0%、差+0.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.7%（無作為33.0%、差+31.7）／P2 平均6.0頭 的中88.2%（無作為66.1%、差+22.2）／P3 平均9.29頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.29/40（選択性補正込み）・能力順位 14.41/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.4/40（選択性補正込み）・能力順位 14.02/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（8.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 36.3%（同じ17Rの実績 39.4%）／券種別 EXACTA 6点 PFS 93.3%／TRIFECTA 16点 PFS 83.8%／TRIO 85点 PFS 30.0%／WIDE 30点 PFS 31.7%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 18.6% 的中赤字 0/1／SOLID 9R PFS 53.8% 的中赤字 3/5／市場ミラーとの差 17R：実績 39.4% − ミラー 61.9% = Δ -22.5pt（95%区間 -63.7〜8.6、最高1R除き -32.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）1R・着順まで的中 5R／的中 9R のうち的中赤字 6R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 16.8%（同じ17Rの実績 47.8%）／券種別 EXACTA 220点 PFS 67.7%／TRIFECTA 290点 PFS 32.8%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 53.0% 的中赤字 3/4／SOLID 9R PFS 43.3% 的中赤字 3/5／市場ミラーとの差 17R：実績 47.8% − ミラー 41.1% = Δ 6.7pt（95%区間 -30.3〜48.4、最高1R除き -9.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 9／予算で削除 0／予想で除外 12／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 14／予算で削除 4／予想で除外 16／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 102, 'BUDGET_COMPRESSED': 56}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 8R、2着が P2 役割 3R）：STATIC 3/9（平均3.56位）／STYLE_COND 4/9（平均3.44位） 救済1・喪失0／MARKET_COND 2/9（平均2.44位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 6R、2着が P2 役割 9R）：STATIC 9/11（平均3.45位）／STYLE_COND 9/11（平均3.64位） 救済0・喪失0／MARKET_COND 10/11（平均2.73位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 18,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 8,990 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 32,990 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
