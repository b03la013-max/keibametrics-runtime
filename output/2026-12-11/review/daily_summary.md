# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 33／PAPER PFS 24.7%／正式推薦 PFS 167.9%
- 第一失敗：{'PREDICTION_ROLE_W': 14, 'CAPITAL_EFFICIENCY': 10, 'NONE': 6, 'TICKET_SELECTION': 1, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 6 | 24.7 | 70.9 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2, 'NONE': 1} |
| KNZ | 5 | 36.0 | 60.7 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 4} |
| NGY | 10 | 13.6 | 110.0 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 5, 'TICKET_SELECTION': 1} |
| SON | 12 | 26.6 | 309.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 38／正式試行 38・発走前送信 38（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 38／Signed FINAL 38／KRS5000 38／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 24.7%／正式推薦 167.9%／実購入なし
5. Learning：RESULT署名検証 33／学習状態保存 33／前Raceの学習状態を結合した正式Race 38（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 33 | 30.3% | 63.6% | 30.3% | 30.3% | 6.1% | 9.1% | 21.2% | 1.7 |
| 正式推薦 | 33 | 36.4% | 57.6% | 57.6% | 90.9% | 100.0% | 57.6% | 30.3% | 1.7 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.3%（無作為10.4%、差+19.9）／P2 平均1.0頭 的中30.3%（無作為10.4%、差+19.9）／P3 平均1.0頭 的中6.1%（無作為10.4%、差-4.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.6%（無作為31.1%、差+26.5）／P2 平均6.0頭 的中90.9%（無作為62.2%、差+28.7）／P3 平均9.91頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.88/40（選択性補正込み）・能力順位 14.55/20（33R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.62/40（選択性補正込み）・能力順位 14.14/20（33R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（10.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 16R のうち的中赤字 14R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 32.4%（同じ33Rの実績 24.7%）／券種別 EXACTA 19点 PFS 29.5%／TRIFECTA 40点 PFS 0.0%／TRIO 174点 PFS 16.1%／WIDE 52点 PFS 71.7%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 20.0% 的中赤字 3/4／SOLID 17R PFS 30.7% 的中赤字 11/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 32R：実績 26.2% − ミラー 39.9% = Δ -13.7pt（95%区間 -45.3〜12.2、最高1R除き -19.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（33R）／組だけ的中（三連単は外れ）1R・着順まで的中 10R／的中 16R のうち的中赤字 10R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 51.9%（同じ33Rの実績 167.9%）／券種別 EXACTA 396点 PFS 136.4%／TRIFECTA 594点 PFS 188.9%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 40.2% 的中赤字 2/4／SOLID 17R PFS 290.4% 的中赤字 8/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 32R：実績 173.2% − ミラー 55.0% = Δ 118.2pt（95%区間 -38.5〜362.3、最高1R除き 13.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 9／予算で削除 0／予想で除外 36／未生成・券種なし 54／役割馬の行き先 {'PURCHASED': 99}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 26／予算で削除 10／予想で除外 32／未生成・券種なし 31／役割馬の行き先 {'BUDGET_COMPRESSED': 129, 'PURCHASED': 198}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 23R、2着が P2 役割 4R）：STATIC 4/10（平均2.9位）／STYLE_COND 4/10（平均2.7位） 救済0・喪失0／MARKET_COND 6/10（平均2.7位） 救済4・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 14R、2着が P2 役割 17R）：STATIC 18/19（平均2.79位）／STYLE_COND 18/19（平均3.0位） 救済0・喪失0／MARKET_COND 18/19（平均2.68位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 14 | 42,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 20,050 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 33 | 71,050 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
