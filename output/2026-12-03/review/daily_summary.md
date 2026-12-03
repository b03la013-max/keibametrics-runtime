# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 101.4%／正式推薦 PFS 56.5%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 6 | 167.3 | 103.3 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2} |
| SON | 6 | 34.1 | 9.8 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 16／正式試行 16・発走前送信 16（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 16／Signed FINAL 16／KRS5000 16／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 101.4%／正式推薦 56.5%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 16（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 66.7% | 83.3% | 66.7% | 33.3% | 25.0% | 25.0% | 41.7% | 1.92 |
| 正式推薦 | 12 | 66.7% | 75.0% | 75.0% | 83.3% | 100.0% | 91.7% | 50.0% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中66.7%（無作為10.2%、差+56.5）／P2 平均1.0頭 的中33.3%（無作為10.2%、差+23.2）／P3 平均1.0頭 的中25.0%（無作為10.2%、差+14.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中75.0%（無作為30.5%、差+44.5）／P2 平均6.0頭 的中83.3%（無作為61.0%、差+22.3）／P3 平均10.08頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 21.42/40（選択性補正込み）・能力順位 15.25/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.07/40（選択性補正込み）・能力順位 14.77/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（11.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 8R のうち的中赤字 4R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 36.3%（同じ12Rの実績 101.4%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 60点 PFS 136.7%／WIDE 18点 PFS 38.3%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 79.7% 的中赤字 0/1／SOLID 6R PFS 133.3% 的中赤字 3/6／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 8R：実績 108.1% − ミラー 122.7% = Δ -14.6pt（95%区間 -142.1〜195.0、最高1R除き -77.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）1R・着順まで的中 6R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 22.1%（同じ12Rの実績 56.5%）／券種別 EXACTA 219点 PFS 41.4%／TRIFECTA 501点 PFS 63.2%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 23.9% 的中赤字 2/2／SOLID 6R PFS 77.4% 的中赤字 3/6／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 8R：実績 58.0% − ミラー 44.0% = Δ 14.0pt（95%区間 -28.1〜62.5、最高1R除き -0.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 7／予算で削除 0／予想で除外 10／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 14／予算で削除 2／予想で除外 8／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 95, 'BUDGET_COMPRESSED': 26}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 4R、2着が P2 役割 3R）：STATIC 3/8（平均2.62位）／STYLE_COND 3/8（平均2.75位） 救済0・喪失0／MARKET_COND 2/7（平均1.86位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 3R、2着が P2 役割 7R）：STATIC 8/9（平均3.0位）／STYLE_COND 8/9（平均3.0位） 救済0・喪失0／MARKET_COND 6/6（平均1.83位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 5 | 21,080 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 15,530 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 39,080 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
