# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 14／PAPER PFS 90.5%／正式推薦 PFS 51.4%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 7 | 147.5 | 88.5 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SON | 7 | 32.6 | 14.2 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 19／正式試行 19・発走前送信 19（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 19／Signed FINAL 19／KRS5000 19／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 90.5%／正式推薦 51.4%／実購入なし
5. Learning：RESULT署名検証 14／学習状態保存 14／前Raceの学習状態を結合した正式Race 19（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 14 | 57.1% | 78.6% | 57.1% | 28.6% | 21.4% | 21.4% | 35.7% | 1.79 |
| 正式推薦 | 14 | 64.3% | 78.6% | 78.6% | 78.6% | 100.0% | 92.9% | 50.0% | 1.64 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中57.1%（無作為10.3%、差+46.8）／P2 平均1.0頭 的中28.6%（無作為10.3%、差+18.3）／P3 平均1.0頭 的中21.4%（無作為10.3%、差+11.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中78.6%（無作為31.0%、差+47.6）／P2 平均6.0頭 的中78.6%（無作為61.9%、差+16.6）／P3 平均9.93頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 19.14/40（選択性補正込み）・能力順位 14.8/20（14R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.09/40（選択性補正込み）・能力順位 14.43/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（10.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 34.2%（同じ14Rの実績 90.5%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 70点 PFS 117.1%／WIDE 22点 PFS 38.2%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 68.3% 的中赤字 1/2／SOLID 7R PFS 119.4% 的中赤字 3/6／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 10R：実績 92.6% − ミラー 107.3% = Δ -14.7pt（95%区間 -119.9〜161.8、最高1R除き -66.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）1R・着順まで的中 7R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 19.7%（同じ14Rの実績 51.4%）／券種別 EXACTA 252点 PFS 38.3%／TRIFECTA 588点 PFS 57.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 27.2% 的中赤字 3/3／SOLID 7R PFS 66.3% 的中赤字 3/6／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 10R：実績 50.5% − ミラー 39.2% = Δ 11.2pt（95%区間 -22.1〜50.6、最高1R除き -0.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 7／予算で削除 0／予想で除外 12／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 42}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 16／予算で削除 3／予想で除外 10／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 109, 'BUDGET_COMPRESSED': 30}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 6R、2着が P2 役割 3R）：STATIC 3/8（平均2.62位）／STYLE_COND 3/8（平均2.75位） 救済0・喪失0／MARKET_COND 2/7（平均1.86位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 3R、2着が P2 役割 8R）：STATIC 9/11（平均3.73位）／STYLE_COND 9/11（平均3.73位） 救済0・喪失0／MARKET_COND 8/8（平均2.5位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 6 | 24,650 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 15,530 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 14 | 48,650 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
