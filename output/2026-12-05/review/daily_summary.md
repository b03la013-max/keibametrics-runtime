# 地方版 2026-12-05 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 14／PAPER PFS 22.9%／正式推薦 PFS 192.4%
- 第一失敗：{'TICKET_SELECTION': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 7 | 21.0 | 384.8 | {'TICKET_SELECTION': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |
| SAG | 7 | 25.0 | 0.0 | {'TICKET_SELECTION': 2, 'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 18／正式試行 18・発走前送信 18（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 22.9%／正式推薦 192.4%／実購入なし
5. Learning：RESULT署名検証 14／学習状態保存 14／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 14 | 14.3% | 57.1% | 14.3% | 7.1% | 7.1% | 14.3% | 28.6% | 1.64 |
| 正式推薦 | 14 | 21.4% | 57.1% | 57.1% | 78.6% | 100.0% | 57.1% | 35.7% | 2.14 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中14.3%（無作為10.1%、差+4.2）／P2 平均1.0頭 的中7.1%（無作為10.1%、差-2.9）／P3 平均1.0頭 的中7.1%（無作為10.1%、差-2.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.1%（無作為30.2%、差+26.9）／P2 平均6.0頭 的中78.6%（無作為60.4%、差+18.2）／P3 平均10.14頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.43/40（選択性補正込み）・能力順位 14.22/20（14R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.47/40（選択性補正込み）・能力順位 15.08/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（14.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 5R のうち的中赤字 4R／損益分岐の倍率 平均 9.0倍／同じ点数を無作為に選んだ場合の期待PFS 65.1%（同じ14Rの実績 22.9%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 70点 PFS 31.1%／WIDE 20点 PFS 22.0%／WIN 1点 PFS 260.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 34.1% 的中赤字 2/2／SOLID 11R PFS 20.5% 的中赤字 2/3／市場ミラーとの差 14R：実績 22.9% − ミラー 49.9% = Δ -27.1pt（95%区間 -80.2〜14.9、最高1R除き -38.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）5R・着順まで的中 5R／的中 6R のうち的中赤字 1R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 71.5%（同じ14Rの実績 186.9%）／券種別 EXACTA 210点 PFS 257.8%／TRIFECTA 630点 PFS 163.3%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 134.8% 的中赤字 1/2／SOLID 11R PFS 201.1% 的中赤字 0/4／市場ミラーとの差 14R：実績 186.9% − ミラー 89.7% = Δ 97.2pt（95%区間 -106.1〜288.7、最高1R除き 47.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 4／予算で削除 0／予想で除外 17／未生成・券種なし 21／役割馬の行き先 {'PURCHASED': 42}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 11／予算で削除 1／予想で除外 16／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 102, 'BUDGET_COMPRESSED': 40}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 12R、2着が P2 役割 0R）：STATIC 0/2（平均5.5位）／STYLE_COND 0/2（平均5.5位） 救済0・喪失0／MARKET_COND 1/2（平均4.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 6R、2着が P2 役割 6R）：STATIC 7/8（平均3.12位）／STYLE_COND 7/8（平均3.12位） 救済0・喪失0／MARKET_COND 7/8（平均4.5位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 8 | 0 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 18,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 14 | 24,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
