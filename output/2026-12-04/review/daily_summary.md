# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 28／PAPER PFS 56.6%／正式推薦 PFS 215.0%
- 第一失敗：{'CAPITAL_EFFICIENCY': 12, 'PREDICTION_ROLE_W': 10, 'NONE': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 52.2 | 119.7 | {'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| OHI | 4 | 8.1 | 202.0 | {'PREDICTION_ROLE_W': 1, 'NONE': 2, 'CAPITAL_EFFICIENCY': 1} |
| SON | 12 | 82.7 | 314.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 30／正式試行 30・発走前送信 30（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 56.6%／正式推薦 215.0%／実購入なし
5. Learning：RESULT署名検証 28／学習状態保存 28／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 28 | 32.1% | 64.3% | 32.1% | 21.4% | 28.6% | 7.1% | 35.7% | 1.86 |
| 正式推薦 | 28 | 32.1% | 64.3% | 64.3% | 89.3% | 100.0% | 78.6% | 46.4% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.1%（無作為10.5%、差+21.6）／P2 平均1.0頭 的中21.4%（無作為10.5%、差+10.9）／P3 平均1.0頭 的中28.6%（無作為10.5%、差+18.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.3%（無作為31.6%、差+32.7）／P2 平均5.96頭 的中89.3%（無作為62.5%、差+26.8）／P3 平均9.89頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.54/40（選択性補正込み）・能力順位 14.22/20（28R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.53/40（選択性補正込み）・能力順位 13.83/20（28R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（8.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 14R のうち的中赤字 10R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 69.8%（同じ28Rの実績 56.6%）／券種別 EXACTA 13点 PFS 53.1%／TRIFECTA 24点 PFS 0.0%／TRIO 142点 PFS 66.6%／WIDE 45点 PFS 58.7%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 91.5% 的中赤字 3/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 12R PFS 30.5% 的中赤字 6/7／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 26R：実績 57.7% − ミラー 62.4% = Δ -4.7pt（95%区間 -80.7〜72.3、最高1R除き -31.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（28R）／組だけ的中（三連単は外れ）8R・着順まで的中 13R／的中 22R のうち的中赤字 14R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 108.2%（同じ28Rの実績 215.0%）／券種別 EXACTA 522点 PFS 198.6%／TRIFECTA 1158点 PFS 222.4%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 125.8% 的中赤字 5/10／OPEN 1R PFS 3093.0% 的中赤字 0/1／SOLID 12R PFS 104.6% 的中赤字 8/10／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 25R：実績 237.9% − ミラー 46.8% = Δ 191.1pt（95%区間 13.7〜482.1、最高1R除き 70.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 12／予算で削除 0／予想で除外 24／未生成・券種なし 48／役割馬の行き先 {'PURCHASED': 84}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、28R×3券種）：購入 32／予算で削除 8／予想で除外 16／未生成・券種なし 28／役割馬の行き先 {'PURCHASED': 212, 'BUDGET_COMPRESSED': 65}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 19R、2着が P2 役割 3R）：STATIC 3/9（平均2.33位）／STYLE_COND 4/9（平均2.33位） 救済1・喪失0／MARKET_COND 3/8（平均2.88位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 10R、2着が P2 役割 18R）：STATIC 18/18（平均2.67位）／STYLE_COND 18/18（平均2.67位） 救済0・喪失0／MARKET_COND 15/17（平均3.06位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 59,430 | RECURRING |
| P1:ROLE_W_MISS | P1 | 10 | 45,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 28 | 95,430 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 9,690 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
