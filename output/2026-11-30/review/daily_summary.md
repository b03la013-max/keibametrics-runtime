# 地方版 2026-11-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 71.9%／正式推薦 PFS 126.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 7, 'NONE': 2, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 6 | 30.8 | 46.6 | {'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 7 | 4.7 | 239.9 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| OHI | 3 | 332.6 | 19.9 | {'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 21／正式試行 21・発走前送信 21／本人確認 0
2. 計算完走：Full29 21／Signed FINAL 21／KRS5000 21／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 71.9%／正式推薦 126.1%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 21（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 62.5% | 81.2% | 62.5% | 6.2% | 25.0% | 12.5% | 25.0% | 1.69 |
| 正式推薦 | 16 | 37.5% | 68.8% | 68.8% | 75.0% | 100.0% | 93.8% | 37.5% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中62.5%（無作為10.6%、差+51.9）／P2 平均1.0頭 的中6.2%（無作為10.6%、差-4.4）／P3 平均1.0頭 的中25.0%（無作為10.6%、差+14.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中68.8%（無作為31.8%、差+36.9）／P2 平均6.0頭 的中75.0%（無作為63.6%、差+11.4）／P3 平均9.94頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.94/40（選択性補正込み）・能力順位 14.38/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.85/40（選択性補正込み）・能力順位 13.71/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（9.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 30.0%（同じ16Rの実績 71.9%）／券種別 EXACTA 6点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 82点 PFS 104.1%／WIDE 28点 PFS 33.9%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 37.6% 的中赤字 2/3／OPEN 3R PFS 304.8% 的中赤字 0/1／SOLID 6R PFS 10.7% 的中赤字 1/1／市場ミラーとの差 16R：実績 71.9% − ミラー 52.4% = Δ 19.5pt（95%区間 -75.2〜137.8、最高1R除き -27.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 26.1%（同じ16Rの実績 126.1%）／券種別 EXACTA 303点 PFS 87.5%／TRIFECTA 657点 PFS 144.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 273.1% 的中赤字 2/4／OPEN 3R PFS 14.6% 的中赤字 2/2／SOLID 6R PFS 10.5% 的中赤字 4/4／市場ミラーとの差 16R：実績 126.1% − ミラー 38.4% = Δ 87.8pt（95%区間 -38.6〜309.2、最高1R除き -16.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 4／予算で削除 0／予想で除外 16／未生成・券種なし 28／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 15／予算で削除 4／予想で除外 13／未生成・券種なし 16／役割馬の行き先 {'BUDGET_COMPRESSED': 38, 'PURCHASED': 121}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 6R、2着が P2 役割 1R）：STATIC 1/10（平均3.7位）／STYLE_COND 1/10（平均3.5位） 救済0・喪失0／MARKET_COND 2/10（平均3.1位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 5R、2着が P2 役割 9R）：STATIC 9/11（平均3.45位）／STYLE_COND 9/11（平均3.45位） 救済0・喪失0／MARKET_COND 10/11（平均2.55位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 8 | 38,380 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 28,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 74,380 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
