# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 13／PAPER PFS 94.9%／正式推薦 PFS 52.2%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 7 | 147.5 | 88.5 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SON | 6 | 34.1 | 9.8 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 18／正式試行 18・発走前送信 18（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 94.9%／正式推薦 52.2%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 13 | 61.5% | 76.9% | 61.5% | 30.8% | 23.1% | 23.1% | 38.5% | 1.77 |
| 正式推薦 | 13 | 69.2% | 76.9% | 76.9% | 76.9% | 100.0% | 92.3% | 46.2% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中61.5%（無作為10.2%、差+51.4）／P2 平均1.0頭 的中30.8%（無作為10.2%、差+20.6）／P3 平均1.0頭 的中23.1%（無作為10.2%、差+12.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中76.9%（無作為30.5%、差+46.5）／P2 平均6.0頭 的中76.9%（無作為60.9%、差+16.0）／P3 平均10.08頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 19.77/40（選択性補正込み）・能力順位 14.77/20（13R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.99/40（選択性補正込み）・能力順位 14.58/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（10.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 8R のうち的中赤字 4R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 35.7%（同じ13Rの実績 94.9%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 65点 PFS 126.2%／WIDE 20点 PFS 34.5%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 79.7% 的中赤字 0/1／SOLID 7R PFS 119.4% 的中赤字 3/6／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 9R：実績 98.8% − ミラー 112.1% = Δ -13.3pt（95%区間 -132.9〜173.5、最高1R除き -70.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）1R・着順まで的中 6R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 20.7%（同じ13Rの実績 52.2%）／券種別 EXACTA 234点 PFS 38.8%／TRIFECTA 546点 PFS 57.9%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 23.9% 的中赤字 2/2／SOLID 7R PFS 66.3% 的中赤字 3/6／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 9R：実績 51.6% − ミラー 39.1% = Δ 12.5pt（95%区間 -24.9〜54.8、最高1R除き -0.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 7／予算で削除 0／予想で除外 11／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 39}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 14／予算で削除 3／予想で除外 10／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 102, 'BUDGET_COMPRESSED': 29}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 5R、2着が P2 役割 3R）：STATIC 3/8（平均2.62位）／STYLE_COND 3/8（平均2.75位） 救済0・喪失0／MARKET_COND 2/7（平均1.86位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 3R、2着が P2 役割 7R）：STATIC 8/10（平均3.6位）／STYLE_COND 8/10（平均3.6位） 救済0・喪失0／MARKET_COND 7/7（平均2.43位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 5 | 21,080 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 15,530 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 13 | 45,080 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
