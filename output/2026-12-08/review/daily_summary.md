# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 14／PAPER PFS 17.1%／正式推薦 PFS 63.9%
- 第一失敗：{'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 2 | 14.8 | 2.8 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| KNZ | 2 | 58.0 | 17.3 | {'CAPITAL_EFFICIENCY': 2} |
| MIZ | 8 | 14.1 | 83.8 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| NGY | 2 | 0.0 | 92.1 | {'NONE': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 21／正式試行 21・発走前送信 21（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 21／Signed FINAL 21／KRS5000 21／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 17.1%／正式推薦 63.9%／実購入なし
5. Learning：RESULT署名検証 14／学習状態保存 14／前Raceの学習状態を結合した正式Race 21（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 14 | 42.9% | 64.3% | 42.9% | 21.4% | 14.3% | 21.4% | 28.6% | 1.36 |
| 正式推薦 | 14 | 21.4% | 64.3% | 64.3% | 92.9% | 100.0% | 78.6% | 64.3% | 1.86 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.9%（無作為10.1%、差+32.7）／P2 平均1.0頭 的中21.4%（無作為10.1%、差+11.3）／P3 平均1.0頭 的中14.3%（無作為10.1%、差+4.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.3%（無作為30.3%、差+34.0）／P2 平均6.0頭 的中92.9%（無作為60.7%、差+32.2）／P3 平均10.21頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.14/40（選択性補正込み）・能力順位 13.83/20（14R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.07/40（選択性補正込み）・能力順位 15.02/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（10.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 5R のうち的中赤字 5R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 32.7%（同じ14Rの実績 17.1%）／券種別 EXACTA 8点 PFS 42.5%／TRIFECTA 16点 PFS 0.0%／TRIO 70点 PFS 14.3%／WIDE 22点 PFS 20.5%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 21.2% 的中赤字 4/4／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 13R：実績 14.5% − ミラー 49.8% = Δ -35.4pt（95%区間 -90.1〜-2.2、最高1R除き -40.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）3R・着順まで的中 9R／的中 10R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 35.1%（同じ14Rの実績 63.9%）／券種別 EXACTA 237点 PFS 28.4%／TRIFECTA 603点 PFS 77.9%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 125.0% 的中赤字 2/4／SOLID 8R PFS 32.3% 的中赤字 4/5／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 13R：実績 67.9% − ミラー 172.7% = Δ -104.8pt（95%区間 -305.4〜0.0、最高1R除き -108.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 5／予算で削除 0／予想で除外 14／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 42}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 18／予算で削除 1／予想で除外 9／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 106, 'BUDGET_COMPRESSED': 37}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 8R、2着が P2 役割 2R）：STATIC 2/6（平均3.0位）／STYLE_COND 1/6（平均3.17位） 救済0・喪失1／MARKET_COND 4/6（平均1.33位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 5R、2着が P2 役割 8R）：STATIC 9/9（平均2.22位）／STYLE_COND 9/9（平均2.33位） 救済0・喪失0／MARKET_COND 8/8（平均1.5位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 32,250 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 21,290 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 14 | 56,250 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
