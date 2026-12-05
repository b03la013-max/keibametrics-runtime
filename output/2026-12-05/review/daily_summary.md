# 地方版 2026-12-05 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 7／PAPER PFS 29.0%／正式推薦 PFS 246.1%
- 第一失敗：{'TICKET_SELECTION': 2, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 3 | 11.8 | 738.2 | {'TICKET_SELECTION': 1, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SAG | 4 | 39.2 | 0.0 | {'TICKET_SELECTION': 1, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 10／正式試行 10・発走前送信 10（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 10／Signed FINAL 10／KRS5000 10／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 29.0%／正式推薦 246.1%／実購入なし
5. Learning：RESULT署名検証 7／学習状態保存 7／前Raceの学習状態を結合した正式Race 10（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 7 | 28.6% | 71.4% | 28.6% | 14.3% | 14.3% | 28.6% | 28.6% | 1.86 |
| 正式推薦 | 7 | 42.9% | 71.4% | 71.4% | 71.4% | 100.0% | 71.4% | 42.9% | 2.14 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.6%（無作為10.3%、差+18.3）／P2 平均1.0頭 的中14.3%（無作為10.3%、差+4.0）／P3 平均1.0頭 的中14.3%（無作為10.3%、差+4.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中71.4%（無作為30.9%、差+40.5）／P2 平均6.0頭 的中71.4%（無作為61.8%、差+9.6）／P3 平均9.86頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.71/40（選択性補正込み）・能力順位 14.42/20（7R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.13/40（選択性補正込み）・能力順位 15.45/20（7R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（10.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 3R のうち的中赤字 2R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 18.0%（同じ7Rの実績 29.0%）／券種別 EXACTA 5点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 35点 PFS 33.4%／WIDE 10点 PFS 28.0%／WIN 1点 PFS 260.0%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 32.5% 的中赤字 1/1／SOLID 6R PFS 28.4% 的中赤字 1/2／市場ミラーとの差 7R：実績 29.0% − ミラー 48.3% = Δ -19.3pt（95%区間 -98.0〜48.2、最高1R除き -44.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（7R）／組だけ的中（三連単は外れ）2R・着順まで的中 3R／的中 3R のうち的中赤字 0R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 31.3%（同じ7Rの実績 256.6%）／券種別 EXACTA 105点 PFS 229.6%／TRIFECTA 315点 PFS 265.6%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 0.0% 的中赤字 0/0／SOLID 6R PFS 299.3% 的中赤字 0/3／市場ミラーとの差 7R：実績 256.6% − ミラー 20.1% = Δ 236.5pt（95%区間 14.3〜491.4、最高1R除き 152.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 2／予算で削除 0／予想で除外 8／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 21}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 6／予算で削除 0／予想で除外 8／未生成・券種なし 7／役割馬の行き先 {'PURCHASED': 50, 'BUDGET_COMPRESSED': 19}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 5R、2着が P2 役割 0R）：STATIC 0/2（平均5.5位）／STYLE_COND 0/2（平均5.5位） 救済0・喪失0／MARKET_COND 1/2（平均4.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 2R、2着が P2 役割 3R）：STATIC 4/5（平均4.0位）／STYLE_COND 4/5（平均4.2位） 救済0・喪失0／MARKET_COND 4/5（平均4.8位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P0:KRS_UTILITY_NOT_AVAILABLE | P0 | 4 | 0 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_W_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 7 | 12,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
