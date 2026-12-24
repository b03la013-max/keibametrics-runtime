# 地方版 2026-12-24 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 7／PAPER PFS 42.3%／正式推薦 PFS 23.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| SON | 5 | 39.5 | 19.3 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1} |
| URW | 2 | 48.8 | 33.7 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 11／正式試行 11・発走前送信 11（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 11／Signed FINAL 11／KRS5000 11／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 42.3%／正式推薦 23.4%／実購入なし
5. Learning：RESULT署名検証 8／学習状態保存 8／前Raceの学習状態を結合した正式Race 11（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 7 | 42.9% | 42.9% | 42.9% | 14.3% | 0.0% | 0.0% | 57.1% | 1.71 |
| 正式推薦 | 7 | 14.3% | 71.4% | 71.4% | 71.4% | 100.0% | 71.4% | 14.3% | 2.0 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.9%（無作為10.8%、差+32.1）／P2 平均1.0頭 的中14.3%（無作為10.8%、差+3.5）／P3 平均1.0頭 的中0.0%（無作為10.8%、差-10.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中71.4%（無作為32.3%、差+39.2）／P2 平均6.0頭 的中71.4%（無作為64.5%、差+6.9）／P3 平均9.86頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.14/40（選択性補正込み）・能力順位 14.88/20（7R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.78/40（選択性補正込み）・能力順位 14.49/20（7R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 4R のうち的中赤字 3R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 18.3%（同じ7Rの実績 42.3%）／券種別 TRIO 39点 PFS 42.6%／WIDE 14点 PFS 41.4%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 49.3% 的中赤字 1/1／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 3R PFS 67.4% 的中赤字 2/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 6R：実績 48.7% − ミラー 76.1% = Δ -27.4pt（95%区間 -106.1〜24.3、最高1R除き -32.6pt）／市場ミラー対象外 1/7R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_TRIO 7R、NO_PRE_RACE_ODDS_WIDE 7R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（7R）／組だけ的中（三連単は外れ）1R・着順まで的中 1R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 9.6%（同じ7Rの実績 23.4%）／券種別 EXACTA 84点 PFS 50.7%／TRIFECTA 126点 PFS 5.2%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 67.3% 的中赤字 1/1／SOLID 3R PFS 11.6% 的中赤字 1/1／UNKNOWN 1R PFS 61.7% 的中赤字 1/1／市場ミラーとの差 6R：実績 17.0% − ミラー 76.3% = Δ -59.3pt（95%区間 -119.2〜-8.9、最高1R除き -71.2pt）／市場ミラー対象外 1/7R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 7R）
- PAPER 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 4／予算で削除 0／予想で除外 3／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 21}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 4／予算で削除 3／予想で除外 8／未生成・券種なし 6／役割馬の行き先 {'PURCHASED': 42, 'BUDGET_COMPRESSED': 27}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 4R、2着が P2 役割 0R）：STATIC 0/3（平均3.33位）／STYLE_COND 0/3（平均3.33位） 救済0・喪失0／MARKET_COND 1/3（平均1.67位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 2R、2着が P2 役割 3R）：STATIC 3/5（平均4.4位）／STYLE_COND 3/5（平均4.6位） 救済0・喪失0／MARKET_COND 4/4（平均1.5位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 3 | 4,090 | RECURRING |
| P1:ROLE_W_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 7 | 16,090 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
