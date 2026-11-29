# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 20／PAPER PFS 35.1%／正式推薦 PFS 45.2%
- 第一失敗：{'PREDICTION_ROLE_W': 10, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 5 | 50.3 | 7.2 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |
| KOC | 3 | 55.5 | 12.7 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 9 | 2.9 | 73.6 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4} |
| SAG | 3 | 89.0 | 55.4 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 27／正式試行 27・発走前送信 27／本人確認 0
2. 計算完走：Full29 27／Signed FINAL 27／KRS5000 27／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 35.1%／正式推薦 45.2%／実購入なし
5. Learning：RESULT署名検証 20／学習状態保存 20／前Raceの学習状態を結合した正式Race 27（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 20 | 15.0% | 65.0% | 15.0% | 0.0% | 15.0% | 0.0% | 25.0% | 1.45 |
| 正式推薦 | 20 | 25.0% | 50.0% | 50.0% | 70.0% | 100.0% | 90.0% | 30.0% | 1.35 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中15.0%（無作為10.4%、差+4.6）／P2 平均1.0頭 的中0.0%（無作為10.4%、差-10.4）／P3 平均1.0頭 的中15.0%（無作為10.4%、差+4.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為31.2%、差+18.8）／P2 平均5.95頭 的中70.0%（無作為61.5%、差+8.5）／P3 平均10.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.35/40（選択性補正込み）・能力順位 13.11/20（20R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.65/40（選択性補正込み）・能力順位 12.1/20（20R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 7R のうち的中赤字 3R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 74.2%（同じ20Rの実績 35.1%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 102点 PFS 36.0%／WIDE 37点 PFS 35.4%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 18.2% 的中赤字 1/2／OPEN 1R PFS 63.8% 的中赤字 1/1／SOLID 10R PFS 47.7% 的中赤字 1/4／市場ミラーとの差 20R：実績 35.1% − ミラー 34.5% = Δ 0.6pt（95%区間 -29.8〜32.8、最高1R除き -8.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（20R）／組だけ的中（三連単は外れ）4R・着順まで的中 6R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 210.8%（同じ20Rの実績 45.2%）／券種別 EXACTA 357点 PFS 35.6%／TRIFECTA 842点 PFS 49.2%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 36.0% 的中赤字 3/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 57.9% 的中赤字 5/6／市場ミラーとの差 20R：実績 45.2% − ミラー 17.6% = Δ 27.6pt（95%区間 -7.3〜80.5、最高1R除き 4.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 5／予算で削除 0／予想で除外 16／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 60}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 15／予算で削除 4／予想で除外 22／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 154, 'BUDGET_COMPRESSED': 46}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 17R、2着が P2 役割 0R）：STATIC 0/3（平均4.67位）／STYLE_COND 0/3（平均5.0位） 救済0・喪失0／MARKET_COND 1/3（平均4.33位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 10R、2着が P2 役割 6R）：STATIC 8/10（平均4.2位）／STYLE_COND 7/10（平均4.3位） 救済0・喪失1／MARKET_COND 8/10（平均4.5位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 45,590 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 8 | 29,550 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 20 | 89,450 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
