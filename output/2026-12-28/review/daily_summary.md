# 地方版 2026-12-28 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 22／PAPER PFS 49.7%／正式推薦 PFS 47.8%
- 第一失敗：{'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 7, 'NONE': 3, 'PREDICTION_ROLE_P2': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：2R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 20.9 | 41.8 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 2} |
| OHI | 10 | 86.8 | 55.0 | {'NONE': 2, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 22R／PAPER発走前送信 22／正式試行 22・発走前送信 22（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 49.7%／正式推薦 47.8%／実購入なし
5. Learning：RESULT署名検証 22／学習状態保存 22／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 22 | 40.9% | 59.1% | 40.9% | 13.6% | 40.9% | 18.2% | 22.7% | 1.59 |
| 正式推薦 | 22 | 31.8% | 54.5% | 54.5% | 81.8% | 100.0% | 68.2% | 45.5% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.9%（無作為10.7%、差+30.2）／P2 平均1.0頭 的中13.6%（無作為10.7%、差+3.0）／P3 平均1.0頭 的中40.9%（無作為10.7%、差+30.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中54.5%（無作為32.1%、差+22.5）／P2 平均6.0頭 的中81.8%（無作為64.1%、差+17.7）／P3 平均9.86頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.82/40（選択性補正込み）・能力順位 13.6/20（22R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.78/40（選択性補正込み）・能力順位 13.21/20（22R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（9.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 8R のうち的中赤字 2R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 48.8%（同じ22Rの実績 49.7%）／券種別 EXACTA 13点 PFS 37.7%／TRIFECTA 24点 PFS 0.0%／TRIO 110点 PFS 54.6%／WIDE 34点 PFS 66.5%／WIN 2点 PFS 165.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 34.2% 的中赤字 0/2／SOLID 11R PFS 63.4% 的中赤字 2/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 21R：実績 51.6% − ミラー 76.4% = Δ -24.8pt（95%区間 -85.0〜39.1、最高1R除き -46.4pt）／市場ミラー対象外 1/22R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）22R：PARTIAL 22R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 18R、NO_PRE_RACE_ODDS_WIDE 17R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 21,900円（16.6%）／保護層の資金比率 0.0（22R）／組だけ的中（三連単は外れ）0R・着順まで的中 10R／的中 12R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 42.4%（同じ22Rの実績 47.8%）／券種別 EXACTA 345点 PFS 40.3%／TRIFECTA 915点 PFS 51.5%／TRIO 60点 PFS 35.2%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 28.1% 的中赤字 4/5／SOLID 11R PFS 70.2% 的中赤字 4/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 21R：実績 50.1% − ミラー 52.5% = Δ -2.3pt（95%区間 -38.9〜40.8、最高1R除き -18.8pt）／市場ミラー対象外 1/22R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）22R：COMPUTED 2R・PARTIAL 13R・UNKNOWN 7R、Q_min 平均 0.03・回収割れの決着を含む 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 20R、NO_PRE_RACE_ODDS_TRIFECTA 18R、NO_PRE_RACE_ODDS_TRIO 9R）
- PAPER 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 6／予算で削除 0／予想で除外 24／未生成・券種なし 36／役割馬の行き先 {'PURCHASED': 66}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 25／予算で削除 1／予想で除外 21／未生成・券種なし 19／役割馬の行き先 {'PURCHASED': 163, 'BUDGET_COMPRESSED': 54}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 13R、2着が P2 役割 3R）：STATIC 3/9（平均3.0位）／STYLE_COND 3/9（平均3.22位） 救済0・喪失0／MARKET_COND 2/9（平均2.89位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 10R、2着が P2 役割 10R）：STATIC 11/12（平均3.0位）／STYLE_COND 11/12（平均3.0位） 救済0・喪失0／MARKET_COND 12/12（平均2.83位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 52,680 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 8 | 28,130 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 22 | 88,130 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
