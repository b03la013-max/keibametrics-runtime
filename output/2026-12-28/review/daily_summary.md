# 地方版 2026-12-28 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 46.9%／正式推薦 PFS 44.1%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 20.9 | 41.8 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 2} |
| OHI | 7 | 92.4 | 48.0 | {'NONE': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 22R／PAPER発走前送信 20／正式試行 20・発走前送信 20（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 20／Signed FINAL 20／KRS5000 20／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 46.9%／正式推薦 44.1%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 20（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 42.1% | 63.2% | 42.1% | 15.8% | 42.1% | 21.1% | 26.3% | 1.58 |
| 正式推薦 | 19 | 36.8% | 57.9% | 57.9% | 78.9% | 100.0% | 63.2% | 42.1% | 1.68 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.1%（無作為11.0%、差+31.1）／P2 平均1.0頭 的中15.8%（無作為11.0%、差+4.8）／P3 平均1.0頭 的中42.1%（無作為11.0%、差+31.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.9%（無作為33.1%、差+24.8）／P2 平均6.0頭 的中78.9%（無作為66.2%、差+12.8）／P3 平均9.53頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.16/40（選択性補正込み）・能力順位 13.32/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.64/40（選択性補正込み）・能力順位 13.01/20（19R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（11.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 7R のうち的中赤字 2R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 52.6%（同じ19Rの実績 46.9%）／券種別 EXACTA 13点 PFS 37.7%／TRIFECTA 24点 PFS 0.0%／TRIO 95点 PFS 63.3%／WIDE 28点 PFS 27.5%／WIN 2点 PFS 165.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 18.8% 的中赤字 0/1／SOLID 11R PFS 63.4% 的中赤字 2/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 18R：実績 49.0% − ミラー 84.6% = Δ -35.6pt（95%区間 -102.8〜35.8、最高1R除き -60.9pt）／市場ミラー対象外 1/19R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）19R：PARTIAL 19R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 15R、NO_PRE_RACE_ODDS_WIDE 14R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 16,500円（14.5%）／保護層の資金比率 0.0（19R）／組だけ的中（三連単は外れ）0R・着順まで的中 8R／的中 9R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 47.6%（同じ19Rの実績 44.1%）／券種別 EXACTA 291点 PFS 35.8%／TRIFECTA 807点 PFS 46.8%／TRIO 42点 PFS 50.2%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 9.5% 的中赤字 2/2／SOLID 11R PFS 70.2% 的中赤字 4/7／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 18R：実績 46.5% − ミラー 50.0% = Δ -3.5pt（95%区間 -45.6〜44.5、最高1R除き -22.9pt）／市場ミラー対象外 1/19R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）19R：COMPUTED 2R・PARTIAL 12R・UNKNOWN 5R、Q_min 平均 0.03・回収割れの決着を含む 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 17R、NO_PRE_RACE_ODDS_TRIFECTA 15R、NO_PRE_RACE_ODDS_TRIO 6R）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 6／予算で削除 0／予想で除外 21／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 20／予算で削除 1／予想で除外 20／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 140, 'BUDGET_COMPRESSED': 41}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 11R、2着が P2 役割 3R）：STATIC 3/8（平均3.12位）／STYLE_COND 3/8（平均3.38位） 救済0・喪失0／MARKET_COND 2/8（平均3.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 8R、2着が P2 役割 9R）：STATIC 10/11（平均3.18位）／STYLE_COND 10/11（平均3.18位） 救済0・喪失0／MARKET_COND 11/11（平均2.91位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 21,270 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 81,270 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
