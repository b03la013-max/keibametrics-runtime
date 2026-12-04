# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 11／PAPER PFS 44.3%／正式推薦 PFS 390.3%
- 第一失敗：{'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 4, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 6 | 57.1 | 192.2 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| SON | 5 | 24.7 | 628.0 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 2, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 15／正式試行 15・発走前送信 15（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 15／Signed FINAL 15／KRS5000 15／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 44.3%／正式推薦 390.3%／実購入なし
5. Learning：RESULT署名検証 11／学習状態保存 11／前Raceの学習状態を結合した正式Race 15（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 11 | 36.4% | 54.5% | 36.4% | 36.4% | 45.5% | 9.1% | 45.5% | 1.91 |
| 正式推薦 | 11 | 18.2% | 63.6% | 63.6% | 90.9% | 100.0% | 90.9% | 54.5% | 1.64 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中36.4%（無作為10.7%、差+25.7）／P2 平均1.0頭 的中36.4%（無作為10.7%、差+25.7）／P3 平均1.0頭 的中45.5%（無作為10.7%、差+34.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為32.0%、差+31.6）／P2 平均5.91頭 的中90.9%（無作為62.2%、差+28.7）／P3 平均9.82頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 19.55/40（選択性補正込み）・能力順位 14.55/20（11R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.65/40（選択性補正込み）・能力順位 13.54/20（11R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（7.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 6R のうち的中赤字 5R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 36.1%（同じ11Rの実績 44.3%）／券種別 EXACTA 5点 PFS 80.0%／TRIFECTA 8点 PFS 0.0%／TRIO 55点 PFS 46.5%／WIDE 17点 PFS 50.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 135.0% 的中赤字 1/2／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 6R PFS 20.0% 的中赤字 3/3／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 9R：実績 43.3% − ミラー 89.5% = Δ -46.2pt（95%区間 -168.6〜58.3、最高1R除き -82.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（11R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 10R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 39.3%（同じ11Rの実績 390.3%）／券種別 EXACTA 192点 PFS 278.3%／TRIFECTA 468点 PFS 436.3%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 22.8% 的中赤字 2/2／OPEN 1R PFS 3093.0% 的中赤字 0/1／SOLID 6R PFS 186.7% 的中赤字 4/6／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 8R：実績 527.9% − ミラー 53.4% = Δ 474.5pt（95%区間 -9.4〜1250.2、最高1R除き 100.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 6／予算で削除 0／予想で除外 8／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 33}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 14／予算で削除 3／予想で除外 5／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 82, 'BUDGET_COMPRESSED': 26}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 7R、2着が P2 役割 2R）：STATIC 2/4（平均1.75位）／STYLE_COND 2/4（平均1.75位） 救済0・喪失0／MARKET_COND 1/3（平均3.33位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 4R、2着が P2 役割 7R）：STATIC 7/7（平均2.86位）／STYLE_COND 7/7（平均2.71位） 救済0・喪失0／MARKET_COND 4/6（平均4.17位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 31,970 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 15,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 11 | 37,970 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,210 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
