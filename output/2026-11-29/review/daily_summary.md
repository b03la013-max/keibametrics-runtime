# 地方版 2026-11-29 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 43／PAPER PFS 43.3%／正式推薦 PFS 46.0%
- 第一失敗：{'PREDICTION_ROLE_W': 17, 'PREDICTION_ROLE_P2': 8, 'CAPITAL_EFFICIENCY': 14, 'NONE': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 76.6 | 29.6 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2} |
| KOC | 11 | 59.9 | 27.9 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| MIZ | 12 | 4.1 | 79.8 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |
| SAG | 11 | 43.3 | 40.5 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 44R／PAPER発走前送信 44／正式試行 44・発走前送信 44／本人確認 0
2. 計算完走：Full29 44／Signed FINAL 44／KRS5000 44／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 43.3%／正式推薦 46.0%／実購入なし
5. Learning：RESULT署名検証 43／学習状態保存 43／前Raceの学習状態を結合した正式Race 44（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '100R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 43 | 27.9% | 65.1% | 27.9% | 4.7% | 14.0% | 0.0% | 23.3% | 1.47 |
| 正式推薦 | 43 | 37.2% | 60.5% | 60.5% | 74.4% | 100.0% | 93.0% | 30.2% | 1.42 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.9%（無作為10.2%、差+17.7）／P2 平均1.0頭 的中4.7%（無作為10.2%、差-5.5）／P3 平均1.0頭 的中14.0%（無作為10.2%、差+3.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.5%（無作為30.5%、差+30.0）／P2 平均5.98頭 的中74.4%（無作為60.5%、差+13.9）／P3 平均10.16頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.26/40（選択性補正込み）・能力順位 13.54/20（43R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.32/40（選択性補正込み）・能力順位 13.03/20（43R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 18R のうち的中赤字 10R／損益分岐の倍率 平均 7.1倍／同じ点数を無作為に選んだ場合の期待PFS 71.2%（同じ43Rの実績 43.3%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 219点 PFS 43.5%／WIDE 83点 PFS 44.6%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 15.5% 的中赤字 3/4／OPEN 2R PFS 34.0% 的中赤字 1/1／SOLID 22R PFS 69.2% 的中赤字 6/13／市場ミラーとの差 43R：実績 43.3% − ミラー 42.1% = Δ 1.3pt（95%区間 -17.0〜21.3、最高1R除き 2.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（43R）／組だけ的中（三連単は外れ）9R・着順まで的中 13R／的中 28R のうち的中赤字 20R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 117.6%（同じ43Rの実績 46.0%）／券種別 EXACTA 759点 PFS 63.9%／TRIFECTA 1820点 PFS 38.5%／荒れ度（発走前・1番人気オッズ）MID 19R PFS 39.4% 的中赤字 8/12／OPEN 2R PFS 76.0% 的中赤字 0/1／SOLID 22R PFS 49.0% 的中赤字 12/15／市場ミラーとの差 43R：実績 46.0% − ミラー 57.2% = Δ -11.2pt（95%区間 -72.0〜34.8、最高1R除き -22.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 10／予算で削除 0／予想で除外 34／未生成・券種なし 85／役割馬の行き先 {'PURCHASED': 129}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、43R×3券種）：購入 40／予算で削除 12／予想で除外 37／未生成・券種なし 40／役割馬の行き先 {'PURCHASED': 330, 'BUDGET_COMPRESSED': 107}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 31R、2着が P2 役割 2R）：STATIC 2/12（平均3.92位）／STYLE_COND 1/12（平均3.92位） 救済0・喪失1／MARKET_COND 5/12（平均2.83位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 26R／W外 17R、2着が P2 役割 18R）：STATIC 21/26（平均4.23位）／STYLE_COND 20/26（平均4.15位） 救済0・喪失1／MARKET_COND 23/26（平均3.54位） 救済4・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 20 | 84,980 | RECURRING |
| P1:ROLE_W_MISS | P1 | 17 | 72,380 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 8 | 48,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 43 | 174,880 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 5,900 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
