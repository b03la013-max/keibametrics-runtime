# 地方版 2026-12-30 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 44／PAPER PFS 53.7%／正式推薦 PFS 46.0%
- 第一失敗：{'PREDICTION_ROLE_W': 17, 'CAPITAL_EFFICIENCY': 17, 'NONE': 6, 'PREDICTION_ROLE_P2': 4}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：5R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 11 | 21.4 | 22.1 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 6} |
| MIZ | 11 | 105.7 | 117.8 | {'NONE': 5, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3} |
| OHI | 10 | 45.7 | 29.9 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| SON | 12 | 43.9 | 17.4 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 53.7%／正式推薦 46.0%／実購入なし
5. Learning：RESULT署名検証 44／学習状態保存 44／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 44 | 40.9% | 61.4% | 40.9% | 22.7% | 11.4% | 6.8% | 22.7% | 1.48 |
| 正式推薦 | 44 | 34.1% | 61.4% | 61.4% | 88.6% | 100.0% | 72.7% | 40.9% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.9%（無作為9.9%、差+31.0）／P2 平均1.0頭 的中22.7%（無作為9.9%、差+12.8）／P3 平均1.0頭 的中11.4%（無作為9.9%、差+1.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.4%（無作為29.8%、差+31.5）／P2 平均5.98頭 的中88.6%（無作為59.2%、差+29.4）／P3 平均10.45頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.66/40（選択性補正込み）・能力順位 13.77/20（44R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.38/40（選択性補正込み）・能力順位 13.91/20（44R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（3.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 16R のうち的中赤字 8R／損益分岐の倍率 平均 7.6倍／同じ点数を無作為に選んだ場合の期待PFS 41.0%（同じ44Rの実績 53.6%）／券種別 EXACTA 10点 PFS 78.0%／TRIFECTA 16点 PFS 135.0%／TRIO 228点 PFS 46.8%（返還 100円・1R、返還後の有効投資 22,700円で PFS 47.0%）／WIDE 79点 PFS 53.0%／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 20R PFS 49.2% 的中赤字 1/5／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 20R PFS 66.5% 的中赤字 6/10／UNKNOWN 3R PFS 7.1% 的中赤字 1/1／市場ミラーとの差 41R：実績 56.7% − ミラー 47.1% = Δ 9.6pt（95%区間 -29.6〜49.1、最高1R除き -2.1pt）／市場ミラー対象外 3/44R（2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）44R：COMPUTED 3R・PARTIAL 40R・UNKNOWN 1R、Q_min 平均 0.0・回収割れの決着を含む 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 28R、NO_PRE_RACE_ODDS_WIDE 40R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 51,700円（19.6%）／保護層の資金比率 0.0（44R）／組だけ的中（三連単は外れ）10R・着順まで的中 15R／的中 28R のうち的中赤字 22R／損益分岐の倍率 平均 59.6倍／同じ点数を無作為に選んだ場合の期待PFS 34.3%（同じ44Rの実績 45.7%）／券種別 EXACTA 804点 PFS 42.6%（返還 300円・1R、返還後の有効投資 80,100円で PFS 42.8%）／TRIFECTA 1644点 PFS 42.4%（返還 900円・1R、返還後の有効投資 163,500円で PFS 42.6%）／TRIO 192点 PFS 87.5%（返還 500円・1R、返還後の有効投資 18,700円で PFS 89.8%）／荒れ度（発走前・1番人気オッズ）MID 20R PFS 49.7% 的中赤字 7/10／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 20R PFS 43.2% 的中赤字 15/17／UNKNOWN 3R PFS 56.4% 的中赤字 0/1／市場ミラーとの差 41R：実績 45.0% − ミラー 40.0% = Δ 4.9pt（95%区間 -18.8〜31.0、最高1R除き -2.3pt）／市場ミラー対象外 3/44R（2026-12-30:KSM_01 NO_PREPOST_POPULARITY、2026-12-30:MIZ_01 NO_PREPOST_POPULARITY、2026-12-30:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）44R：COMPUTED 9R・PARTIAL 18R・UNKNOWN 17R、Q_min 平均 0.114・回収割れの決着を含む 9R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 35R、NO_PRE_RACE_ODDS_TRIFECTA 21R、NO_PRE_RACE_ODDS_TRIO 17R）
- PAPER 実着順の組の行き先（B1・証拠のみ、44R×3券種）：購入 13／予算で削除 0／予想で除外 37／未生成・券種なし 82／役割馬の行き先 {'PURCHASED': 132}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、44R×3券種）：購入 52／予算で削除 12／予想で除外 35／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 339, 'BUDGET_COMPRESSED': 121}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 26R、2着が P2 役割 6R）：STATIC 6/18（平均3.33位）／STYLE_COND 6/18（平均3.44位） 救済0・喪失0／MARKET_COND 4/18（平均3.28位） 救済2・喪失4
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 27R／W外 17R、2着が P2 役割 23R）：STATIC 25/27（平均2.81位）／STYLE_COND 25/27（平均2.59位） 救済0・喪失0／MARKET_COND 26/26（平均2.85位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 22 | 88,660 | RECURRING |
| P1:ROLE_W_MISS | P1 | 17 | 95,780 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 44 | 184,660 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 4 | 17,040 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
