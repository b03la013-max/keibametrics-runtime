# 地方版 2026-12-06 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 6／PAPER PFS 38.2%／正式推薦 PFS 15.4%
- 第一失敗：{'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 3 | 0.0 | 2.8 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 2} |
| SAG | 3 | 65.0 | 27.9 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 23R／PAPER発走前送信 21／正式試行 15・発走前送信 15（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 15／Signed FINAL 15／KRS5000 15／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 38.2%／正式推薦 15.4%／実購入なし
5. Learning：RESULT署名検証 6／学習状態保存 6／前Raceの学習状態を結合した正式Race 15（Production変更なし）
6. 障害・改善：停止 {'KOC_12': 'DELIVERY_SUBMITTED', 'SAG_11': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 6 | 50.0% | 66.7% | 50.0% | 16.7% | 0.0% | 16.7% | 16.7% | 1.0 |
| 正式推薦 | 6 | 33.3% | 66.7% | 66.7% | 66.7% | 100.0% | 100.0% | 16.7% | 1.33 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為9.8%、差+40.2）／P2 平均1.0頭 的中16.7%（無作為9.8%、差+6.9）／P3 平均1.0頭 的中0.0%（無作為9.8%、差-9.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為29.4%、差+37.2）／P2 平均6.0頭 的中66.7%（無作為58.9%、差+7.8）／P3 平均10.33頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.67/40（選択性補正込み）・能力順位 12.99/20（6R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.06/40（選択性補正込み）・能力順位 11.88/20（6R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（11.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 1R／的中 1R のうち的中赤字 0R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 28.6%（同じ6Rの実績 38.2%）／券種別 EXACTA 3点 PFS 80.0%／TRIFECTA 8点 PFS 141.2%／TRIO 30点 PFS 19.3%／WIDE 10点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 0.0% 的中赤字 0/0／SOLID 2R PFS 84.8% 的中赤字 0/1／市場ミラーとの差 6R：実績 38.2% − ミラー 20.4% = Δ 17.8pt（95%区間 -62.1〜82.3、最高1R除き -29.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（6R）／組だけ的中（三連単は外れ）1R・着順まで的中 1R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 27.9%（同じ6Rの実績 15.4%）／券種別 EXACTA 108点 PFS 40.7%／TRIFECTA 252点 PFS 4.5%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 15.2% 的中赤字 1/1／SOLID 2R PFS 15.6% 的中赤字 2/2／市場ミラーとの差 6R：実績 15.4% − ミラー 96.4% = Δ -81.0pt（95%区間 -134.5〜-23.7、最高1R除き -72.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、6R×3券種）：購入 3／予算で削除 0／予想で除外 5／未生成・券種なし 10／役割馬の行き先 {'PURCHASED': 18}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、6R×3券種）：購入 4／予算で削除 3／予想で除外 7／未生成・券種なし 4／役割馬の行き先 {'PURCHASED': 48, 'BUDGET_COMPRESSED': 14}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 3R、2着が P2 役割 1R）：STATIC 1/3（平均4.67位）／STYLE_COND 1/3（平均4.33位） 救済0・喪失0／MARKET_COND 0/3（平均3.33位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 2R、2着が P2 役割 2R）：STATIC 2/4（平均5.75位）／STYLE_COND 2/4（平均5.75位） 救済0・喪失0／MARKET_COND 4/4（平均3.25位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 3 | 12,470 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_W_MISS | P1 | 2 | 11,500 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 6 | 30,470 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
