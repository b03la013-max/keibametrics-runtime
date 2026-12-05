# 地方版 2026-12-05 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 8／PAPER PFS 31.9%／正式推薦 PFS 288.6%
- 第一失敗：{'TICKET_SELECTION': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 4 | 24.7 | 577.2 | {'TICKET_SELECTION': 1, 'NONE': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 4 | 39.2 | 0.0 | {'TICKET_SELECTION': 1, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 12／正式試行 12・発走前送信 12（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 12／Signed FINAL 12／KRS5000 12／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 31.9%／正式推薦 288.6%／実購入なし
5. Learning：RESULT署名検証 8／学習状態保存 8／前Raceの学習状態を結合した正式Race 12（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 8 | 25.0% | 75.0% | 25.0% | 12.5% | 12.5% | 25.0% | 37.5% | 1.88 |
| 正式推薦 | 8 | 37.5% | 75.0% | 75.0% | 75.0% | 100.0% | 75.0% | 50.0% | 2.25 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中25.0%（無作為10.2%、差+14.8）／P2 平均1.0頭 的中12.5%（無作為10.2%、差+2.3）／P3 平均1.0頭 的中12.5%（無作為10.2%、差+2.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中75.0%（無作為30.5%、差+44.5）／P2 平均6.0頭 的中75.0%（無作為60.9%、差+14.1）／P3 平均10.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.25/40（選択性補正込み）・能力順位 14.78/20（8R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.91/40（選択性補正込み）・能力順位 15.75/20（8R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（16.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 4R のうち的中赤字 3R／損益分岐の倍率 平均 9.4倍／同じ点数を無作為に選んだ場合の期待PFS 19.2%（同じ8Rの実績 31.9%）／券種別 EXACTA 8点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 40点 PFS 46.2%／WIDE 10点 PFS 28.0%／WIN 1点 PFS 260.0%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 32.5% 的中赤字 1/1／SOLID 7R PFS 31.8% 的中赤字 2/3／市場ミラーとの差 8R：実績 31.9% − ミラー 38.0% = Δ -6.1pt（95%区間 -73.6〜47.8、最高1R除き -24.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（8R）／組だけ的中（三連単は外れ）2R・着順まで的中 4R／的中 4R のうち的中赤字 0R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 31.3%（同じ8Rの実績 276.5%）／券種別 EXACTA 120点 PFS 267.2%／TRIFECTA 360点 PFS 279.6%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 0.0% 的中赤字 0/0／SOLID 7R PFS 316.0% 的中赤字 0/4／市場ミラーとの差 8R：実績 276.5% − ミラー 17.6% = Δ 258.9pt（95%区間 56.3〜482.7、最高1R除き 190.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 3／予算で削除 0／予想で除外 10／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 24}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 8／予算で削除 0／予想で除外 8／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 57, 'BUDGET_COMPRESSED': 23}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 6R、2着が P2 役割 0R）：STATIC 0/2（平均5.5位）／STYLE_COND 0/2（平均5.5位） 救済0・喪失0／MARKET_COND 1/2（平均4.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 2R、2着が P2 役割 4R）：STATIC 5/6（平均3.67位）／STYLE_COND 5/6（平均3.67位） 救済0・喪失0／MARKET_COND 5/6（平均4.83位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 0 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_W_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 8 | 12,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
