# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 35／PAPER PFS 56.4%／正式推薦 PFS 71.8%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_P2': 5, 'NONE': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 8 | 39.1 | 12.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| KNZ | 7 | 87.6 | 24.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 8 | 48.9 | 36.6 | {'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 40／正式試行 40・発走前送信 40（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 40／Signed FINAL 40／KRS5000 40／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 56.4%／正式推薦 71.8%／実購入なし
5. Learning：RESULT署名検証 35／学習状態保存 35／前Raceの学習状態を結合した正式Race 40（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 35 | 37.1% | 60.0% | 37.1% | 20.0% | 14.3% | 17.1% | 31.4% | 1.49 |
| 正式推薦 | 35 | 31.4% | 65.7% | 65.7% | 80.0% | 100.0% | 85.7% | 45.7% | 1.69 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.1%（無作為10.0%、差+27.2）／P2 平均1.0頭 的中20.0%（無作為10.0%、差+10.0）／P3 平均1.0頭 的中14.3%（無作為10.0%、差+4.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.7%（無作為29.9%、差+35.8）／P2 平均6.0頭 的中80.0%（無作為59.8%、差+20.2）／P3 平均10.31頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.49/40（選択性補正込み）・能力順位 13.92/20（35R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.74/40（選択性補正込み）・能力順位 14.42/20（35R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（10.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 2R／的中 14R のうち的中赤字 9R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 44.4%（同じ35Rの実績 56.4%）／券種別 EXACTA 17点 PFS 57.6%／TRIFECTA 40点 PFS 58.2%／TRIO 179点 PFS 49.6%／WIDE 58点 PFS 72.9%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 55.3% 的中赤字 0/2／OPEN 2R PFS 193.8% 的中赤字 0/1／SOLID 18R PFS 44.3% 的中赤字 8/10／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 34R：実績 56.3% − ミラー 46.9% = Δ 9.4pt（95%区間 -33.2〜53.7、最高1R除き -1.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（35R）／組だけ的中（三連単は外れ）8R・着順まで的中 16R／的中 24R のうち的中赤字 19R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 36.0%（同じ35Rの実績 71.8%）／券種別 EXACTA 612点 PFS 66.1%／TRIFECTA 1488点 PFS 74.2%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 57.3% 的中赤字 7/9／OPEN 2R PFS 240.6% 的中赤字 1/2／SOLID 18R PFS 67.7% 的中赤字 10/12／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 34R：実績 73.6% − ミラー 122.9% = Δ -49.4pt（95%区間 -141.1〜15.1、最高1R除き -50.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 15／予算で削除 0／予想で除外 31／未生成・券種なし 59／役割馬の行き先 {'PURCHASED': 105}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 39／予算で削除 8／予想で除外 26／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 264, 'BUDGET_COMPRESSED': 97}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 22R、2着が P2 役割 3R）：STATIC 3/13（平均3.38位）／STYLE_COND 2/13（平均3.31位） 救済0・喪失1／MARKET_COND 4/13（平均2.08位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 12R、2着が P2 役割 18R）：STATIC 20/23（平均3.48位）／STYLE_COND 20/23（平均3.39位） 救済0・喪失0／MARKET_COND 21/22（平均2.5位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 19 | 79,680 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 54,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 35 | 145,680 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
