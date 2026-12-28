# 地方版 2026-12-28 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 22.4%／正式推薦 PFS 42.0%
- 第一失敗：{'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 5, 'NONE': 2, 'PREDICTION_ROLE_P2': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 20.9 | 41.8 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 2} |
| OHI | 4 | 26.5 | 42.4 | {'NONE': 1, 'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 22R／PAPER発走前送信 17／正式試行 17・発走前送信 17（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 17／Signed FINAL 17／KRS5000 17／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 22.4%／正式推薦 42.0%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 17（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 37.5% | 56.2% | 37.5% | 12.5% | 37.5% | 18.8% | 18.8% | 1.5 |
| 正式推薦 | 16 | 37.5% | 56.2% | 56.2% | 75.0% | 100.0% | 56.2% | 37.5% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中37.5%（無作為11.6%、差+25.9）／P2 平均1.0頭 的中12.5%（無作為11.6%、差+0.9）／P3 平均1.0頭 的中37.5%（無作為11.6%、差+25.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中56.2%（無作為34.7%、差+21.6）／P2 平均6.0頭 的中75.0%（無作為69.4%、差+5.6）／P3 平均9.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.69/40（選択性補正込み）・能力順位 12.59/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.56/40（選択性補正込み）・能力順位 12.6/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（12.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 5R のうち的中赤字 2R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 57.2%（同じ16Rの実績 22.4%）／券種別 EXACTA 11点 PFS 44.5%／TRIFECTA 24点 PFS 0.0%／TRIO 80点 PFS 22.4%／WIDE 24点 PFS 27.1%／WIN 1点 PFS 200.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 21.9% 的中赤字 0/1／SOLID 9R PFS 24.3% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 15R：実績 23.5% − ミラー 96.8% = Δ -73.2pt（95%区間 -137.5〜-24.8、最高1R除き -77.3pt）／市場ミラー対象外 1/16R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）16R：PARTIAL 16R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 4R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 13R、NO_PRE_RACE_ODDS_WIDE 12R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 9,800円（10.2%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）0R・着順まで的中 6R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 52.8%（同じ16Rの実績 42.0%）／券種別 EXACTA 243点 PFS 40.2%／TRIFECTA 693点 PFS 42.2%／TRIO 24点 PFS 55.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 11.0% 的中赤字 2/2／SOLID 9R PFS 67.3% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 15R：実績 44.8% − ミラー 57.0% = Δ -12.2pt（95%区間 -58.8〜44.6、最高1R除き -36.4pt）／市場ミラー対象外 1/16R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）16R：COMPUTED 1R・PARTIAL 11R・UNKNOWN 4R、Q_min 平均 0.0・回収割れの決着を含む 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 15R、NO_PRE_RACE_ODDS_TRIFECTA 13R、NO_PRE_RACE_ODDS_TRIO 4R）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 4／予算で削除 0／予想で除外 19／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 15／予算で削除 1／予想で除外 18／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 118, 'BUDGET_COMPRESSED': 26}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 10R、2着が P2 役割 2R）：STATIC 2/6（平均3.5位）／STYLE_COND 2/6（平均3.83位） 救済0・喪失0／MARKET_COND 1/6（平均3.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 7R、2着が P2 役割 7R）：STATIC 8/9（平均3.56位）／STYLE_COND 8/9（平均3.56位） 救済0・喪失0／MARKET_COND 9/9（平均2.89位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 17,540 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 71,540 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
