# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 27／PAPER PFS 38.2%／正式推薦 PFS 48.1%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 7, 'NONE': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 7 | 75.0 | 36.1 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2} |
| KOC | 5 | 41.5 | 9.6 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 11 | 4.4 | 75.6 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 4 | 62.3 | 41.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 34／正式試行 34・発走前送信 34／本人確認 0
2. 計算完走：Full29 34／Signed FINAL 34／KRS5000 34／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 38.2%／正式推薦 48.1%／実購入なし
5. Learning：RESULT署名検証 27／学習状態保存 27／前Raceの学習状態を結合した正式Race 34（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '100R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '100R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 27 | 14.8% | 63.0% | 14.8% | 0.0% | 11.1% | 0.0% | 22.2% | 1.44 |
| 正式推薦 | 27 | 25.9% | 55.6% | 55.6% | 74.1% | 100.0% | 92.6% | 29.6% | 1.37 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中14.8%（無作為10.2%、差+4.7）／P2 平均1.0頭 的中0.0%（無作為10.2%、差-10.2）／P3 平均1.0頭 的中11.1%（無作為10.2%、差+1.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.6%（無作為30.5%、差+25.1）／P2 平均5.96頭 的中74.1%（無作為60.2%、差+13.9）／P3 平均10.19頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.3/40（選択性補正込み）・能力順位 13.29/20（27R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.66/40（選択性補正込み）・能力順位 12.43/20（27R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 10R のうち的中赤字 5R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 87.2%（同じ27Rの実績 38.2%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 139点 PFS 38.0%／WIDE 51点 PFS 41.2%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 15.6% 的中赤字 2/3／OPEN 2R PFS 34.0% 的中赤字 1/1／SOLID 12R PFS 64.9% 的中赤字 2/6／市場ミラーとの差 27R：実績 38.2% − ミラー 39.1% = Δ -0.9pt（95%区間 -23.6〜23.1、最高1R除き -0.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（27R）／組だけ的中（三連単は外れ）6R・着順まで的中 8R／的中 16R のうち的中赤字 11R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 176.5%（同じ27Rの実績 48.1%）／券種別 EXACTA 480点 PFS 64.0%／TRIFECTA 1139点 PFS 41.4%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 34.6% 的中赤字 5/7／OPEN 2R PFS 76.0% 的中赤字 0/1／SOLID 12R PFS 58.2% 的中赤字 6/8／市場ミラーとの差 27R：実績 48.1% − ミラー 28.3% = Δ 19.8pt（95%区間 -10.9〜62.2、最高1R除き 2.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 6／予算で削除 0／予想で除外 22／未生成・券種なし 53／役割馬の行き先 {'PURCHASED': 81}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 23／予算で削除 6／予想で除外 26／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 208, 'BUDGET_COMPRESSED': 67}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 23R、2着が P2 役割 0R）：STATIC 0/4（平均4.5位）／STYLE_COND 0/4（平均4.75位） 救済0・喪失0／MARKET_COND 2/4（平均3.5位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 12R、2着が P2 役割 10R）：STATIC 12/15（平均4.27位）／STYLE_COND 11/15（平均4.27位） 救済0・喪失1／MARKET_COND 13/15（平均4.13位） 救済2・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 12 | 56,980 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 11 | 45,910 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 27 | 111,810 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
