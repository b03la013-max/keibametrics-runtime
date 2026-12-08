# 地方版 2026-12-08 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 47／PAPER PFS 49.5%／正式推薦 PFS 71.5%
- 第一失敗：{'PREDICTION_ROLE_W': 18, 'CAPITAL_EFFICIENCY': 18, 'PREDICTION_ROLE_P2': 5, 'NONE': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 12 | 35.8 | 27.2 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1, 'NONE': 1} |
| KNZ | 11 | 58.9 | 23.2 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 12 | 50.9 | 68.9 | {'NONE': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 4} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 49.5%／正式推薦 71.5%／実購入なし
5. Learning：RESULT署名検証 47／学習状態保存 47／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 47 | 34.0% | 59.6% | 34.0% | 17.0% | 12.8% | 14.9% | 27.7% | 1.43 |
| 正式推薦 | 47 | 29.8% | 61.7% | 61.7% | 76.6% | 100.0% | 76.6% | 46.8% | 1.64 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.0%（無作為9.7%、差+24.3）／P2 平均1.0頭 的中17.0%（無作為9.7%、差+7.3）／P3 平均1.0頭 的中12.8%（無作為9.7%、差+3.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.7%（無作為29.1%、差+32.6）／P2 平均6.0頭 的中76.6%（無作為58.2%、差+18.3）／P3 平均10.6頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.72/40（選択性補正込み）・能力順位 14.01/20（47R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.55/40（選択性補正込み）・能力順位 14.45/20（47R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（9.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）11R・着順まで的中 2R／的中 17R のうち的中赤字 10R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 43.8%（同じ47Rの実績 49.5%）／券種別 EXACTA 24点 PFS 40.8%／TRIFECTA 48点 PFS 48.5%／TRIO 239点 PFS 46.9%／WIDE 76点 PFS 60.4%／WIN 3点 PFS 70.0%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 38.4% 的中赤字 0/2／OPEN 2R PFS 193.8% 的中赤字 0/1／SOLID 24R PFS 46.0% 的中赤字 9/13／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 46R：実績 49.4% − ミラー 45.5% = Δ 3.9pt（95%区間 -28.6〜39.5、最高1R除き -4.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（47R）／組だけ的中（三連単は外れ）11R・着順まで的中 22R／的中 30R のうち的中赤字 23R／損益分岐の倍率 平均 59.7倍／同じ点数を無作為に選んだ場合の期待PFS 45.6%（同じ47Rの実績 71.1%）／券種別 EXACTA 816点 PFS 57.9%／TRIFECTA 2004点 PFS 76.5%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 62.6% 的中赤字 7/10／OPEN 2R PFS 240.6% 的中赤字 1/2／SOLID 24R PFS 67.2% 的中赤字 14/17／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 46R：実績 72.4% − ミラー 131.1% = Δ -58.7pt（95%区間 -139.5〜9.5、最高1R除き -60.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、47R×3券種）：購入 17／予算で削除 0／予想で除外 45／未生成・券種なし 79／役割馬の行き先 {'PURCHASED': 141}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、47R×3券種）：購入 51／予算で削除 9／予想で除外 38／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 357, 'BUDGET_COMPRESSED': 141}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 31R、2着が P2 役割 3R）：STATIC 3/16（平均3.5位）／STYLE_COND 2/16（平均3.44位） 救済0・喪失1／MARKET_COND 4/16（平均2.62位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 29R／W外 18R、2着が P2 役割 24R）：STATIC 26/29（平均3.1位）／STYLE_COND 26/29（平均3.1位） 救済0・喪失0／MARKET_COND 27/28（平均2.5位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 23 | 92,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 18 | 88,960 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 47 | 192,700 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
