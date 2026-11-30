# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 28／PAPER PFS 51.4%／正式推薦 PFS 81.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 12, 'NONE': 2, 'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 21.8 | 36.9 | {'CAPITAL_EFFICIENCY': 6, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 12 | 5.1 | 142.0 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |
| OHI | 7 | 172.6 | 33.4 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 5} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 32／正式試行 32・発走前送信 32／本人確認 0
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 51.4%／正式推薦 81.0%／実購入なし
5. Learning：RESULT署名検証 28／学習状態保存 28／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 28 | 53.6% | 71.4% | 53.6% | 14.3% | 14.3% | 7.1% | 17.9% | 1.57 |
| 正式推薦 | 28 | 35.7% | 64.3% | 64.3% | 75.0% | 100.0% | 82.1% | 25.0% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中53.6%（無作為9.8%、差+43.8）／P2 平均1.0頭 的中14.3%（無作為9.8%、差+4.5）／P3 平均1.0頭 的中14.3%（無作為9.8%、差+4.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.3%（無作為29.4%、差+34.9）／P2 平均6.0頭 的中75.0%（無作為58.7%、差+16.3）／P3 平均10.68頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.54/40（選択性補正込み）・能力順位 14.03/20（28R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.78/40（選択性補正込み）・能力順位 13.54/20（28R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（5.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 8R のうち的中赤字 5R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 33.3%（同じ28Rの実績 51.4%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 146点 PFS 67.0%／WIDE 50点 PFS 31.8%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 36.6% 的中赤字 3/5／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 12R PFS 8.3% 的中赤字 2/2／市場ミラーとの差 28R：実績 51.4% − ミラー 71.1% = Δ -19.6pt（95%区間 -99.4〜61.5、最高1R除き -48.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（28R）／組だけ的中（三連単は外れ）7R・着順まで的中 7R／的中 16R のうち的中赤字 13R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 39.5%（同じ28Rの実績 81.0%）／券種別 EXACTA 525点 PFS 64.3%／TRIFECTA 1155点 PFS 88.7%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 160.4% 的中赤字 3/6／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 12R PFS 11.7% 的中赤字 8/8／市場ミラーとの差 28R：実績 81.0% − ミラー 46.2% = Δ 34.9pt（95%区間 -59.1〜169.1、最高1R除き -25.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 5／予算で削除 0／予想で除外 28／未生成・券種なし 51／役割馬の行き先 {'PURCHASED': 84}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 22／予算で削除 9／予想で除外 25／未生成・券種なし 28／役割馬の行き先 {'BUDGET_COMPRESSED': 87, 'PURCHASED': 212}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 13R、2着が P2 役割 2R）：STATIC 2/15（平均4.13位）／STYLE_COND 2/15（平均4.0位） 救済0・喪失0／MARKET_COND 3/15（平均3.73位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 10R、2着が P2 役割 14R）：STATIC 15/18（平均3.5位）／STYLE_COND 15/18（平均3.5位） 救済0・喪失0／MARKET_COND 15/18（平均3.11位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 63,140 | RECURRING |
| P1:ROLE_W_MISS | P1 | 10 | 52,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 28 | 135,140 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
