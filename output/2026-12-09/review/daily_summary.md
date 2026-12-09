# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 45／PAPER PFS 28.8%／正式推薦 PFS 80.9%
- 第一失敗：{'NONE': 10, 'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_W': 16, 'PREDICTION_ROLE_P2': 9}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 10 | 101.7 | 49.6 | {'NONE': 3, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 13.5 | 140.0 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 11 | 4.4 | 33.7 | {'PREDICTION_ROLE_W': 4, 'NONE': 2, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 14.4 | 91.3 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 48／正式試行 48・発走前送信 48（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 48／Signed FINAL 48／KRS5000 48／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 28.8%／正式推薦 80.9%／実購入なし
5. Learning：RESULT署名検証 45／学習状態保存 45／前Raceの学習状態を結合した正式Race 48（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 45 | 31.1% | 60.0% | 31.1% | 11.1% | 22.2% | 6.7% | 15.6% | 1.4 |
| 正式推薦 | 45 | 17.8% | 64.4% | 64.4% | 75.6% | 100.0% | 64.4% | 28.9% | 1.51 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.1%（無作為9.3%、差+21.8）／P2 平均1.0頭 的中11.1%（無作為9.3%、差+1.8）／P3 平均1.0頭 的中22.2%（無作為9.3%、差+12.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.4%（無作為27.9%、差+36.6）／P2 平均6.0頭 的中75.6%（無作為55.8%、差+19.8）／P3 平均10.93頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.84/40（選択性補正込み）・能力順位 13.2/20（45R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.76/40（選択性補正込み）・能力順位 13.51/20（45R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（6.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 51.0%（同じ45Rの実績 28.8%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 235点 PFS 31.2%／WIDE 76点 PFS 39.1%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 32R PFS 28.5% 的中赤字 3/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 42.3% 的中赤字 2/3／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 43R：実績 31.5% − ミラー 50.5% = Δ -19.0pt（95%区間 -59.0〜16.9、最高1R除き -27.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（45R）／組だけ的中（三連単は外れ）4R・着順まで的中 13R／的中 20R のうち的中赤字 10R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 39.1%（同じ45Rの実績 80.9%）／券種別 EXACTA 675点 PFS 97.5%／TRIFECTA 2025点 PFS 75.4%／荒れ度（発走前・1番人気オッズ）MID 32R PFS 78.6% 的中赤字 8/15／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 112.8% 的中赤字 2/5／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 43R：実績 84.7% − ミラー 47.0% = Δ 37.7pt（95%区間 -20.3〜108.3、最高1R除き 18.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 7／予算で削除 0／予想で除外 49／未生成・券種なし 79／役割馬の行き先 {'PURCHASED': 135}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 33／予算で削除 9／予想で除外 50／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 336, 'BUDGET_COMPRESSED': 156}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 31R、2着が P2 役割 1R）：STATIC 1/14（平均3.79位）／STYLE_COND 1/14（平均3.79位） 救済0・喪失0／MARKET_COND 4/13（平均3.46位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 29R／W外 16R、2着が P2 役割 20R）：STATIC 23/29（平均4.0位）／STYLE_COND 24/29（平均4.07位） 救済1・喪失0／MARKET_COND 25/28（平均2.93位） 救済4・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 96,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 40,930 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 9 | 54,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 45 | 190,930 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
