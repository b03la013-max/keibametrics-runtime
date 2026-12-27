# 地方版 2026-12-27 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 17／PAPER PFS 16.7%／正式推薦 PFS 26.9%
- 第一失敗：{'NONE': 2, 'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 3}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 3 | 55.2 | 56.6 | {'NONE': 1, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 1} |
| MIZ | 11 | 4.1 | 26.2 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| SAG | 3 | 27.1 | 0.0 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 1} |

## 日次自律監査

1. 配送：管理 33R／PAPER発走前送信 23／正式試行 23・発走前送信 23（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 23／Signed FINAL 23／KRS5000 23／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 16.7%／正式推薦 26.9%／実購入なし
5. Learning：RESULT署名検証 18／学習状態保存 18／前Raceの学習状態を結合した正式Race 23（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 17 | 17.6% | 58.8% | 17.6% | 17.6% | 5.9% | 0.0% | 11.8% | 1.29 |
| 正式推薦 | 17 | 47.1% | 58.8% | 58.8% | 52.9% | 100.0% | 64.7% | 23.5% | 1.41 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中17.6%（無作為9.3%、差+8.4）／P2 平均1.0頭 的中17.6%（無作為9.3%、差+8.4）／P3 平均1.0頭 的中5.9%（無作為9.3%、差-3.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中58.8%（無作為27.9%、差+30.9）／P2 平均6.0頭 的中52.9%（無作為55.8%、差-2.8）／P3 平均10.94頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.29/40（選択性補正込み）・能力順位 13.4/20（17R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.54/40（選択性補正込み）・能力順位 13.82/20（17R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 4R のうち的中赤字 3R／損益分岐の倍率 平均 7.2倍／同じ点数を無作為に選んだ場合の期待PFS 59.2%（同じ17Rの実績 16.7%）／券種別 TRIO 89点 PFS 17.3%／WIDE 34点 PFS 15.3%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 14.7% 的中赤字 0/1／OPEN 2R PFS 13.8% 的中赤字 1/1／SOLID 3R PFS 32.4% 的中赤字 2/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 16R：実績 17.8% − ミラー 33.0% = Δ -15.3pt（95%区間 -54.1〜11.0、最高1R除き -12.8pt）／市場ミラー対象外 1/17R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）17R：PARTIAL 16R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_TRIO 17R、NO_PRE_RACE_ODDS_WIDE 17R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 8,900円（8.7%）／保護層の資金比率 0.0（17R）／組だけ的中（三連単は外れ）4R・着順まで的中 4R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 36.6%（同じ17Rの実績 26.9%）／券種別 EXACTA 276点 PFS 25.6%／TRIFECTA 708点 PFS 27.2%／TRIO 36点 PFS 32.2%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 25.2% 的中赤字 2/3／OPEN 2R PFS 51.7% 的中赤字 0/1／SOLID 3R PFS 21.1% 的中赤字 1/1／UNKNOWN 1R PFS 14.5% 的中赤字 1/1／市場ミラーとの差 16R：実績 27.7% − ミラー 80.4% = Δ -52.7pt（95%区間 -201.4〜36.6、最高1R除き -66.3pt）／市場ミラー対象外 1/17R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）17R：PARTIAL 13R・UNKNOWN 4R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 17R、NO_PRE_RACE_ODDS_TRIFECTA 17R、NO_PRE_RACE_ODDS_TRIO 3R）
- PAPER 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 2／予算で削除 0／予想で除外 15／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 51}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、17R×3券種）：購入 11／予算で削除 3／予想で除外 23／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 124, 'BUDGET_COMPRESSED': 62}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 14R、2着が P2 役割 1R）：STATIC 1/3（平均6.33位）／STYLE_COND 1/3（平均6.33位） 救済0・喪失0／MARKET_COND 2/3（平均2.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 7R、2着が P2 役割 5R）：STATIC 5/10（平均4.7位）／STYLE_COND 6/10（平均4.9位） 救済1・喪失0／MARKET_COND 6/9（平均4.44位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 40,160 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 12,910 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 17 | 78,910 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
