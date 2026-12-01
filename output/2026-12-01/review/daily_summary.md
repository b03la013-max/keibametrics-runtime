# 地方版 2026-12-01 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 35／PAPER PFS 109.7%／正式推薦 PFS 38.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 14, 'NONE': 1, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 12 | 115.6 | 21.1 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 5} |
| MIZ | 12 | 177.6 | 67.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |
| OHI | 11 | 21.5 | 24.4 | {'PREDICTION_ROLE_W': 5, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36／本人確認 0
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 109.7%／正式推薦 38.2%／実購入なし
5. Learning：RESULT署名検証 35／学習状態保存 35／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 35 | 37.1% | 68.6% | 37.1% | 17.1% | 11.4% | 14.3% | 31.4% | 1.51 |
| 正式推薦 | 35 | 31.4% | 60.0% | 60.0% | 82.9% | 100.0% | 85.7% | 22.9% | 1.4 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.1%（無作為9.8%、差+27.4）／P2 平均1.0頭 的中17.1%（無作為9.8%、差+7.4）／P3 平均1.0頭 的中11.4%（無作為9.8%、差+1.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為29.3%、差+30.7）／P2 平均5.97頭 的中82.9%（無作為58.1%、差+24.8）／P3 平均10.69頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.54/40（選択性補正込み）・能力順位 14.06/20（35R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.09/40（選択性補正込み）・能力順位 13.03/20（35R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（10.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 2R／的中 18R のうち的中赤字 13R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 44.3%（同じ35Rの実績 109.7%）／券種別 EXACTA 23点 PFS 92.6%／TRIFECTA 40点 PFS 123.0%／TRIO 177点 PFS 134.0%／WIDE 52点 PFS 28.3%／WIN 4点 PFS 62.5%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 172.9% 的中赤字 4/7／SOLID 20R PFS 68.4% 的中赤字 9/11／市場ミラーとの差 35R：実績 109.7% − ミラー 66.9% = Δ 42.8pt（95%区間 -49.1〜152.9、最高1R除き -1.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（35R）／組だけ的中（三連単は外れ）10R・着順まで的中 8R／的中 24R のうち的中赤字 22R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 67.9%（同じ35Rの実績 38.2%）／券種別 EXACTA 657点 PFS 51.8%／TRIFECTA 1443点 PFS 31.9%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 17.2% 的中赤字 9/9／SOLID 20R PFS 53.9% 的中赤字 13/15／市場ミラーとの差 35R：実績 38.2% − ミラー 32.8% = Δ 5.3pt（95%区間 -23.6〜39.4、最高1R除き -6.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 18／予算で削除 0／予想で除外 31／未生成・券種なし 56／役割馬の行き先 {'PURCHASED': 105}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 32／予算で削除 14／予想で除外 26／未生成・券種なし 33／役割馬の行き先 {'BUDGET_COMPRESSED': 103, 'PURCHASED': 271}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 22R、2着が P2 役割 5R）：STATIC 5/13（平均2.69位）／STYLE_COND 4/13（平均2.85位） 救済0・喪失1／MARKET_COND 6/13（平均2.69位） 救済4・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 21R／W外 14R、2着が P2 役割 18R）：STATIC 19/21（平均3.33位）／STYLE_COND 19/21（平均3.19位） 救済0・喪失0／MARKET_COND 18/21（平均2.81位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 22 | 94,520 | RECURRING |
| P1:ROLE_W_MISS | P1 | 14 | 69,770 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 35 | 160,520 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
