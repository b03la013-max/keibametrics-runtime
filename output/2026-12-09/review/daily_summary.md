# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 29／PAPER PFS 26.2%／正式推薦 PFS 112.3%
- 第一失敗：{'NONE': 8, 'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 9, 'PREDICTION_ROLE_P2': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 4 | 122.9 | 66.5 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 10 | 15.9 | 168.0 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 4 | 0.0 | 53.8 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 11 | 15.7 | 99.7 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 26.2%／正式推薦 112.3%／実購入なし
5. Learning：RESULT署名検証 29／学習状態保存 29／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 29 | 27.6% | 58.6% | 27.6% | 17.2% | 24.1% | 10.3% | 20.7% | 1.52 |
| 正式推薦 | 29 | 24.1% | 69.0% | 69.0% | 75.9% | 100.0% | 69.0% | 41.4% | 1.66 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.6%（無作為9.6%、差+18.0）／P2 平均1.0頭 的中17.2%（無作為9.6%、差+7.7）／P3 平均1.0頭 的中24.1%（無作為9.6%、差+14.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中69.0%（無作為28.7%、差+40.2）／P2 平均6.0頭 的中75.9%（無作為57.5%、差+18.4）／P3 平均10.62頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.38/40（選択性補正込み）・能力順位 13.57/20（29R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.4/40（選択性補正込み）・能力順位 14.11/20（29R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（9.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 50.4%（同じ29Rの実績 26.2%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 149点 PFS 36.2%／WIDE 44点 PFS 19.8%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 19.1% 的中赤字 3/4／SOLID 5R PFS 63.6% 的中赤字 1/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 27R：実績 30.1% − ミラー 31.3% = Δ -1.2pt（95%区間 -36.8〜36.7、最高1R除き -13.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（29R）／組だけ的中（三連単は外れ）4R・着順まで的中 12R／的中 14R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 38.7%（同じ29Rの実績 112.3%）／券種別 EXACTA 435点 PFS 117.7%／TRIFECTA 1305点 PFS 110.6%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 103.9% 的中赤字 6/12／SOLID 5R PFS 194.5% 的中赤字 0/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 27R：実績 120.6% − ミラー 46.9% = Δ 73.7pt（95%区間 -14.8〜177.0、最高1R除き 43.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 6／予算で削除 0／予想で除外 34／未生成・券種なし 47／役割馬の行き先 {'PURCHASED': 87}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、29R×3券種）：購入 26／予算で削除 3／予想で除外 30／未生成・券種なし 28／役割馬の行き先 {'PURCHASED': 217, 'BUDGET_COMPRESSED': 91}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 21R、2着が P2 役割 1R）：STATIC 1/8（平均3.88位）／STYLE_COND 1/8（平均3.75位） 救済0・喪失0／MARKET_COND 3/7（平均3.43位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 9R、2着が P2 役割 14R）：STATIC 17/20（平均3.65位）／STYLE_COND 17/20（平均3.75位） 救済0・喪失0／MARKET_COND 17/19（平均2.68位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 54,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 22,980 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 29 | 112,980 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
