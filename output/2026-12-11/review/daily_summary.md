# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 15／PAPER PFS 17.2%／正式推薦 PFS 299.0%
- 第一失敗：{'PREDICTION_ROLE_W': 7, 'NONE': 3, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KNZ | 1 | 17.1 | 178.0 | {'NONE': 1} |
| NGY | 5 | 18.3 | 173.8 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 3} |
| SON | 8 | 18.3 | 429.8 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 22／正式試行 22・発走前送信 22（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 17.2%／正式推薦 299.0%／実購入なし
5. Learning：RESULT署名検証 15／学習状態保存 15／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 15 | 26.7% | 60.0% | 26.7% | 26.7% | 6.7% | 6.7% | 0.0% | 1.53 |
| 正式推薦 | 15 | 33.3% | 53.3% | 53.3% | 86.7% | 100.0% | 53.3% | 26.7% | 1.73 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.7%（無作為10.0%、差+16.7）／P2 平均1.0頭 的中26.7%（無作為10.0%、差+16.7）／P3 平均1.0頭 的中6.7%（無作為10.0%、差-3.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中53.3%（無作為29.9%、差+23.4）／P2 平均6.0頭 的中86.7%（無作為59.8%、差+26.8）／P3 平均10.2頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.33/40（選択性補正込み）・能力順位 14.37/20（15R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.56/40（選択性補正込み）・能力順位 14.33/20（15R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（9.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 5R のうち的中赤字 4R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 25.9%（同じ15Rの実績 17.2%）／券種別 EXACTA 10点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 75点 PFS 0.0%／WIDE 22点 PFS 97.7%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 0.0% 的中赤字 0/0／SOLID 9R PFS 29.5% 的中赤字 4/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 14R：実績 19.7% − ミラー 50.6% = Δ -30.8pt（95%区間 -78.1〜14.4、最高1R除き -44.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（15R）／組だけ的中（三連単は外れ）0R・着順まで的中 4R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 47.6%（同じ15Rの実績 299.0%）／券種別 EXACTA 180点 PFS 254.2%／TRIFECTA 270点 PFS 328.9%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 12.1% 的中赤字 1/1／SOLID 9R PFS 491.7% 的中赤字 2/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 14R：実績 320.4% − ミラー 90.7% = Δ 229.7pt（95%区間 -108.4〜758.3、最高1R除き -11.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 0／予算で削除 0／予想で除外 21／未生成・券種なし 24／役割馬の行き先 {'PURCHASED': 45}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 10／予算で削除 3／予想で除外 18／未生成・券種なし 14／役割馬の行き先 {'BUDGET_COMPRESSED': 63, 'PURCHASED': 90}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 11R、2着が P2 役割 1R）：STATIC 1/4（平均4.5位）／STYLE_COND 1/4（平均4.0位） 救済0・喪失0／MARKET_COND 3/4（平均3.25位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 7R、2着が P2 役割 6R）：STATIC 7/8（平均3.38位）／STYLE_COND 7/8（平均3.5位） 救済0・喪失0／MARKET_COND 7/8（平均3.38位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 21,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 5,270 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 15 | 32,270 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
