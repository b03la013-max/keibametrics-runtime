# 地方版 2026-12-05 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 9／PAPER PFS 29.1%／正式推薦 PFS 288.6%
- 第一失敗：{'TICKET_SELECTION': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 4 | 24.7 | 577.2 | {'TICKET_SELECTION': 1, 'NONE': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 5 | 33.0 | 0.0 | {'TICKET_SELECTION': 1, 'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 13／正式試行 13・発走前送信 13（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 13／Signed FINAL 13／KRS5000 13／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 29.1%／正式推薦 288.6%／実購入なし
5. Learning：RESULT署名検証 9／学習状態保存 9／前Raceの学習状態を結合した正式Race 13（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 9 | 22.2% | 66.7% | 22.2% | 11.1% | 11.1% | 22.2% | 33.3% | 1.78 |
| 正式推薦 | 9 | 33.3% | 66.7% | 66.7% | 77.8% | 100.0% | 66.7% | 44.4% | 2.22 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中22.2%（無作為10.3%、差+12.0）／P2 平均1.0頭 的中11.1%（無作為10.3%、差+0.9）／P3 平均1.0頭 的中11.1%（無作為10.3%、差+0.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為30.8%、差+35.9）／P2 平均6.0頭 的中77.8%（無作為61.6%、差+16.2）／P3 平均9.89頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.0/40（選択性補正込み）・能力順位 14.2/20（9R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.15/40（選択性補正込み）・能力順位 15.43/20（9R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（14.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 4R のうち的中赤字 3R／損益分岐の倍率 平均 9.1倍／同じ点数を無作為に選んだ場合の期待PFS 19.5%（同じ9Rの実績 29.1%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 45点 PFS 41.1%／WIDE 12点 PFS 23.3%／WIN 1点 PFS 260.0%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 32.5% 的中赤字 1/1／SOLID 8R PFS 28.8% 的中赤字 2/3／市場ミラーとの差 9R：実績 29.1% − ミラー 37.3% = Δ -8.2pt（95%区間 -69.2〜41.3、最高1R除き -24.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（9R）／組だけ的中（三連単は外れ）3R・着順まで的中 4R／的中 4R のうち的中赤字 0R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 29.5%（同じ9Rの実績 245.8%）／券種別 EXACTA 135点 PFS 237.6%／TRIFECTA 405点 PFS 248.5%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 276.5% 的中赤字 0/4／市場ミラーとの差 9R：実績 245.8% − ミラー 31.5% = Δ 214.3pt（95%区間 17.1〜434.4、最高1R除き 148.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 3／予算で削除 0／予想で除外 11／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 27}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、9R×3券種）：購入 8／予算で削除 0／予想で除外 10／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 64, 'BUDGET_COMPRESSED': 25}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 7R、2着が P2 役割 0R）：STATIC 0/2（平均5.5位）／STYLE_COND 0/2（平均5.5位） 救済0・喪失0／MARKET_COND 1/2（平均4.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 3R、2着が P2 役割 4R）：STATIC 5/6（平均3.67位）／STYLE_COND 5/6（平均3.67位） 救済0・喪失0／MARKET_COND 5/6（平均4.83位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 5 | 0 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 6,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 9 | 12,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
