# 地方版 2026-12-30 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 47／PAPER PFS 50.3%／正式推薦 PFS 49.0%
- 第一失敗：{'PREDICTION_ROLE_W': 18, 'CAPITAL_EFFICIENCY': 17, 'NONE': 8, 'PREDICTION_ROLE_P2': 4}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：5R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 11 | 21.4 | 22.1 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 6} |
| MIZ | 12 | 94.9 | 117.6 | {'NONE': 6, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3} |
| OHI | 12 | 39.1 | 38.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 5, 'NONE': 2} |
| SON | 12 | 43.9 | 17.4 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 50.3%／正式推薦 49.0%／実購入なし
5. Learning：RESULT署名検証 47／学習状態保存 47／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 47 | 40.4% | 59.6% | 40.4% | 23.4% | 10.6% | 6.4% | 21.3% | 1.43 |
| 正式推薦 | 47 | 34.0% | 61.7% | 61.7% | 89.4% | 100.0% | 72.3% | 42.6% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.4%（無作為9.8%、差+30.6）／P2 平均1.0頭 的中23.4%（無作為9.8%、差+13.6）／P3 平均1.0頭 的中10.6%（無作為9.8%、差+0.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.7%（無作為29.4%、差+32.3）／P2 平均5.98頭 的中89.4%（無作為58.4%、差+31.0）／P3 平均10.64頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.34/40（選択性補正込み）・能力順位 13.67/20（47R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.58/40（選択性補正込み）・能力順位 14.0/20（47R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 16R のうち的中赤字 8R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 39.0%（同じ47Rの実績 50.1%）／券種別 EXACTA 10点 PFS 78.0%／TRIFECTA 16点 PFS 135.0%／TRIO 245点 PFS 43.6%（返還 100円・1R、返還後の有効投資 24,400円で PFS 43.8%）／WIDE 85点 PFS 49.3%／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 47.0% 的中赤字 1/5／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 22R PFS 60.4% 的中赤字 6/10／UNKNOWN 3R PFS 7.1% 的中赤字 1/1／市場ミラーとの差 44R：実績 52.8% − ミラー 47.0% = Δ 5.8pt（95%区間 -30.7〜47.0、最高1R除き -5.2pt）／市場ミラー対象外 3/47R（2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）47R：COMPUTED 3R・PARTIAL 43R・UNKNOWN 1R、Q_min 平均 0.0・回収割れの決着を含む 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 29R、NO_PRE_RACE_ODDS_WIDE 43R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 58,900円（20.9%）／保護層の資金比率 0.0（47R）／組だけ的中（三連単は外れ）10R・着順まで的中 17R／的中 30R のうち的中赤字 22R／損益分岐の倍率 平均 59.6倍／同じ点数を無作為に選んだ場合の期待PFS 32.5%（同じ47Rの実績 48.7%）／券種別 EXACTA 855点 PFS 43.4%（返還 300円・1R、返還後の有効投資 85,200円で PFS 43.5%）／TRIFECTA 1749点 PFS 46.1%（返還 900円・1R、返還後の有効投資 174,000円で PFS 46.4%）／TRIO 216点 PFS 90.1%（返還 500円・1R、返還後の有効投資 21,100円で PFS 92.2%）／荒れ度（発走前・1番人気オッズ）MID 21R PFS 55.0% 的中赤字 7/11／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 22R PFS 44.5% 的中赤字 15/18／UNKNOWN 3R PFS 56.4% 的中赤字 0/1／市場ミラーとの差 44R：実績 48.1% − ミラー 37.9% = Δ 10.3pt（95%区間 -14.1〜36.1、最高1R除き 3.7pt）／市場ミラー対象外 3/47R（2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）47R：COMPUTED 10R・PARTIAL 20R・UNKNOWN 17R、Q_min 平均 0.156・回収割れの決着を含む 10R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 37R、NO_PRE_RACE_ODDS_TRIFECTA 22R、NO_PRE_RACE_ODDS_TRIO 18R）
- PAPER 実着順の組の行き先（B1・証拠のみ、47R×3券種）：購入 13／予算で削除 0／予想で除外 40／未生成・券種なし 88／役割馬の行き先 {'PURCHASED': 141}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、47R×3券種）：購入 58／予算で削除 12／予想で除外 37／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 359, 'BUDGET_COMPRESSED': 141}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 28R、2着が P2 役割 6R）：STATIC 6/19（平均3.58位）／STYLE_COND 6/19（平均3.74位） 救済0・喪失0／MARKET_COND 4/19（平均3.26位） 救済2・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 29R／W外 18R、2着が P2 役割 25R）：STATIC 27/29（平均2.76位）／STYLE_COND 27/29（平均2.59位） 救済0・喪失0／MARKET_COND 28/28（平均2.96位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 22 | 88,660 | RECURRING |
| P1:ROLE_W_MISS | P1 | 18 | 101,780 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 47 | 190,660 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 4 | 17,040 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
