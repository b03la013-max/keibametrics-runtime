# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 41／PAPER PFS 49.8%／正式推薦 PFS 85.8%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'NONE': 8, 'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_P2': 8}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 9 | 15.0 | 68.1 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3} |
| KNZ | 10 | 173.2 | 74.6 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 3} |
| KSM | 10 | 20.4 | 47.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |
| MIZ | 12 | 5.2 | 140.8 | {'PREDICTION_ROLE_W': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 45／正式試行 45・発走前送信 45（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 45／Signed FINAL 45／KRS5000 45／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 49.8%／正式推薦 85.8%／実購入なし
5. Learning：RESULT署名検証 41／学習状態保存 41／前Raceの学習状態を結合した正式Race 45（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 41 | 31.7% | 61.0% | 31.7% | 17.1% | 17.1% | 4.9% | 17.1% | 1.49 |
| 正式推薦 | 41 | 26.8% | 61.0% | 61.0% | 75.6% | 100.0% | 61.0% | 22.0% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.7%（無作為10.8%、差+20.9）／P2 平均1.0頭 的中17.1%（無作為10.8%、差+6.3）／P3 平均1.0頭 的中17.1%（無作為10.8%、差+6.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.0%（無作為32.4%、差+28.5）／P2 平均6.0頭 的中75.6%（無作為64.9%、差+10.7）／P3 平均9.61頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.76/40（選択性補正込み）・能力順位 13.4/20（41R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.69/40（選択性補正込み）・能力順位 13.27/20（41R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 18R のうち的中赤字 13R／損益分岐の倍率 平均 7.5倍／同じ点数を無作為に選んだ場合の期待PFS 31.2%（同じ41Rの実績 49.8%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 211点 PFS 48.2%／WIDE 72点 PFS 65.6%／WIN 4点 PFS 87.5%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 32.3% 的中赤字 2/4／OPEN 2R PFS 45.0% 的中赤字 0/1／SOLID 23R PFS 63.8% 的中赤字 11/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 40R：実績 51.0% − ミラー 54.9% = Δ -3.9pt（95%区間 -45.7〜60.0、最高1R除き -27.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（41R）／組だけ的中（三連単は外れ）1R・着順まで的中 9R／的中 17R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 28.5%（同じ41Rの実績 85.8%）／券種別 EXACTA 532点 PFS 69.7%／TRIFECTA 698点 PFS 98.2%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 57.7% 的中赤字 2/5／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 23R PFS 115.4% 的中赤字 7/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 40R：実績 88.0% − ミラー 81.7% = Δ 6.3pt（95%区間 -89.4〜107.1、最高1R除き -27.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 7／予算で削除 0／予想で除外 40／未生成・券種なし 76／役割馬の行き先 {'PURCHASED': 123}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、41R×3券種）：購入 26／予算で削除 8／予想で除外 48／未生成・券種なし 41／役割馬の行き先 {'PURCHASED': 247, 'BUDGET_COMPRESSED': 147}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 28R、2着が P2 役割 4R）：STATIC 4/13（平均3.62位）／STYLE_COND 4/13（平均3.62位） 救済0・喪失0／MARKET_COND 5/13（平均3.31位） 救済2・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 25R／W外 16R、2着が P2 役割 17R）：STATIC 21/25（平均3.8位）／STYLE_COND 20/25（平均3.72位） 救済0・喪失1／MARKET_COND 22/25（平均2.96位） 救済4・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 16,570 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 8 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 41 | 88,570 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
