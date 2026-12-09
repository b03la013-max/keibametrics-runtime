# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 41／PAPER PFS 22.3%／正式推薦 PFS 84.4%
- 第一失敗：{'NONE': 9, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_W': 15, 'PREDICTION_ROLE_P2': 8}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 8 | 79.6 | 41.6 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 13.5 | 140.0 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 9 | 0.0 | 38.9 | {'PREDICTION_ROLE_W': 4, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3} |
| SON | 12 | 14.4 | 91.3 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 44／正式試行 44・発走前送信 44（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 44／Signed FINAL 44／KRS5000 44／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 22.3%／正式推薦 84.4%／実購入なし
5. Learning：RESULT署名検証 41／学習状態保存 41／前Raceの学習状態を結合した正式Race 44（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 41 | 31.7% | 58.5% | 31.7% | 12.2% | 22.0% | 7.3% | 14.6% | 1.37 |
| 正式推薦 | 41 | 19.5% | 63.4% | 63.4% | 75.6% | 100.0% | 63.4% | 29.3% | 1.49 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.7%（無作為9.4%、差+22.3）／P2 平均1.0頭 的中12.2%（無作為9.4%、差+2.8）／P3 平均1.0頭 的中22.0%（無作為9.4%、差+12.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.4%（無作為28.1%、差+35.3）／P2 平均6.0頭 的中75.6%（無作為56.2%、差+19.4）／P3 平均10.85頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.76/40（選択性補正込み）・能力順位 13.09/20（41R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.57/40（選択性補正込み）・能力順位 13.45/20（41R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（7.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 7R のうち的中赤字 4R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 49.8%（同じ41Rの実績 22.3%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 213点 PFS 25.4%／WIDE 68点 PFS 27.8%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 29R PFS 19.1% 的中赤字 3/5／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 9R PFS 41.6% 的中赤字 1/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 39R：実績 24.7% − ミラー 31.2% = Δ -6.5pt（95%区間 -31.7〜21.5、最高1R除き -15.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（41R）／組だけ的中（三連単は外れ）4R・着順まで的中 12R／的中 18R のうち的中赤字 9R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 40.1%（同じ41Rの実績 84.4%）／券種別 EXACTA 615点 PFS 102.9%／TRIFECTA 1845点 PFS 78.2%／荒れ度（発走前・1番人気オッズ）MID 29R PFS 81.1% 的中赤字 8/14／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 9R PFS 123.0% 的中赤字 1/4／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 39R：実績 88.7% − ミラー 38.0% = Δ 50.7pt（95%区間 -13.4〜126.6、最高1R除き 29.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 6／予算で削除 0／予想で除外 46／未生成・券種なし 71／役割馬の行き先 {'PURCHASED': 123}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 30／予算で削除 8／予想で除外 46／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 305, 'BUDGET_COMPRESSED': 140}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 28R、2着が P2 役割 1R）：STATIC 1/13（平均3.92位）／STYLE_COND 1/13（平均3.92位） 救済0・喪失0／MARKET_COND 3/12（平均3.67位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 26R／W外 15R、2着が P2 役割 18R）：STATIC 21/26（平均4.04位）／STYLE_COND 22/26（平均4.15位） 救済1・喪失0／MARKET_COND 22/25（平均2.92位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 15 | 90,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 36,160 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 8 | 48,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 41 | 174,160 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
