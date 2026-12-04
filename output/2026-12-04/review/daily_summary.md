# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 30.1%／正式推薦 PFS 260.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 7, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 8 | 47.5 | 151.7 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 2, 'NONE': 1} |
| OHI | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| SON | 8 | 15.3 | 401.0 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 30.1%／正式推薦 260.1%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 35.3% | 52.9% | 35.3% | 23.5% | 47.1% | 11.8% | 35.3% | 1.82 |
| 正式推薦 | 17 | 23.5% | 58.8% | 58.8% | 88.2% | 100.0% | 76.5% | 47.1% | 1.65 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.3%（無作為10.3%、差+25.0）／P2 平均1.0頭 的中23.5%（無作為10.3%、差+13.3）／P3 平均1.0頭 的中47.1%（無作為10.3%、差+36.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.8%（無作為30.8%、差+28.1）／P2 平均5.94頭 的中88.2%（無作為60.3%、差+27.9）／P3 平均10.12頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.24/40（選択性補正込み）・能力順位 14.05/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.18/40（選択性補正込み）・能力順位 13.52/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（12.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 8R のうち的中赤字 7R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 71.2%（同じ17Rの実績 30.1%）／券種別 EXACTA 11点 PFS 62.7%／TRIFECTA 24点 PFS 0.0%／TRIO 85点 PFS 32.1%／WIDE 25点 PFS 39.2%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 67.5% 的中赤字 1/2／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 10R PFS 16.2% 的中赤字 5/5／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 15R：実績 27.0% − ミラー 48.3% = Δ -21.3pt（95%区間 -86.9〜32.7、最高1R除き -37.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）3R・着順まで的中 8R／的中 13R のうち的中赤字 10R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 104.6%（同じ17Rの実績 260.1%）／券種別 EXACTA 306点 PFS 192.0%／TRIFECTA 714点 PFS 289.3%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 11.4% 的中赤字 2/2／OPEN 1R PFS 3093.0% 的中赤字 0/1／SOLID 10R PFS 124.8% 的中赤字 7/9／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 14R：実績 310.8% − ミラー 38.5% = Δ 272.2pt（95%区間 -3.2〜768.2、最高1R除き 55.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 8／予算で削除 0／予想で除外 16／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 19／予算で削除 4／予想で除外 11／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 128, 'BUDGET_COMPRESSED': 44}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 11R、2着が P2 役割 2R）：STATIC 2/6（平均2.33位）／STYLE_COND 3/6（平均2.17位） 救済1・喪失0／MARKET_COND 1/5（平均3.6位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 7R、2着が P2 役割 10R）：STATIC 10/10（平均2.8位）／STYLE_COND 10/10（平均2.6位） 救済0・喪失0／MARKET_COND 7/9（平均3.78位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 10 | 42,300 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 33,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 66,300 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,210 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
