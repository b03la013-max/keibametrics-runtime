# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 127.9%／正式推薦 PFS 93.2%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 8 | 131.8 | 77.5 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2} |
| OHI | 1 | 813.3 | 819.2 | {'PREDICTION_ROLE_W': 1} |
| SON | 8 | 29.1 | 18.3 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 127.9%／正式推薦 93.2%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 47.1% | 70.6% | 47.1% | 23.5% | 17.6% | 17.6% | 35.3% | 1.65 |
| 正式推薦 | 17 | 58.8% | 70.6% | 70.6% | 76.5% | 100.0% | 94.1% | 47.1% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中47.1%（無作為10.2%、差+36.8）／P2 平均1.0頭 的中23.5%（無作為10.2%、差+13.3）／P3 平均1.0頭 的中17.6%（無作為10.2%、差+7.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中70.6%（無作為30.7%、差+39.9）／P2 平均6.0頭 的中76.5%（無作為61.4%、差+15.1）／P3 平均10.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.65/40（選択性補正込み）・能力順位 14.07/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.01/40（選択性補正込み）・能力順位 13.77/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（8.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 10R のうち的中赤字 5R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 46.2%（同じ17Rの実績 127.9%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 87点 PFS 168.4%／WIDE 28点 PFS 61.1%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 188.1% 的中赤字 1/3／SOLID 8R PFS 108.1% 的中赤字 3/6／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 13R：実績 139.4% − ミラー 85.0% = Δ 54.3pt（95%区間 -90.5〜253.9、最高1R除き -12.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）2R・着順まで的中 8R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 26.9%（同じ17Rの実績 93.2%）／券種別 EXACTA 312点 PFS 63.6%／TRIFECTA 708点 PFS 106.3%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 143.2% 的中赤字 4/5／SOLID 8R PFS 58.0% 的中赤字 3/6／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 13R：実績 105.4% − ミラー 43.2% = Δ 62.2pt（95%区間 -11.4〜180.2、最高1R除き 9.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 8／予算で削除 0／予想で除外 14／未生成・券種なし 29／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 19／予算で削除 4／予想で除外 13／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 133, 'BUDGET_COMPRESSED': 37}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 9R、2着が P2 役割 3R）：STATIC 3/8（平均2.62位）／STYLE_COND 3/8（平均2.75位） 救済0・喪失0／MARKET_COND 2/7（平均1.86位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 5R、2着が P2 役割 8R）：STATIC 9/12（平均4.0位）／STYLE_COND 9/12（平均4.08位） 救済0・喪失0／MARKET_COND 9/9（平均2.67位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 27,830 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 18,710 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 57,830 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
