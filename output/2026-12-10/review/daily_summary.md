# 地方版 2026-12-10 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 12／PAPER PFS 17.0%／正式推薦 PFS 40.0%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'NONE': 2, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| NGY | 2 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 2} |
| SON | 9 | 21.9 | 53.4 | {'PREDICTION_ROLE_W': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 17／正式試行 17・発走前送信 17（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 17／Signed FINAL 17／KRS5000 17／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 17.0%／正式推薦 40.0%／実購入なし
5. Learning：RESULT署名検証 12／学習状態保存 12／前Raceの学習状態を結合した正式Race 17（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 12 | 16.7% | 33.3% | 16.7% | 25.0% | 8.3% | 8.3% | 0.0% | 1.25 |
| 正式推薦 | 12 | 16.7% | 33.3% | 33.3% | 66.7% | 100.0% | 33.3% | 8.3% | 0.92 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中16.7%（無作為10.2%、差+6.4）／P2 平均1.0頭 的中25.0%（無作為10.2%、差+14.8）／P3 平均1.0頭 的中8.3%（無作為10.2%、差-1.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中33.3%（無作為30.7%、差+2.6）／P2 平均6.0頭 的中66.7%（無作為61.5%、差+5.2）／P3 平均10.08頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.42/40（選択性補正込み）・能力順位 12.38/20（12R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.31/40（選択性補正込み）・能力順位 10.97/20（12R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 500円（5.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 1R のうち的中赤字 0R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 121.4%（同じ12Rの実績 17.0%）／券種別 EXACTA 5点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 60点 PFS 0.0%／WIDE 20点 PFS 80.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 72.7% 的中赤字 0/1／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 0.0% 的中赤字 0/0／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 11R：実績 18.4% − ミラー 17.2% = Δ 1.1pt（95%区間 -31.0〜50.8、最高1R除き -18.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（12R）／組だけ的中（三連単は外れ）0R・着順まで的中 1R／的中 2R のうち的中赤字 0R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 118.3%（同じ12Rの実績 40.0%）／券種別 EXACTA 144点 PFS 75.7%／TRIFECTA 216点 PFS 16.2%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 108.6% 的中赤字 0/1／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 22.1% 的中赤字 0/1／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 11R：実績 43.7% − ミラー 9.9% = Δ 33.7pt（95%区間 -11.8〜97.2、最高1R除き 4.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 0／予算で削除 0／予想で除外 15／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 36}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、12R×3券種）：購入 3／予算で削除 1／予想で除外 20／未生成・券種なし 12／役割馬の行き先 {'BUDGET_COMPRESSED': 49, 'PURCHASED': 72}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 10R、2着が P2 役割 0R）：STATIC 0/2（平均4.5位）／STYLE_COND 0/2（平均4.5位） 救済0・喪失0／MARKET_COND 0/2（平均4.5位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 8R、2着が P2 役割 2R）：STATIC 3/4（平均4.75位）／STYLE_COND 2/4（平均4.75位） 救済0・喪失1／MARKET_COND 3/4（平均4.75位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 24,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 12 | 30,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
