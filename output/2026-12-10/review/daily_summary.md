# 地方版 2026-12-10 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 23／PAPER PFS 51.9%／正式推薦 PFS 56.8%
- 第一失敗：{'PREDICTION_ROLE_W': 11, 'NONE': 4, 'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 5 | 53.6 | 88.1 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| NGY | 6 | 40.7 | 55.8 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 12 | 56.1 | 44.1 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 26／正式試行 26・発走前送信 26（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 26／Signed FINAL 26／KRS5000 26／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 51.9%／正式推薦 56.8%／実購入なし
5. Learning：RESULT署名検証 23／学習状態保存 23／前Raceの学習状態を結合した正式Race 26（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 23 | 26.1% | 52.2% | 26.1% | 26.1% | 17.4% | 8.7% | 30.4% | 1.52 |
| 正式推薦 | 23 | 21.7% | 52.2% | 52.2% | 82.6% | 100.0% | 52.2% | 21.7% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.1%（無作為9.6%、差+16.5）／P2 平均1.0頭 的中26.1%（無作為9.6%、差+16.5）／P3 平均1.0頭 的中17.4%（無作為9.6%、差+7.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中52.2%（無作為28.9%、差+23.3）／P2 平均6.0頭 的中82.6%（無作為57.8%、差+24.8）／P3 平均10.61頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.13/40（選択性補正込み）・能力順位 13.97/20（23R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.6/40（選択性補正込み）・能力順位 13.39/20（23R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,100円（6.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 1R／的中 8R のうち的中赤字 2R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 67.0%（同じ23Rの実績 51.9%）／券種別 EXACTA 10点 PFS 26.0%／TRIFECTA 16点 PFS 38.1%／TRIO 117点 PFS 45.0%／WIDE 38点 PFS 88.4%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 101.5% 的中赤字 0/5／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 11R PFS 29.5% 的中赤字 2/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 22R：実績 54.0% − ミラー 59.3% = Δ -5.3pt（95%区間 -46.2〜37.9、最高1R除き -17.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（23R）／組だけ的中（三連単は外れ）2R・着順まで的中 5R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 65.5%（同じ23Rの実績 56.8%）／券種別 EXACTA 278点 PFS 73.0%／TRIFECTA 412点 PFS 45.8%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 87.4% 的中赤字 3/5／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 11R PFS 47.2% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 22R：実績 59.3% − ミラー 66.7% = Δ -7.3pt（95%区間 -61.0〜41.2、最高1R除き -7.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 9／予算で削除 0／予想で除外 20／未生成・券種なし 40／役割馬の行き先 {'PURCHASED': 69}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 15／予算で削除 6／予想で除外 26／未生成・券種なし 22／役割馬の行き先 {'BUDGET_COMPRESSED': 106, 'PURCHASED': 138}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 17R、2着が P2 役割 2R）：STATIC 2/6（平均3.67位）／STYLE_COND 2/6（平均3.67位） 救済0・喪失0／MARKET_COND 2/6（平均2.5位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 11R、2着が P2 役割 10R）：STATIC 11/12（平均2.75位）／STYLE_COND 10/12（平均2.83位） 救済0・喪失1／MARKET_COND 11/12（平均2.67位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 33,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 10,620 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 23 | 49,620 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
