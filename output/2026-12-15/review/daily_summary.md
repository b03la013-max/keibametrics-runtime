# 地方版 2026-12-15 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 46／PAPER PFS 44.7%／正式推薦 PFS 79.8%
- 第一失敗：{'PREDICTION_ROLE_W': 18, 'NONE': 8, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_P2': 9}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 12 | 11.4 | 57.8 | {'PREDICTION_ROLE_W': 3, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 4} |
| KNZ | 12 | 144.7 | 67.9 | {'PREDICTION_ROLE_W': 3, 'NONE': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4} |
| KSM | 10 | 20.4 | 47.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |
| MIZ | 12 | 5.2 | 140.8 | {'PREDICTION_ROLE_W': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 46／正式試行 46・発走前送信 46（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 46／Signed FINAL 46／KRS5000 46／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 44.7%／正式推薦 79.8%／実購入なし
5. Learning：RESULT署名検証 46／学習状態保存 46／前Raceの学習状態を結合した正式Race 46（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 46 | 32.6% | 60.9% | 32.6% | 15.2% | 19.6% | 4.3% | 15.2% | 1.48 |
| 正式推薦 | 46 | 26.1% | 60.9% | 60.9% | 73.9% | 100.0% | 60.9% | 21.7% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.6%（無作為10.6%、差+22.0）／P2 平均1.0頭 的中15.2%（無作為10.6%、差+4.6）／P3 平均1.0頭 的中19.6%（無作為10.6%、差+9.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.9%（無作為31.8%、差+29.1）／P2 平均6.0頭 的中73.9%（無作為63.5%、差+10.4）／P3 平均9.85頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.78/40（選択性補正込み）・能力順位 13.32/20（46R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.79/40（選択性補正込み）・能力順位 13.39/20（46R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（1.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 18R のうち的中赤字 13R／損益分岐の倍率 平均 7.4倍／同じ点数を無作為に選んだ場合の期待PFS 34.8%（同じ46Rの実績 44.7%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 236点 PFS 43.1%／WIDE 82点 PFS 57.6%／WIN 4点 PFS 87.5%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 28.7% 的中赤字 2/4／OPEN 2R PFS 45.0% 的中赤字 0/1／SOLID 26R PFS 56.8% 的中赤字 11/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 45R：実績 45.7% − ミラー 56.6% = Δ -10.9pt（95%区間 -50.9〜42.5、最高1R除き -31.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（46R）／組だけ的中（三連単は外れ）1R・着順まで的中 10R／的中 19R のうち的中赤字 11R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 33.7%（同じ46Rの実績 79.8%）／券種別 EXACTA 594点 PFS 66.5%／TRIFECTA 786点 PFS 89.8%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 55.0% 的中赤字 3/6／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 26R PFS 105.2% 的中赤字 8/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 45R：実績 81.5% − ミラー 80.0% = Δ 1.6pt（95%区間 -83.7〜92.7、最高1R除き -28.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 7／予算で削除 0／予想で除外 45／未生成・券種なし 86／役割馬の行き先 {'PURCHASED': 138}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、46R×3券種）：購入 29／予算で削除 10／予想で除外 54／未生成・券種なし 45／役割馬の行き先 {'PURCHASED': 277, 'BUDGET_COMPRESSED': 176}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 31R、2着が P2 役割 4R）：STATIC 4/15（平均3.73位）／STYLE_COND 4/15（平均3.73位） 救済0・喪失0／MARKET_COND 6/15（平均3.07位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 28R／W外 18R、2着が P2 役割 19R）：STATIC 23/28（平均3.89位）／STYLE_COND 22/28（平均3.82位） 救済0・喪失1／MARKET_COND 25/28（平均2.89位） 救済5・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 18 | 54,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 11 | 18,070 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 9 | 27,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 46 | 99,070 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
