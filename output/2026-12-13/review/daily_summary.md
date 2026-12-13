# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 22／PAPER PFS 39.8%／正式推薦 PFS 57.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 8, 'NONE': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 8 | 57.0 | 83.4 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 2, 'NONE': 2} |
| KOC | 7 | 35.3 | 9.9 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1} |
| SAG | 7 | 18.2 | 76.4 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 27／正式試行 27・発走前送信 27（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 27／Signed FINAL 27／KRS5000 27／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 39.8%／正式推薦 57.8%／実購入なし
5. Learning：RESULT署名検証 23／学習状態保存 23／前Raceの学習状態を結合した正式Race 27（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 22 | 45.5% | 63.6% | 45.5% | 22.7% | 9.1% | 9.1% | 27.3% | 1.64 |
| 正式推薦 | 22 | 36.4% | 63.6% | 63.6% | 90.9% | 100.0% | 63.6% | 27.3% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中45.5%（無作為10.8%、差+34.6）／P2 平均1.0頭 的中22.7%（無作為10.8%、差+11.9）／P3 平均1.0頭 的中9.1%（無作為10.8%、差-1.7）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為32.5%、差+31.1）／P2 平均6.0頭 的中90.9%（無作為65.0%、差+25.9）／P3 平均9.5頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.0/40（選択性補正込み）・能力順位 14.32/20（22R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.81/40（選択性補正込み）・能力順位 14.11/20（22R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（7.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 33.5%（同じ22Rの実績 39.8%）／券種別 EXACTA 6点 PFS 93.3%／TRIFECTA 16点 PFS 83.8%／TRIO 110点 PFS 30.9%／WIDE 40点 PFS 38.5%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 19.7% 的中赤字 1/2／SOLID 12R PFS 53.5% 的中赤字 4/7／市場ミラーとの差 22R：実績 39.8% − ミラー 58.5% = Δ -18.8pt（95%区間 -53.4〜7.4、最高1R除き -26.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（22R）／組だけ的中（三連単は外れ）1R・着順まで的中 6R／的中 12R のうち的中赤字 8R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 21.0%（同じ22Rの実績 57.8%）／券種別 EXACTA 285点 PFS 66.9%／TRIFECTA 375点 PFS 50.8%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 49.9% 的中赤字 4/5／SOLID 12R PFS 64.4% 的中赤字 4/7／市場ミラーとの差 22R：実績 57.8% − ミラー 43.6% = Δ 14.1pt（95%区間 -24.9〜62.9、最高1R除き -0.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 10／予算で削除 0／予想で除外 16／未生成・券種なし 40／役割馬の行き先 {'PURCHASED': 66}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 18／予算で削除 6／予想で除外 20／未生成・券種なし 22／役割馬の行き先 {'PURCHASED': 133, 'BUDGET_COMPRESSED': 76}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 12R、2着が P2 役割 4R）：STATIC 4/10（平均3.3位）／STYLE_COND 5/10（平均3.2位） 救済1・喪失0／MARKET_COND 3/10（平均2.3位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 8R、2着が P2 役割 12R）：STATIC 12/14（平均3.43位）／STYLE_COND 12/14（平均3.57位） 救済0・喪失0／MARKET_COND 13/14（平均2.5位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 24,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 8 | 11,990 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 22 | 41,990 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
