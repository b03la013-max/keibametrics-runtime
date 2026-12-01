# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 32／PAPER PFS 116.0%／正式推薦 PFS 40.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 16, 'PREDICTION_ROLE_W': 12, 'NONE': 1, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 10 | 127.4 | 22.3 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 4} |
| MIZ | 12 | 177.6 | 67.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |
| OHI | 10 | 23.4 | 26.4 | {'PREDICTION_ROLE_W': 4, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 35／正式試行 35・発走前送信 35／本人確認 0
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 116.0%／正式推薦 40.6%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 32 | 34.4% | 65.6% | 34.4% | 15.6% | 12.5% | 12.5% | 31.2% | 1.5 |
| 正式推薦 | 32 | 31.2% | 62.5% | 62.5% | 81.2% | 100.0% | 84.4% | 25.0% | 1.41 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.4%（無作為9.4%、差+24.9）／P2 平均1.0頭 的中15.6%（無作為9.4%、差+6.2）／P3 平均1.0頭 的中12.5%（無作為9.4%、差+3.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.5%（無作為28.3%、差+34.2）／P2 平均6.0頭 的中81.2%（無作為56.6%、差+24.7）／P3 平均10.91頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.06/40（選択性補正込み）・能力順位 14.04/20（32R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.39/40（選択性補正込み）・能力順位 13.02/20（32R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（11.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 2R／的中 16R のうち的中赤字 11R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 45.7%（同じ32Rの実績 116.0%）／券種別 EXACTA 19点 PFS 100.5%／TRIFECTA 40点 PFS 123.0%／TRIO 162点 PFS 143.5%／WIDE 50点 PFS 29.4%／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 172.9% 的中赤字 4/7／SOLID 17R PFS 73.4% 的中赤字 7/9／市場ミラーとの差 32R：実績 116.0% − ミラー 68.1% = Δ 48.0pt（95%区間 -53.6〜166.7、最高1R除き 0.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（32R）／組だけ的中（三連単は外れ）7R・着順まで的中 8R／的中 21R のうち的中赤字 19R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 71.8%（同じ32Rの実績 40.6%）／券種別 EXACTA 603点 PFS 53.0%／TRIFECTA 1317点 PFS 35.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 17.2% 的中赤字 9/9／SOLID 17R PFS 61.4% 的中赤字 10/12／市場ミラーとの差 32R：実績 40.6% − ミラー 31.0% = Δ 9.7pt（95%区間 -22.1〜44.0、最高1R除き -3.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 16／予算で削除 0／予想で除外 28／未生成・券種なし 52／役割馬の行き先 {'PURCHASED': 96}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 29／予算で削除 13／予想で除外 24／未生成・券種なし 30／役割馬の行き先 {'BUDGET_COMPRESSED': 97, 'PURCHASED': 252}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 21R、2着が P2 役割 4R）：STATIC 4/11（平均2.82位）／STYLE_COND 3/11（平均3.0位） 救済0・喪失1／MARKET_COND 4/11（平均3.0位） 救済3・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 12R、2着が P2 役割 17R）：STATIC 18/20（平均3.45位）／STYLE_COND 18/20（平均3.3位） 救済0・喪失0／MARKET_COND 17/20（平均2.9位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 19 | 78,640 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 59,670 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 32 | 144,640 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
