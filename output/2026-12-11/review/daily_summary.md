# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 16.1%／正式推薦 PFS 276.7%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'NONE': 4, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KNZ | 1 | 17.1 | 178.0 | {'NONE': 1} |
| NGY | 6 | 15.3 | 181.3 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 3} |
| SON | 9 | 17.6 | 382.0 | {'PREDICTION_ROLE_W': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 24／正式試行 24・発走前送信 24（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 24／Signed FINAL 24／KRS5000 24／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 16.1%／正式推薦 276.7%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 24（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 23.5% | 58.8% | 23.5% | 29.4% | 5.9% | 5.9% | 5.9% | 1.59 |
| 正式推薦 | 17 | 35.3% | 52.9% | 52.9% | 88.2% | 100.0% | 52.9% | 29.4% | 1.82 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中23.5%（無作為9.9%、差+13.6）／P2 平均1.0頭 的中29.4%（無作為9.9%、差+19.5）／P3 平均1.0頭 的中5.9%（無作為9.9%、差-4.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中52.9%（無作為29.8%、差+23.1）／P2 平均6.0頭 的中88.2%（無作為59.7%、差+28.6）／P3 平均10.24頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.24/40（選択性補正込み）・能力順位 14.44/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.82/40（選択性補正込み）・能力順位 14.67/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（12.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）1R・着順まで的中 0R／的中 6R のうち的中赤字 5R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 23.0%（同じ17Rの実績 16.1%）／券種別 EXACTA 13点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 85点 PFS 2.7%／WIDE 24点 PFS 89.6%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 26.7% 的中赤字 5/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 16R：実績 18.0% − ミラー 43.5% = Δ -25.5pt（95%区間 -69.7〜13.8、最高1R除き -36.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）1R・着順まで的中 5R／的中 7R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 43.2%（同じ17Rの実績 276.7%）／券種別 EXACTA 204点 PFS 231.5%／TRIFECTA 306点 PFS 306.8%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 46.5% 的中赤字 1/2／SOLID 10R PFS 442.5% 的中赤字 2/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 16R：実績 294.0% − ミラー 90.7% = Δ 203.3pt（95%区間 -95.8〜693.9、最高1R除き -7.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 1／予算で削除 0／予想で除外 24／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 12／予算で削除 3／予想で除外 20／未生成・券種なし 16／役割馬の行き先 {'BUDGET_COMPRESSED': 72, 'PURCHASED': 102}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 13R、2着が P2 役割 1R）：STATIC 1/4（平均4.5位）／STYLE_COND 1/4（平均4.0位） 救済0・喪失0／MARKET_COND 3/4（平均3.25位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 8R、2着が P2 役割 7R）：STATIC 8/9（平均3.11位）／STYLE_COND 8/9（平均3.22位） 救済0・喪失0／MARKET_COND 8/9（平均3.56位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 24,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 5,270 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 35,270 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
