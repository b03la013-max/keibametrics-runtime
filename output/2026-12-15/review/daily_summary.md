# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 33／PAPER PFS 31.6%／正式推薦 PFS 87.0%
- 第一失敗：{'PREDICTION_ROLE_W': 15, 'NONE': 6, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_P2': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 5 | 7.7 | 56.6 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| KNZ | 6 | 131.9 | 71.1 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |
| KSM | 10 | 20.4 | 47.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |
| MIZ | 12 | 5.2 | 140.8 | {'PREDICTION_ROLE_W': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 37／正式試行 37・発走前送信 37（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 37／Signed FINAL 37／KRS5000 37／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 31.6%／正式推薦 87.0%／実購入なし
5. Learning：RESULT署名検証 33／学習状態保存 33／前Raceの学習状態を結合した正式Race 37（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 33 | 30.3% | 57.6% | 30.3% | 15.2% | 21.2% | 6.1% | 18.2% | 1.52 |
| 正式推薦 | 33 | 24.2% | 54.5% | 54.5% | 81.8% | 100.0% | 54.5% | 21.2% | 1.61 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.3%（無作為11.1%、差+19.2）／P2 平均1.0頭 的中15.2%（無作為11.1%、差+4.0）／P3 平均1.0頭 的中21.2%（無作為11.1%、差+10.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中54.5%（無作為33.4%、差+21.1）／P2 平均6.0頭 的中81.8%（無作為66.8%、差+15.0）／P3 平均9.27頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.76/40（選択性補正込み）・能力順位 13.44/20（33R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.15/40（選択性補正込み）・能力順位 13.19/20（33R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 16R のうち的中赤字 13R／損益分岐の倍率 平均 7.5倍／同じ点数を無作為に選んだ場合の期待PFS 29.5%（同じ33Rの実績 31.6%）／券種別 EXACTA 7点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 169点 PFS 31.3%／WIDE 60点 PFS 35.5%／WIN 2点 PFS 175.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 49.6% 的中赤字 2/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 21R PFS 26.4% 的中赤字 11/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 32R：実績 32.5% − ミラー 58.9% = Δ -26.4pt（95%区間 -53.9〜3.8、最高1R除き -34.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（33R）／組だけ的中（三連単は外れ）1R・着順まで的中 7R／的中 14R のうち的中赤字 8R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 28.2%（同じ33Rの実績 87.0%）／券種別 EXACTA 431点 PFS 76.1%／TRIFECTA 559点 PFS 95.4%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 49.5% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 21R PFS 113.1% 的中赤字 7/11／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 32R：実績 89.7% − ミラー 73.3% = Δ 16.4pt（95%区間 -102.5〜136.4、最高1R除き -25.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 6／予算で削除 0／予想で除外 31／未生成・券種なし 62／役割馬の行き先 {'PURCHASED': 99}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 21／予算で削除 7／予想で除外 38／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 197, 'BUDGET_COMPRESSED': 109}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 23R、2着が P2 役割 4R）：STATIC 4/10（平均3.3位）／STYLE_COND 4/10（平均3.3位） 救済0・喪失0／MARKET_COND 4/10（平均3.3位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 15R、2着が P2 役割 14R）：STATIC 16/18（平均3.22位）／STYLE_COND 15/18（平均3.22位） 救済0・喪失1／MARKET_COND 16/18（平均3.17位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 15 | 45,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 8 | 14,800 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 12,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 33 | 71,800 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
