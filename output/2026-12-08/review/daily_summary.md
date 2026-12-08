# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 34／PAPER PFS 50.1%／正式推薦 PFS 73.9%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_P2': 4, 'NONE': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 7 | 5.9 | 14.2 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2} |
| KNZ | 7 | 87.6 | 24.3 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 8 | 48.9 | 36.6 | {'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 39／正式試行 39・発走前送信 39（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 39／Signed FINAL 39／KRS5000 39／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 50.1%／正式推薦 73.9%／実購入なし
5. Learning：RESULT署名検証 34／学習状態保存 34／前Raceの学習状態を結合した正式Race 39（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 34 | 35.3% | 58.8% | 35.3% | 20.6% | 14.7% | 17.6% | 29.4% | 1.47 |
| 正式推薦 | 34 | 32.4% | 64.7% | 64.7% | 82.4% | 100.0% | 85.3% | 47.1% | 1.71 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.3%（無作為10.0%、差+25.3）／P2 平均1.0頭 的中20.6%（無作為10.0%、差+10.6）／P3 平均1.0頭 的中14.7%（無作為10.0%、差+4.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.7%（無作為30.0%、差+34.7）／P2 平均6.0頭 的中82.4%（無作為60.1%、差+22.3）／P3 平均10.26頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.26/40（選択性補正込み）・能力順位 13.81/20（34R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.73/40（選択性補正込み）・能力順位 14.41/20（34R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（10.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 2R／的中 13R のうち的中赤字 9R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 45.1%（同じ34Rの実績 50.1%）／券種別 EXACTA 17点 PFS 57.6%／TRIFECTA 40点 PFS 58.2%／TRIO 174点 PFS 41.3%／WIDE 56点 PFS 66.4%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 35.4% 的中赤字 0/1／OPEN 2R PFS 193.8% 的中赤字 0/1／SOLID 18R PFS 44.3% 的中赤字 8/10／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 33R：実績 49.9% − ミラー 48.1% = Δ 1.8pt（95%区間 -39.6〜46.7、最高1R除き -9.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（34R）／組だけ的中（三連単は外れ）8R・着順まで的中 16R／的中 24R のうち的中赤字 19R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 37.0%（同じ34Rの実績 73.9%）／券種別 EXACTA 594点 PFS 68.1%／TRIFECTA 1446点 PFS 76.3%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 61.7% 的中赤字 7/9／OPEN 2R PFS 240.6% 的中赤字 1/2／SOLID 18R PFS 67.7% 的中赤字 10/12／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 33R：実績 75.8% − ミラー 124.3% = Δ -48.5pt（95%区間 -142.1〜17.2、最高1R除き -50.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、34R×3券種）：購入 14／予算で削除 0／予想で除外 31／未生成・券種なし 57／役割馬の行き先 {'PURCHASED': 102}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、34R×3券種）：購入 39／予算で削除 8／予想で除外 24／未生成・券種なし 31／役割馬の行き先 {'PURCHASED': 256, 'BUDGET_COMPRESSED': 93}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 22R、2着が P2 役割 3R）：STATIC 3/12（平均3.33位）／STYLE_COND 2/12（平均3.33位） 救済0・喪失1／MARKET_COND 4/12（平均2.08位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 12R、2着が P2 役割 18R）：STATIC 19/22（平均3.36位）／STYLE_COND 19/22（平均3.32位） 救済0・喪失0／MARKET_COND 20/21（平均2.52位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 19 | 79,680 | RECURRING |
| P1:ROLE_W_MISS | P1 | 12 | 54,260 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 34 | 139,680 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
