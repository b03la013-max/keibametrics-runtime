# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 41／PAPER PFS 69.4%／正式推薦 PFS 28.7%
- 第一失敗：{'PREDICTION_ROLE_P2': 12, 'NONE': 3, 'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 14}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 9 | 151.7 | 51.9 | {'PREDICTION_ROLE_P2': 3, 'NONE': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 12 | 86.3 | 35.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| NGY | 10 | 2.3 | 6.7 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 3} |
| SAG | 10 | 36.9 | 20.8 | {'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 46／正式試行 46・発走前送信 46（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 46／Signed FINAL 46／KRS5000 46／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 69.4%／正式推薦 28.7%／実購入なし
5. Learning：RESULT署名検証 41／学習状態保存 41／前Raceの学習状態を結合した正式Race 46（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 41 | 29.3% | 61.0% | 29.3% | 7.3% | 17.1% | 7.3% | 26.8% | 1.59 |
| 正式推薦 | 41 | 36.6% | 70.7% | 70.7% | 65.9% | 100.0% | 78.0% | 26.8% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.3%（無作為9.2%、差+20.0）／P2 平均1.0頭 的中7.3%（無作為9.2%、差-1.9）／P3 平均1.0頭 的中17.1%（無作為9.2%、差+7.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中70.7%（無作為27.7%、差+43.0）／P2 平均6.0頭 的中65.9%（無作為55.4%、差+10.5）／P3 平均10.93頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.95/40（選択性補正込み）・能力順位 14.16/20（41R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.99/40（選択性補正込み）・能力順位 13.99/20（41R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（5.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）11R・着順まで的中 0R／的中 16R のうち的中赤字 8R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 57.5%（同じ41Rの実績 67.9%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 213点 PFS 75.4%／WIDE 70点 PFS 81.1%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 84.2% 的中赤字 3/8／OPEN 2R PFS 90.0% 的中赤字 0/1／SOLID 16R PFS 48.3% 的中赤字 5/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 40R：実績 69.4% − ミラー 94.9% = Δ -25.5pt（95%区間 -130.6〜62.8、最高1R除き -50.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（41R）／組だけ的中（三連単は外れ）9R・着順まで的中 11R／的中 20R のうち的中赤字 17R／損益分岐の倍率 平均 59.0倍／同じ点数を無作為に選んだ場合の期待PFS 42.6%（同じ41Rの実績 28.2%）／券種別 EXACTA 699点 PFS 28.4%／TRIFECTA 1761点 PFS 28.1%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 18.4% 的中赤字 6/7／OPEN 2R PFS 74.6% 的中赤字 2/2／SOLID 16R PFS 40.7% 的中赤字 9/11／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 40R：実績 28.9% − ミラー 50.4% = Δ -21.4pt（95%区間 -48.2〜-1.0、最高1R除き -22.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 11／予算で削除 0／予想で除外 39／未生成・券種なし 73／役割馬の行き先 {'PURCHASED': 123}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 29／予算で削除 10／予想で除外 45／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 316, 'BUDGET_COMPRESSED': 132}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 29R、2着が P2 役割 1R）：STATIC 1/12（平均4.17位）／STYLE_COND 1/12（平均4.25位） 救済0・喪失0／MARKET_COND 4/12（平均2.67位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 29R／W外 12R、2着が P2 役割 17R）：STATIC 23/29（平均4.14位）／STYLE_COND 22/29（平均4.07位） 救済1・喪失2／MARKET_COND 24/28（平均3.07位） 救済4・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 17 | 59,210 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 12 | 72,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 58,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 41 | 185,210 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
