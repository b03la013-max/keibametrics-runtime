# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 42／PAPER PFS 48.7%／正式推薦 PFS 85.7%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'NONE': 8, 'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_P2': 8}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 10 | 13.6 | 69.3 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3} |
| KNZ | 10 | 173.2 | 74.6 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 3} |
| KSM | 10 | 20.4 | 47.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |
| MIZ | 12 | 5.2 | 140.8 | {'PREDICTION_ROLE_W': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 46／正式試行 46・発走前送信 46（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 46／Signed FINAL 46／KRS5000 46／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 48.7%／正式推薦 85.7%／実購入なし
5. Learning：RESULT署名検証 42／学習状態保存 42／前Raceの学習状態を結合した正式Race 46（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 42 | 33.3% | 61.9% | 33.3% | 16.7% | 16.7% | 4.8% | 16.7% | 1.5 |
| 正式推薦 | 42 | 28.6% | 61.9% | 61.9% | 76.2% | 100.0% | 61.9% | 23.8% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.8%、差+22.5）／P2 平均1.0頭 的中16.7%（無作為10.8%、差+5.8）／P3 平均1.0頭 的中16.7%（無作為10.8%、差+5.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.9%（無作為32.5%、差+29.4）／P2 平均6.0頭 的中76.2%（無作為64.9%、差+11.3）／P3 平均9.6頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.93/40（選択性補正込み）・能力順位 13.45/20（42R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.82/40（選択性補正込み）・能力順位 13.35/20（42R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（1.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 18R のうち的中赤字 13R／損益分岐の倍率 平均 7.5倍／同じ点数を無作為に選んだ場合の期待PFS 30.8%（同じ42Rの実績 48.7%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 216点 PFS 47.1%／WIDE 74点 PFS 63.8%／WIN 4点 PFS 87.5%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 32.3% 的中赤字 2/4／OPEN 2R PFS 45.0% 的中赤字 0/1／SOLID 24R PFS 61.3% 的中赤字 11/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 41R：実績 49.8% − ミラー 57.0% = Δ -7.2pt（95%区間 -49.8〜51.2、最高1R除き -30.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（42R）／組だけ的中（三連単は外れ）1R・着順まで的中 10R／的中 18R のうち的中赤字 10R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 27.9%（同じ42Rの実績 85.7%）／券種別 EXACTA 544点 PFS 68.7%／TRIFECTA 716点 PFS 98.6%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 57.7% 的中赤字 2/5／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 24R PFS 113.9% 的中赤字 8/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 41R：実績 87.8% − ミラー 81.7% = Δ 6.1pt（95%区間 -87.0〜100.3、最高1R除き -26.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、42R×3券種）：購入 7／予算で削除 0／予想で除外 41／未生成・券種なし 78／役割馬の行き先 {'PURCHASED': 126}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、42R×3券種）：購入 28／予算で削除 8／予想で除外 48／未生成・券種なし 42／役割馬の行き先 {'PURCHASED': 253, 'BUDGET_COMPRESSED': 150}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 28R、2着が P2 役割 4R）：STATIC 4/14（平均3.5位）／STYLE_COND 4/14（平均3.5位） 救済0・喪失0／MARKET_COND 6/14（平均3.14位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 26R／W外 16R、2着が P2 役割 18R）：STATIC 22/26（平均3.73位）／STYLE_COND 21/26（平均3.65位） 救済0・喪失1／MARKET_COND 23/26（平均2.88位） 救済4・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 17,160 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 8 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 42 | 89,160 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
