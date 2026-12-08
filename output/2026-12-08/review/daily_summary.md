# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 38.3%／正式推薦 PFS 84.1%
- 第一失敗：{'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 2 | 14.8 | 2.8 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| KNZ | 2 | 58.0 | 17.3 | {'CAPITAL_EFFICIENCY': 2} |
| MIZ | 9 | 59.8 | 124.5 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| NGY | 3 | 0.0 | 61.4 | {'NONE': 1, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 38.3%／正式推薦 84.1%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 37.5% | 62.5% | 37.5% | 18.8% | 18.8% | 18.8% | 31.2% | 1.44 |
| 正式推薦 | 16 | 31.2% | 68.8% | 68.8% | 87.5% | 100.0% | 81.2% | 62.5% | 1.81 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.5%（無作為9.9%、差+27.6）／P2 平均1.0頭 的中18.8%（無作為9.9%、差+8.8）／P3 平均1.0頭 的中18.8%（無作為9.9%、差+8.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中68.8%（無作為29.8%、差+38.9）／P2 平均6.0頭 的中87.5%（無作為59.6%、差+27.9）／P3 平均10.38頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.31/40（選択性補正込み）・能力順位 13.93/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.51/40（選択性補正込み）・能力順位 14.97/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（9.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 6R のうち的中赤字 5R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 30.9%（同じ16Rの実績 38.3%）／券種別 EXACTA 8点 PFS 42.5%／TRIFECTA 16点 PFS 0.0%／TRIO 82点 PFS 40.4%／WIDE 26点 PFS 47.7%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 344.4% 的中赤字 0/1／SOLID 9R PFS 19.4% 的中赤字 4/4／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 15R：実績 37.2% − ミラー 45.2% = Δ -8.0pt（95%区間 -68.9〜52.0、最高1R除き -33.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）3R・着順まで的中 10R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 33.3%（同じ16Rの実績 84.1%）／券種別 EXACTA 270点 PFS 48.6%／TRIFECTA 690点 PFS 98.0%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 125.0% 的中赤字 2/4／OPEN 1R PFS 450.2% 的中赤字 0/1／SOLID 9R PFS 28.7% 的中赤字 4/5／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 15R：実績 88.9% − ミラー 153.8% = Δ -64.9pt（95%区間 -266.0〜60.0、最高1R除き -101.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 6／予算で削除 0／予想で除外 15／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 20／予算で削除 2／予想で除外 11／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 120, 'BUDGET_COMPRESSED': 46}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 10R、2着が P2 役割 2R）：STATIC 2/6（平均3.0位）／STYLE_COND 1/6（平均3.17位） 救済0・喪失1／MARKET_COND 4/6（平均1.33位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 5R、2着が P2 役割 9R）：STATIC 10/11（平均3.18位）／STYLE_COND 10/11（平均3.27位） 救済0・喪失0／MARKET_COND 9/10（平均2.4位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 32,250 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 21,290 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 62,250 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
