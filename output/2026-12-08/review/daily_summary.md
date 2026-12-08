# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 40／PAPER PFS 50.9%／正式推薦 PFS 80.3%
- 第一失敗：{'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 5, 'NONE': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 9 | 35.3 | 33.3 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'NONE': 1} |
| KNZ | 9 | 75.4 | 23.9 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 10 | 40.9 | 74.4 | {'NONE': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 44／正式試行 44・発走前送信 44（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 44／Signed FINAL 44／KRS5000 44／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 50.9%／正式推薦 80.3%／実購入なし
5. Learning：RESULT署名検証 40／学習状態保存 40／前Raceの学習状態を結合した正式Race 44（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 40 | 37.5% | 62.5% | 37.5% | 20.0% | 12.5% | 15.0% | 27.5% | 1.48 |
| 正式推薦 | 40 | 32.5% | 65.0% | 65.0% | 80.0% | 100.0% | 82.5% | 47.5% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.5%（無作為10.0%、差+27.5）／P2 平均1.0頭 的中20.0%（無作為10.0%、差+10.0）／P3 平均1.0頭 的中12.5%（無作為10.0%、差+2.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.0%（無作為29.9%、差+35.1）／P2 平均6.0頭 的中80.0%（無作為59.8%、差+20.2）／P3 平均10.3頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.47/40（選択性補正込み）・能力順位 13.96/20（40R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.78/40（選択性補正込み）・能力順位 14.45/20（40R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（9.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 2R／的中 15R のうち的中赤字 10R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 49.4%（同じ40Rの実績 50.9%）／券種別 EXACTA 19点 PFS 51.6%／TRIFECTA 40点 PFS 58.2%／TRIO 204点 PFS 43.5%／WIDE 66点 PFS 67.4%／WIN 2点 PFS 105.0%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 45.2% 的中赤字 0/2／OPEN 2R PFS 193.8% 的中赤字 0/1／SOLID 20R PFS 42.1% 的中赤字 9/11／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 39R：実績 50.7% − ミラー 42.4% = Δ 8.3pt（95%区間 -31.1〜49.1、最高1R除き -1.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（40R）／組だけ的中（三連単は外れ）8R・着順まで的中 19R／的中 27R のうち的中赤字 20R／損益分岐の倍率 平均 59.7倍／同じ点数を無作為に選んだ場合の期待PFS 51.5%（同じ40Rの実績 79.8%）／券種別 EXACTA 696点 PFS 66.1%／TRIFECTA 1704点 PFS 85.4%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 73.7% 的中赤字 7/10／OPEN 2R PFS 240.6% 的中赤字 1/2／SOLID 20R PFS 73.1% 的中赤字 11/14／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 39R：実績 81.6% − ミラー 108.0% = Δ -26.5pt（95%区間 -111.9〜38.7、最高1R除き -27.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 15／予算で削除 0／予想で除外 37／未生成・券種なし 68／役割馬の行き先 {'PURCHASED': 120}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、40R×3券種）：購入 45／予算で削除 8／予想で除外 30／未生成・券種なし 37／役割馬の行き先 {'PURCHASED': 303, 'BUDGET_COMPRESSED': 109}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 25R、2着が P2 役割 3R）：STATIC 3/15（平均3.47位）／STYLE_COND 2/15（平均3.4位） 救済0・喪失1／MARKET_COND 4/15（平均2.53位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 26R／W外 14R、2着が P2 役割 21R）：STATIC 23/26（平均3.31位）／STYLE_COND 23/26（平均3.27位） 救済0・喪失0／MARKET_COND 24/25（平均2.56位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 20 | 83,010 | RECURRING |
| P1:ROLE_W_MISS | P1 | 14 | 64,960 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 40 | 159,710 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
