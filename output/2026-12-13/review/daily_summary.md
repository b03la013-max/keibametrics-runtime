# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 11／PAPER PFS 50.8%／正式推薦 PFS 38.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 5 | 54.7 | 42.5 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| KOC | 3 | 49.5 | 14.6 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |
| SAG | 3 | 42.4 | 57.0 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 16／正式試行 17・発走前送信 17（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 17／Signed FINAL 17／KRS5000 17／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 50.8%／正式推薦 38.8%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 17（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 11 | 63.6% | 72.7% | 63.6% | 27.3% | 18.2% | 18.2% | 36.4% | 1.91 |
| 正式推薦 | 11 | 36.4% | 63.6% | 63.6% | 90.9% | 100.0% | 63.6% | 36.4% | 1.64 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中63.6%（無作為11.5%、差+52.2）／P2 平均1.0頭 的中27.3%（無作為11.5%、差+15.8）／P3 平均1.0頭 的中18.2%（無作為11.5%、差+6.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為34.4%、差+29.3）／P2 平均6.0頭 的中90.9%（無作為68.7%、差+22.2）／P3 平均8.91頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 20.45/40（選択性補正込み）・能力順位 14.71/20（11R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.76/40（選択性補正込み）・能力順位 13.7/20（11R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（12.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 2R／的中 5R のうち的中赤字 2R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 39.9%（同じ11Rの実績 50.8%）／券種別 EXACTA 6点 PFS 93.3%／TRIFECTA 16点 PFS 83.8%／TRIO 55点 PFS 39.6%／WIDE 18点 PFS 41.7%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 37.1% 的中赤字 0/1／SOLID 7R PFS 56.6% 的中赤字 2/4／市場ミラーとの差 11R：実績 50.8% − ミラー 57.5% = Δ -6.6pt（95%区間 -52.5〜23.8、最高1R除き -19.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（11R）／組だけ的中（三連単は外れ）0R・着順まで的中 4R／的中 6R のうち的中赤字 5R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 16.9%（同じ11Rの実績 38.8%）／券種別 EXACTA 142点 PFS 42.3%／TRIFECTA 188点 PFS 36.2%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 35.5% 的中赤字 2/2／SOLID 7R PFS 40.7% 的中赤字 3/4／市場ミラーとの差 11R：実績 38.8% − ミラー 47.0% = Δ -8.2pt（95%区間 -42.5〜22.2、最高1R除き -9.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 8／予算で削除 0／予想で除外 7／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 33}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 10／予算で削除 2／予想で除外 10／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 66, 'BUDGET_COMPRESSED': 32}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 4R、2着が P2 役割 3R）：STATIC 3/7（平均3.0位）／STYLE_COND 4/7（平均2.86位） 救済1・喪失0／MARKET_COND 1/7（平均2.57位） 救済1・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 4R、2着が P2 役割 6R）：STATIC 6/7（平均3.14位）／STYLE_COND 6/7（平均3.29位） 救済0・喪失0／MARKET_COND 7/7（平均2.29位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 5 | 6,660 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 12,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 11 | 21,660 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
