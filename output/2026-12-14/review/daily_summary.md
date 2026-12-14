# 地方版 2026-12-14 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 10／PAPER PFS 153.7%／正式推薦 PFS 8.0%
- 第一失敗：{'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KNZ | 1 | 227.1 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| MIZ | 8 | 162.3 | 10.0 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 16／正式試行 16・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 16／Signed FINAL 16／KRS5000 16／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 153.7%／正式推薦 8.0%／実購入なし
5. Learning：RESULT署名検証 10／学習状態保存 10／前Raceの学習状態を結合した正式Race 16（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 10 | 50.0% | 60.0% | 50.0% | 50.0% | 20.0% | 30.0% | 50.0% | 1.8 |
| 正式推薦 | 10 | 40.0% | 50.0% | 50.0% | 70.0% | 100.0% | 50.0% | 0.0% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為9.9%、差+40.1）／P2 平均1.0頭 的中50.0%（無作為9.9%、差+40.1）／P3 平均1.0頭 的中20.0%（無作為9.9%、差+10.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為29.6%、差+20.4）／P2 平均6.0頭 的中70.0%（無作為59.1%、差+10.9）／P3 平均10.3頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 20.0/40（選択性補正込み）・能力順位 15.04/20（10R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.42/40（選択性補正込み）・能力順位 12.76/20（10R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（18.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 6R のうち的中赤字 1R／損益分岐の倍率 平均 9.8倍／同じ点数を無作為に選んだ場合の期待PFS 17.9%（同じ10Rの実績 153.7%）／券種別 EXACTA 11点 PFS 228.2%／TRIFECTA 24点 PFS 252.9%／TRIO 50点 PFS 112.0%／WIDE 12点 PFS 73.3%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 198.2% 的中赤字 1/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 8R：実績 162.0% − ミラー 75.2% = Δ 86.8pt（95%区間 -19.1〜170.3、最高1R除き 44.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（10R）／組だけ的中（三連単は外れ）1R・着順まで的中 0R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 15.4%（同じ10Rの実績 8.0%）／券種別 EXACTA 136点 PFS 17.6%／TRIFECTA 164点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 11.4% 的中赤字 3/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 8R：実績 10.0% − ミラー 64.5% = Δ -54.5pt（95%区間 -128.9〜-6.6、最高1R除き -62.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 9／予算で削除 0／予想で除外 8／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 30}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 3／予算で削除 4／予想で除外 14／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 60, 'BUDGET_COMPRESSED': 43}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 5R、2着が P2 役割 3R）：STATIC 3/5（平均1.6位）／STYLE_COND 1/5（平均2.0位） 救済0・喪失2／MARKET_COND 0/4（平均3.25位） 救済0・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 5R、2着が P2 役割 3R）：STATIC 3/5（平均5.0位）／STYLE_COND 3/5（平均4.8位） 救済0・喪失0／MARKET_COND 4/4（平均3.25位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 5 | 15,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 6,610 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 10 | 27,610 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
