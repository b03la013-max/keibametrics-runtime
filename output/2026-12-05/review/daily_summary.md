# 地方版 2026-12-05 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 37.4%／正式推薦 PFS 192.4%
- 第一失敗：{'TICKET_SELECTION': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 8 | 46.8 | 384.8 | {'TICKET_SELECTION': 3, 'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |
| SAG | 8 | 26.5 | 0.0 | {'TICKET_SELECTION': 2, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 20／正式試行 20・発走前送信 20（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 20／Signed FINAL 20／KRS5000 20／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 37.4%／正式推薦 192.4%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 20（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 18.8% | 56.2% | 18.8% | 12.5% | 6.2% | 12.5% | 31.2% | 1.69 |
| 正式推薦 | 16 | 25.0% | 56.2% | 56.2% | 81.2% | 100.0% | 56.2% | 37.5% | 2.06 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中18.8%（無作為9.9%、差+8.9）／P2 平均1.0頭 的中12.5%（無作為9.9%、差+2.6）／P3 平均1.0頭 的中6.2%（無作為9.9%、差-3.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中56.2%（無作為29.7%、差+26.6）／P2 平均6.0頭 的中81.2%（無作為59.4%、差+21.9）／P3 平均10.31頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.69/40（選択性補正込み）・能力順位 14.43/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.58/40（選択性補正込み）・能力順位 14.86/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（12.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 59.7%（同じ16Rの実績 37.4%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 80点 PFS 48.6%／WIDE 24点 PFS 45.0%／WIN 1点 PFS 260.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 97.6% 的中赤字 2/3／SOLID 12R PFS 21.6% 的中赤字 3/4／市場ミラーとの差 16R：実績 37.4% − ミラー 52.7% = Δ -15.4pt（95%区間 -69.9〜37.6、最高1R除き -31.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）5R・着順まで的中 6R／的中 7R のうち的中赤字 1R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 64.2%（同じ16Rの実績 171.9%）／券種別 EXACTA 240点 PFS 231.2%／TRIFECTA 720点 PFS 152.1%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 134.5% 的中赤字 1/3／SOLID 12R PFS 184.3% 的中赤字 0/4／市場ミラーとの差 16R：実績 171.9% − ミラー 104.0% = Δ 67.9pt（95%区間 -110.5〜249.6、最高1R除き 23.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 5／予算で削除 0／予想で除外 18／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 13／予算で削除 2／予想で除外 18／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 117, 'BUDGET_COMPRESSED': 48}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 13R、2着が P2 役割 1R）：STATIC 1/3（平均4.0位）／STYLE_COND 1/3（平均4.0位） 救済0・喪失0／MARKET_COND 1/3（平均4.33位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 7R、2着が P2 役割 7R）：STATIC 8/9（平均3.0位）／STYLE_COND 8/9（平均3.0位） 救済0・喪失0／MARKET_COND 8/9（平均4.44位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 10 | 0 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 24,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
