# 地方版 2026-12-12 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 13／PAPER PFS 20.6%／正式推薦 PFS 57.0%
- 第一失敗：{'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 6 | 28.6 | 94.4 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SAG | 7 | 12.5 | 25.0 | {'PREDICTION_ROLE_W': 4, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 17／正式試行 17・発走前送信 17（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 17／Signed FINAL 17／KRS5000 17／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 20.6%／正式推薦 57.0%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 17（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 13 | 15.4% | 38.5% | 15.4% | 23.1% | 30.8% | 15.4% | 23.1% | 1.54 |
| 正式推薦 | 13 | 15.4% | 46.2% | 46.2% | 61.5% | 100.0% | 46.2% | 23.1% | 1.69 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中15.4%（無作為10.5%、差+4.9）／P2 平均1.0頭 的中23.1%（無作為10.5%、差+12.6）／P3 平均1.0頭 的中30.8%（無作為10.5%、差+20.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中46.2%（無作為31.5%、差+14.6）／P2 平均6.0頭 的中61.5%（無作為63.1%、差-1.5）／P3 平均9.77頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.77/40（選択性補正込み）・能力順位 13.1/20（13R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.41/40（選択性補正込み）・能力順位 13.01/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（14.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 5R のうち的中赤字 4R／損益分岐の倍率 平均 9.5倍／同じ点数を無作為に選んだ場合の期待PFS 125.6%（同じ13Rの実績 20.6%）／券種別 EXACTA 13点 PFS 38.5%／TRIFECTA 24点 PFS 0.0%／TRIO 69点 PFS 23.5%／WIDE 16点 PFS 20.6%／WIN 2点 PFS 55.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 26.0% 的中赤字 1/2／SOLID 5R PFS 15.6% 的中赤字 3/3／市場ミラーとの差 13R：実績 20.6% − ミラー 324.0% = Δ -303.4pt（95%区間 -789.5〜-23.4、最高1R除き -321.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）1R・着順まで的中 3R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 311.5%（同じ13Rの実績 57.0%）／券種別 EXACTA 156点 PFS 48.6%／TRIFECTA 234点 PFS 62.6%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 8.4% 的中赤字 1/1／SOLID 5R PFS 134.8% 的中赤字 1/3／市場ミラーとの差 13R：実績 57.0% − ミラー 93.2% = Δ -36.2pt（95%区間 -129.5〜84.8、最高1R除き -85.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 4／予算で削除 0／予想で除外 17／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 39}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 7／予算で削除 2／予想で除外 18／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 78, 'BUDGET_COMPRESSED': 49}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 11R、2着が P2 役割 1R）：STATIC 1/2（平均3.0位）／STYLE_COND 1/2（平均3.5位） 救済0・喪失0／MARKET_COND 0/2（平均2.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 7R、2着が P2 役割 4R）：STATIC 5/6（平均3.33位）／STYLE_COND 5/6（平均3.17位） 救済0・喪失0／MARKET_COND 6/6（平均2.33位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 21,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 2 | 3,480 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 13 | 30,480 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
