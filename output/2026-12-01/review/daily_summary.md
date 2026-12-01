# 地方版 2026-12-01 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 36／PAPER PFS 107.2%／正式推薦 PFS 39.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 17, 'PREDICTION_ROLE_W': 14, 'NONE': 2, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 12 | 115.6 | 21.1 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 5} |
| MIZ | 12 | 177.6 | 67.8 | {'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 4} |
| OHI | 12 | 19.9 | 30.8 | {'PREDICTION_ROLE_W': 5, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36／本人確認 0
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 107.2%／正式推薦 39.9%／実購入なし
5. Learning：RESULT署名検証 36／学習状態保存 36／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 36 | 36.1% | 69.4% | 36.1% | 16.7% | 11.1% | 13.9% | 30.6% | 1.5 |
| 正式推薦 | 36 | 33.3% | 61.1% | 61.1% | 83.3% | 100.0% | 86.1% | 25.0% | 1.42 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.1%（無作為9.8%、差+26.4）／P2 平均1.0頭 的中16.7%（無作為9.8%、差+6.9）／P3 平均1.0頭 的中11.1%（無作為9.8%、差+1.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.1%（無作為29.3%、差+31.9）／P2 平均5.97頭 的中83.3%（無作為58.0%、差+25.4）／P3 平均10.69頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.36/40（選択性補正込み）・能力順位 14.09/20（36R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.29/40（選択性補正込み）・能力順位 13.11/20（36R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（9.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 2R／的中 18R のうち的中赤字 13R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 43.5%（同じ36Rの実績 107.2%）／券種別 EXACTA 23点 PFS 92.6%／TRIFECTA 40点 PFS 123.0%／TRIO 182点 PFS 130.3%／WIDE 54点 PFS 27.2%／WIN 4点 PFS 62.5%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 172.9% 的中赤字 4/7／SOLID 21R PFS 65.9% 的中赤字 9/11／市場ミラーとの差 36R：実績 107.2% − ミラー 65.4% = Δ 41.8pt（95%区間 -49.0〜155.0、最高1R除き -1.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（36R）／組だけ的中（三連単は外れ）10R・着順まで的中 9R／的中 25R のうち的中赤字 22R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 66.2%（同じ36Rの実績 39.9%）／券種別 EXACTA 675点 PFS 52.6%／TRIFECTA 1485点 PFS 34.1%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 17.2% 的中赤字 9/9／SOLID 21R PFS 56.2% 的中赤字 13/16／市場ミラーとの差 36R：実績 39.9% − ミラー 34.7% = Δ 5.2pt（95%区間 -23.4〜39.3、最高1R除き -6.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 18／予算で削除 0／予想で除外 32／未生成・券種なし 58／役割馬の行き先 {'PURCHASED': 108}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 34／予算で削除 14／予想で除外 26／未生成・券種なし 34／役割馬の行き先 {'BUDGET_COMPRESSED': 106, 'PURCHASED': 279}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 23R、2着が P2 役割 5R）：STATIC 5/13（平均2.69位）／STYLE_COND 4/13（平均2.85位） 救済0・喪失1／MARKET_COND 6/13（平均2.69位） 救済4・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 14R、2着が P2 役割 19R）：STATIC 20/22（平均3.41位）／STYLE_COND 20/22（平均3.23位） 救済0・喪失0／MARKET_COND 19/22（平均2.86位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 22 | 94,520 | RECURRING |
| P1:ROLE_W_MISS | P1 | 14 | 69,770 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 18,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 36 | 160,520 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
