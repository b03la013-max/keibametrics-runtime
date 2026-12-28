# 地方版 2026-12-28 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 18／PAPER PFS 26.2%／正式推薦 PFS 39.4%
- 第一失敗：{'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 20.9 | 41.8 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 2} |
| OHI | 6 | 37.1 | 34.6 | {'NONE': 1, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 22R／PAPER発走前送信 19／正式試行 19・発走前送信 19（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 19／Signed FINAL 19／KRS5000 19／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 26.2%／正式推薦 39.4%／実購入なし
5. Learning：RESULT署名検証 18／学習状態保存 18／前Raceの学習状態を結合した正式Race 19（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 38.9% | 61.1% | 38.9% | 16.7% | 38.9% | 16.7% | 22.2% | 1.56 |
| 正式推薦 | 18 | 33.3% | 55.6% | 55.6% | 77.8% | 100.0% | 61.1% | 38.9% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中38.9%（無作為11.2%、差+27.6）／P2 平均1.0頭 的中16.7%（無作為11.2%、差+5.4）／P3 平均1.0頭 的中38.9%（無作為11.2%、差+27.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.6%（無作為33.7%、差+21.8）／P2 平均6.0頭 的中77.8%（無作為67.5%、差+10.3）／P3 平均9.28頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.61/40（選択性補正込み）・能力順位 13.06/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.0/40（選択性補正込み）・能力順位 12.76/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（11.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 6R のうち的中赤字 2R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 55.0%（同じ18Rの実績 26.2%）／券種別 EXACTA 11点 PFS 44.5%／TRIFECTA 24点 PFS 0.0%／TRIO 90点 PFS 28.7%／WIDE 28点 PFS 27.5%／WIN 1点 PFS 200.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 18.8% 的中赤字 0/1／SOLID 10R PFS 32.0% 的中赤字 2/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 17R：実績 27.5% − ミラー 88.4% = Δ -60.9pt（95%区間 -120.2〜-14.2、最高1R除き -63.9pt）／市場ミラー対象外 1/18R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）18R：PARTIAL 18R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 4R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 14R、NO_PRE_RACE_ODDS_WIDE 14R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 13,900円（12.9%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）0R・着順まで的中 7R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 50.0%（同じ18Rの実績 39.4%）／券種別 EXACTA 276点 PFS 36.1%／TRIFECTA 768点 PFS 39.7%／TRIO 36点 PFS 58.6%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 9.5% 的中赤字 2/2／SOLID 10R PFS 64.3% 的中赤字 4/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 17R：実績 41.7% − ミラー 52.5% = Δ -10.8pt（95%区間 -50.8〜42.9、最高1R除き -31.8pt）／市場ミラー対象外 1/18R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）18R：COMPUTED 2R・PARTIAL 12R・UNKNOWN 4R、Q_min 平均 0.03・回収割れの決着を含む 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 16R、NO_PRE_RACE_ODDS_TRIFECTA 14R、NO_PRE_RACE_ODDS_TRIO 5R）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 5／予算で削除 0／予想で除外 20／未生成・券種なし 29／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 18／予算で削除 1／予想で除外 20／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 133, 'BUDGET_COMPRESSED': 34}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 11R、2着が P2 役割 3R）：STATIC 3/7（平均3.14位）／STYLE_COND 3/7（平均3.43位） 救済0・喪失0／MARKET_COND 2/7（平均2.71位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 8R、2着が P2 役割 8R）：STATIC 9/10（平均3.3位）／STYLE_COND 9/10（平均3.3位） 救済0・喪失0／MARKET_COND 10/10（平均2.7位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 21,270 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 81,270 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
