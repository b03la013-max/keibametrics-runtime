# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 15／PAPER PFS 43.9%／正式推薦 PFS 36.9%
- 第一失敗：{'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 6 | 48.3 | 39.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| KOC | 5 | 46.0 | 8.7 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |
| SAG | 4 | 31.8 | 68.8 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 20／正式試行 20・発走前送信 20（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 20／Signed FINAL 20／KRS5000 20／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 43.9%／正式推薦 36.9%／実購入なし
5. Learning：RESULT署名検証 15／学習状態保存 15／前Raceの学習状態を結合した正式Race 20（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 15 | 60.0% | 73.3% | 60.0% | 20.0% | 13.3% | 13.3% | 33.3% | 1.8 |
| 正式推薦 | 15 | 40.0% | 66.7% | 66.7% | 86.7% | 100.0% | 66.7% | 33.3% | 1.73 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中60.0%（無作為11.3%、差+48.7）／P2 平均1.0頭 的中20.0%（無作為11.3%、差+8.7）／P3 平均1.0頭 的中13.3%（無作為11.3%、差+2.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為34.0%、差+32.7）／P2 平均6.0頭 的中86.7%（無作為67.9%、差+18.8）／P3 平均9.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.53/40（選択性補正込み）・能力順位 14.58/20（15R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.28/40（選択性補正込み）・能力順位 14.11/20（15R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（9.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 2R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 34.0%（同じ15Rの実績 43.9%）／券種別 EXACTA 6点 PFS 93.3%／TRIFECTA 16点 PFS 83.8%／TRIO 75点 PFS 34.0%／WIDE 26点 PFS 36.5%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 24.8% 的中赤字 0/1／SOLID 9R PFS 53.8% 的中赤字 3/5／市場ミラーとの差 15R：実績 43.9% − ミラー 68.9% = Δ -25.0pt（95%区間 -71.6〜11.5、最高1R除き -37.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（15R）／組だけ的中（三連単は外れ）1R・着順まで的中 5R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 14.3%（同じ15Rの実績 36.9%）／券種別 EXACTA 192点 PFS 37.0%／TRIFECTA 258点 PFS 36.9%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 27.4% 的中赤字 3/3／SOLID 9R PFS 43.3% 的中赤字 3/5／市場ミラーとの差 15R：実績 36.9% − ミラー 44.6% = Δ -7.7pt（95%区間 -38.8〜20.8、最高1R除き -8.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 9／予算で削除 0／予想で除外 10／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 45}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、15R×3券種）：購入 13／予算で削除 3／予想で除外 14／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 90, 'BUDGET_COMPRESSED': 45}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 6R、2着が P2 役割 3R）：STATIC 3/9（平均3.56位）／STYLE_COND 4/9（平均3.44位） 救済1・喪失0／MARKET_COND 2/9（平均2.44位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 5R、2着が P2 役割 8R）：STATIC 8/10（平均3.3位）／STYLE_COND 8/10（平均3.5位） 救済0・喪失0／MARKET_COND 10/10（平均2.3位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 6 | 8,990 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 15,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 15 | 29,990 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
