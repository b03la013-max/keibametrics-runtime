# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 25／PAPER PFS 36.1%／正式推薦 PFS 215.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_W': 9, 'NONE': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 11 | 52.6 | 128.8 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| OHI | 3 | 10.0 | 64.9 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 11 | 25.6 | 343.1 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 4, 'NONE': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 36.1%／正式推薦 215.4%／実購入なし
5. Learning：RESULT署名検証 25／学習状態保存 25／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 25 | 32.0% | 64.0% | 32.0% | 24.0% | 32.0% | 8.0% | 36.0% | 1.88 |
| 正式推薦 | 25 | 36.0% | 64.0% | 64.0% | 88.0% | 100.0% | 80.0% | 52.0% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.0%（無作為10.5%、差+21.5）／P2 平均1.0頭 的中24.0%（無作為10.5%、差+13.5）／P3 平均1.0頭 的中32.0%（無作為10.5%、差+21.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.0%（無作為31.5%、差+32.5）／P2 平均5.96頭 的中88.0%（無作為62.2%、差+25.8）／P3 平均9.92頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.0/40（選択性補正込み）・能力順位 14.31/20（25R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.37/40（選択性補正込み）・能力順位 13.73/20（25R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（8.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 0R／的中 12R のうち的中赤字 9R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 57.6%（同じ25Rの実績 36.1%）／券種別 EXACTA 13点 PFS 53.1%／TRIFECTA 24点 PFS 0.0%／TRIO 125点 PFS 42.6%／WIDE 39点 PFS 33.6%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 44.1% 的中赤字 2/4／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 12R PFS 30.5% 的中赤字 6/7／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 23R：実績 34.7% − ミラー 50.3% = Δ -15.7pt（95%区間 -69.3〜31.6、最高1R除き -26.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（25R）／組だけ的中（三連単は外れ）6R・着順まで的中 13R／的中 20R のうち的中赤字 13R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 79.8%（同じ25Rの実績 215.4%）／券種別 EXACTA 459点 PFS 143.1%／TRIFECTA 1041点 PFS 247.3%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 100.2% 的中赤字 4/8／OPEN 1R PFS 3093.0% 的中赤字 0/1／SOLID 12R PFS 104.6% 的中赤字 8/10／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 22R：実績 241.6% − ミラー 44.4% = Δ 197.2pt（95%区間 5.9〜510.7、最高1R除き 59.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 11／予算で削除 0／予想で除外 22／未生成・券種なし 42／役割馬の行き先 {'PURCHASED': 75}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、25R×3券種）：購入 30／予算で削除 6／予想で除外 14／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 188, 'BUDGET_COMPRESSED': 60}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 17R、2着が P2 役割 3R）：STATIC 3/8（平均2.12位）／STYLE_COND 4/8（平均2.12位） 救済1・喪失0／MARKET_COND 2/7（平均3.14位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 9R、2着が P2 役割 16R）：STATIC 16/16（平均2.5位）／STYLE_COND 16/16（平均2.5位） 救済0・喪失0／MARKET_COND 13/15（平均3.07位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 54,620 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 39,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 25 | 84,620 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 9,690 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
