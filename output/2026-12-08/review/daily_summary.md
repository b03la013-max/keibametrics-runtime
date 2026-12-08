# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 36.4%／正式推薦 PFS 79.1%
- 第一失敗：{'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 11.3 | 1.9 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |
| KNZ | 2 | 58.0 | 17.3 | {'CAPITAL_EFFICIENCY': 2} |
| MIZ | 9 | 59.8 | 124.5 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| NGY | 3 | 0.0 | 61.4 | {'NONE': 1, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 25／正式試行 25・発走前送信 25（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 25／Signed FINAL 25／KRS5000 25／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 36.4%／正式推薦 79.1%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 25（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 35.3% | 58.8% | 35.3% | 17.6% | 23.5% | 17.6% | 29.4% | 1.41 |
| 正式推薦 | 17 | 29.4% | 64.7% | 64.7% | 82.4% | 100.0% | 82.4% | 58.8% | 1.76 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.3%（無作為9.9%、差+25.4）／P2 平均1.0頭 的中17.6%（無作為9.9%、差+7.8）／P3 平均1.0頭 的中23.5%（無作為9.9%、差+13.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.7%（無作為29.7%、差+35.0）／P2 平均6.0頭 的中82.4%（無作為59.3%、差+23.0）／P3 平均10.41頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.12/40（選択性補正込み）・能力順位 13.76/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.95/40（選択性補正込み）・能力順位 14.87/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（8.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 6R のうち的中赤字 5R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 35.9%（同じ17Rの実績 36.4%）／券種別 EXACTA 8点 PFS 42.5%／TRIFECTA 16点 PFS 0.0%／TRIO 87点 PFS 38.0%／WIDE 28点 PFS 44.3%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 344.4% 的中赤字 0/1／SOLID 9R PFS 19.4% 的中赤字 4/4／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 16R：実績 35.3% − ミラー 42.9% = Δ -7.6pt（95%区間 -63.3〜50.9、最高1R除き -31.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）3R・着順まで的中 10R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 35.7%（同じ17Rの実績 79.1%）／券種別 EXACTA 291点 PFS 45.1%／TRIFECTA 729点 PFS 92.7%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 104.1% 的中赤字 2/4／OPEN 1R PFS 450.2% 的中赤字 0/1／SOLID 9R PFS 28.7% 的中赤字 4/5／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 16R：実績 83.3% − ミラー 144.2% = Δ -60.9pt（95%区間 -249.3〜70.6、最高1R除き -95.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 6／予算で削除 0／予想で除外 16／未生成・券種なし 29／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 20／予算で削除 2／予想で除外 13／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 128, 'BUDGET_COMPRESSED': 49}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 11R、2着が P2 役割 2R）：STATIC 2/6（平均3.0位）／STYLE_COND 1/6（平均3.17位） 救済0・喪失1／MARKET_COND 4/6（平均1.33位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 6R、2着が P2 役割 9R）：STATIC 10/11（平均3.18位）／STYLE_COND 10/11（平均3.27位） 救済0・喪失0／MARKET_COND 9/10（平均2.4位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 32,250 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 27,290 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 68,250 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
