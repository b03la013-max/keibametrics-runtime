# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 27／PAPER PFS 53.6%／正式推薦 PFS 84.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 12, 'NONE': 2, 'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 21.8 | 36.9 | {'CAPITAL_EFFICIENCY': 6, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 11 | 5.6 | 154.9 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |
| OHI | 7 | 172.6 | 33.4 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 5} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 31／正式試行 31・発走前送信 31／本人確認 0
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 53.6%／正式推薦 84.0%／実購入なし
5. Learning：RESULT署名検証 27／学習状態保存 27／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 27 | 51.9% | 70.4% | 51.9% | 14.8% | 14.8% | 7.4% | 18.5% | 1.59 |
| 正式推薦 | 27 | 37.0% | 63.0% | 63.0% | 77.8% | 100.0% | 81.5% | 25.9% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中51.9%（無作為9.8%、差+42.0）／P2 平均1.0頭 的中14.8%（無作為9.8%、差+5.0）／P3 平均1.0頭 的中14.8%（無作為9.8%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.0%（無作為29.5%、差+33.4）／P2 平均6.0頭 的中77.8%（無作為59.0%、差+18.7）／P3 平均10.63頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.52/40（選択性補正込み）・能力順位 14.12/20（27R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.84/40（選択性補正込み）・能力順位 13.57/20（27R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（5.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 8R のうち的中赤字 5R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 27.7%（同じ27Rの実績 53.6%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 139点 PFS 70.4%／WIDE 48点 PFS 33.1%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 40.3% 的中赤字 3/5／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 12R PFS 8.3% 的中赤字 2/2／市場ミラーとの差 27R：実績 53.6% − ミラー 74.1% = Δ -20.5pt（95%区間 -93.2〜63.9、最高1R除き -50.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（27R）／組だけ的中（三連単は外れ）7R・着順まで的中 7R／的中 16R のうち的中赤字 13R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 37.9%（同じ27Rの実績 84.0%）／券種別 EXACTA 507点 PFS 66.6%／TRIFECTA 1113点 PFS 92.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 173.8% 的中赤字 3/6／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 12R PFS 11.7% 的中赤字 8/8／市場ミラーとの差 27R：実績 84.0% − ミラー 47.9% = Δ 36.1pt（95%区間 -62.9〜181.8、最高1R除き -26.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 5／予算で削除 0／予想で除外 27／未生成・券種なし 49／役割馬の行き先 {'PURCHASED': 81}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 22／予算で削除 9／予想で除外 23／未生成・券種なし 27／役割馬の行き先 {'BUDGET_COMPRESSED': 82, 'PURCHASED': 205}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 13R、2着が P2 役割 2R）：STATIC 2/14（平均3.86位）／STYLE_COND 2/14（平均3.71位） 救済0・喪失0／MARKET_COND 3/14（平均3.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 10R、2着が P2 役割 14R）：STATIC 14/17（平均3.35位）／STYLE_COND 14/17（平均3.35位） 救済0・喪失0／MARKET_COND 15/17（平均2.88位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 63,140 | RECURRING |
| P1:ROLE_W_MISS | P1 | 10 | 52,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 27 | 129,140 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
