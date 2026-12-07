# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 11／PAPER PFS 53.4%／正式推薦 PFS 18.3%
- 第一失敗：{'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_P2': 1} |
| MIZ | 8 | 77.3 | 25.1 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3} |
| NGY | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| SAG | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 18／正式試行 18・発走前送信 18（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 53.4%／正式推薦 18.3%／実購入なし
5. Learning：RESULT署名検証 11／学習状態保存 11／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 11 | 27.3% | 63.6% | 27.3% | 0.0% | 27.3% | 9.1% | 18.2% | 1.64 |
| 正式推薦 | 11 | 36.4% | 63.6% | 63.6% | 63.6% | 100.0% | 72.7% | 27.3% | 1.45 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.3%（無作為9.6%、差+17.6）／P2 平均1.0頭 的中0.0%（無作為9.6%、差-9.6）／P3 平均1.0頭 的中27.3%（無作為9.6%、差+17.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為28.9%、差+34.7）／P2 平均6.0頭 的中63.6%（無作為57.8%、差+5.8）／P3 平均10.45頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.09/40（選択性補正込み）・能力順位 14.17/20（11R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.73/40（選択性補正込み）・能力順位 13.77/20（11R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（12.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 3R のうち的中赤字 2R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 96.4%（同じ11Rの実績 53.4%）／券種別 EXACTA 6点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 57点 PFS 74.6%／WIDE 18点 PFS 51.7%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 27.7% 的中赤字 1/1／SOLID 6R PFS 72.5% 的中赤字 1/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 10R：実績 57.6% − ミラー 184.0% = Δ -126.4pt（95%区間 -457.1〜89.9、最高1R除き -208.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（11R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 4R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 80.7%（同じ11Rの実績 18.3%）／券種別 EXACTA 180点 PFS 5.1%／TRIFECTA 480点 PFS 23.2%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 21.6% 的中赤字 1/1／SOLID 6R PFS 19.1% 的中赤字 3/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 10R：実績 20.1% − ミラー 45.3% = Δ -25.2pt（95%区間 -115.5〜35.5、最高1R除き -38.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 2／予算で削除 0／予想で除外 13／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 33}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 6／予算で削除 1／予想で除外 15／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 82, 'BUDGET_COMPRESSED': 33}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 8R、2着が P2 役割 0R）：STATIC 0/3（平均3.0位）／STYLE_COND 0/3（平均3.33位） 救済0・喪失0／MARKET_COND 2/3（平均3.0位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 4R、2着が P2 役割 3R）：STATIC 5/7（平均4.29位）／STYLE_COND 4/7（平均4.29位） 救済0・喪失1／MARKET_COND 5/6（平均2.5位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 18,240 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 11,940 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 11 | 53,940 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
