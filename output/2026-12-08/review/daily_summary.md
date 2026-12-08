# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 32／PAPER PFS 44.3%／正式推薦 PFS 76.0%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_P2': 4, 'NONE': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 7 | 5.9 | 14.2 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2} |
| KNZ | 6 | 92.1 | 16.0 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 7 | 25.8 | 41.0 | {'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 38／正式試行 38・発走前送信 38（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 38／Signed FINAL 38／KRS5000 38／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 44.3%／正式推薦 76.0%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 38（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 32 | 31.2% | 56.2% | 31.2% | 21.9% | 15.6% | 18.8% | 25.0% | 1.41 |
| 正式推薦 | 32 | 28.1% | 62.5% | 62.5% | 81.2% | 100.0% | 84.4% | 46.9% | 1.72 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.2%（無作為10.0%、差+21.3）／P2 平均1.0頭 的中21.9%（無作為10.0%、差+11.9）／P3 平均1.0頭 的中15.6%（無作為10.0%、差+5.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.5%（無作為29.9%、差+32.6）／P2 平均6.0頭 的中81.2%（無作為59.9%、差+21.4）／P3 平均10.31頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.66/40（選択性補正込み）・能力順位 13.68/20（32R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.54/40（選択性補正込み）・能力順位 14.37/20（32R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（10.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 2R／的中 11R のうち的中赤字 8R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 46.7%（同じ32Rの実績 44.3%）／券種別 EXACTA 17点 PFS 57.6%／TRIFECTA 40点 PFS 58.2%／TRIO 164点 PFS 33.2%／WIDE 52点 PFS 61.2%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 35.4% 的中赤字 0/1／OPEN 2R PFS 193.8% 的中赤字 0/1／SOLID 16R PFS 33.9% 的中赤字 7/8／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 31R：実績 44.0% − ミラー 49.8% = Δ -5.8pt（95%区間 -46.1〜40.2、最高1R除き -17.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（32R）／組だけ的中（三連単は外れ）8R・着順まで的中 15R／的中 22R のうち的中赤字 17R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 38.9%（同じ32Rの実績 76.0%）／券種別 EXACTA 561点 PFS 68.9%／TRIFECTA 1359点 PFS 79.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 61.7% 的中赤字 7/9／OPEN 2R PFS 240.6% 的中赤字 1/2／SOLID 16R PFS 71.1% 的中赤字 8/10／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 31R：実績 78.1% − ミラー 131.4% = Δ -53.2pt（95%区間 -154.8〜15.8、最高1R除き -55.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 12／予算で削除 0／予想で除外 31／未生成・券種なし 53／役割馬の行き先 {'PURCHASED': 96}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 36／予算で削除 7／予想で除外 24／未生成・券種なし 29／役割馬の行き先 {'PURCHASED': 241, 'BUDGET_COMPRESSED': 89}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 22R、2着が P2 役割 3R）：STATIC 3/10（平均3.6位）／STYLE_COND 2/10（平均3.6位） 救済0・喪失1／MARKET_COND 4/10（平均2.0位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 12R、2着が P2 役割 16R）：STATIC 17/20（平均3.45位）／STYLE_COND 17/20（平均3.45位） 救済0・喪失0／MARKET_COND 18/19（平均2.53位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 17 | 72,480 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 54,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 32 | 132,480 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
