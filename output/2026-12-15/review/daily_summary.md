# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 32／PAPER PFS 29.8%／正式推薦 PFS 87.9%
- 第一失敗：{'PREDICTION_ROLE_W': 15, 'NONE': 6, 'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 5 | 7.7 | 56.6 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| KNZ | 5 | 140.0 | 73.4 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |
| KSM | 10 | 20.4 | 47.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |
| MIZ | 12 | 5.2 | 140.8 | {'PREDICTION_ROLE_W': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 29.8%／正式推薦 87.9%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 32 | 28.1% | 56.2% | 28.1% | 15.6% | 21.9% | 6.2% | 15.6% | 1.5 |
| 正式推薦 | 32 | 25.0% | 53.1% | 53.1% | 81.2% | 100.0% | 53.1% | 18.8% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.1%（無作為11.0%、差+17.1）／P2 平均1.0頭 的中15.6%（無作為11.0%、差+4.6）／P3 平均1.0頭 的中21.9%（無作為11.0%、差+10.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中53.1%（無作為33.1%、差+20.0）／P2 平均6.0頭 的中81.2%（無作為66.3%、差+15.0）／P3 平均9.34頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.53/40（選択性補正込み）・能力順位 13.37/20（32R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.04/40（選択性補正込み）・能力順位 13.1/20（32R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 15R のうち的中赤字 12R／損益分岐の倍率 平均 7.5倍／同じ点数を無作為に選んだ場合の期待PFS 29.7%（同じ32Rの実績 29.8%）／券種別 EXACTA 7点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 164点 PFS 28.4%／WIDE 58点 PFS 36.7%／WIN 2点 PFS 175.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 49.6% 的中赤字 2/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 20R PFS 23.4% 的中赤字 10/11／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 31R：実績 30.7% − ミラー 57.2% = Δ -26.4pt（95%区間 -53.6〜4.5、最高1R除き -34.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（32R）／組だけ的中（三連単は外れ）1R・着順まで的中 6R／的中 13R のうち的中赤字 7R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 28.8%（同じ32Rの実績 87.9%）／券種別 EXACTA 419点 PFS 77.3%／TRIFECTA 541点 PFS 96.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 49.5% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 20R PFS 115.8% 的中赤字 6/10／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 31R：実績 90.7% − ミラー 73.7% = Δ 17.0pt（95%区間 -97.4〜139.6、最高1R除き -26.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 5／予算で削除 0／予想で除外 31／未生成・券種なし 60／役割馬の行き先 {'PURCHASED': 96}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 19／予算で削除 7／予想で除外 38／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 191, 'BUDGET_COMPRESSED': 108}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 23R、2着が P2 役割 4R）：STATIC 4/9（平均3.44位）／STYLE_COND 4/9（平均3.44位） 救済0・喪失0／MARKET_COND 3/9（平均3.56位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 15R、2着が P2 役割 13R）：STATIC 15/17（平均3.35位）／STYLE_COND 14/17（平均3.35位） 救済0・喪失1／MARKET_COND 15/17（平均3.29位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 15 | 45,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 13,590 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 12,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 32 | 70,590 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
