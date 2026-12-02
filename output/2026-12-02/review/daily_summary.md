# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 9／PAPER PFS 126.1%／正式推薦 PFS 13.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 5 | 41.9 | 18.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| SON | 4 | 210.3 | 8.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 13／正式試行 13・発走前送信 13（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 13／Signed FINAL 13／KRS5000 13／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 126.1%／正式推薦 13.9%／実購入なし
5. Learning：RESULT署名検証 9／学習状態保存 9／前Raceの学習状態を結合した正式Race 13（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 9 | 33.3% | 55.6% | 33.3% | 33.3% | 0.0% | 11.1% | 33.3% | 1.56 |
| 正式推薦 | 9 | 55.6% | 66.7% | 66.7% | 66.7% | 100.0% | 77.8% | 11.1% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.8%、差+22.6）／P2 平均1.0頭 的中33.3%（無作為10.8%、差+22.6）／P3 平均1.0頭 的中0.0%（無作為10.8%、差-10.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為32.3%、差+34.4）／P2 平均6.0頭 的中66.7%（無作為64.5%、差+2.1）／P3 平均9.56頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.0/40（選択性補正込み）・能力順位 13.42/20（9R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.52/40（選択性補正込み）・能力順位 13.01/20（9R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（8.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 1R／的中 5R のうち的中赤字 2R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 22.7%（同じ9Rの実績 126.1%）／券種別 EXACTA 3点 PFS 150.0%／TRIFECTA 8点 PFS 250.0%／TRIO 47点 PFS 127.0%／WIDE 16点 PFS 56.9%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 171.7% 的中赤字 0/1／SOLID 4R PFS 133.5% 的中赤字 0/2／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 6R：実績 167.7% − ミラー 3.2% = Δ 164.5pt（95%区間 25.0〜309.5、最高1R除き 103.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（9R）／組だけ的中（三連単は外れ）2R・着順まで的中 1R／的中 5R のうち的中赤字 5R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 15.2%（同じ9Rの実績 13.9%）／券種別 EXACTA 171点 PFS 25.8%／TRIFECTA 369点 PFS 8.4%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 15.1% 的中赤字 3/3／SOLID 4R PFS 1.4% 的中赤字 1/1／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 6R：実績 8.5% − ミラー 22.4% = Δ -13.9pt（95%区間 -31.9〜1.6、最高1R除き -16.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 5／予算で削除 0／予想で除外 6／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 27}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 6／予算で削除 3／予想で除外 9／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 69, 'BUDGET_COMPRESSED': 17}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 6R、2着が P2 役割 1R）：STATIC 1/3（平均1.67位）／STYLE_COND 2/3（平均1.33位） 救済1・喪失0／MARKET_COND 1/3（平均4.0位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 3R、2着が P2 役割 4R）：STATIC 5/6（平均3.67位）／STYLE_COND 6/6（平均3.67位） 救済1・喪失0／MARKET_COND 3/4（平均4.0位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 5 | 22,490 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 16,440 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 9 | 46,490 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
