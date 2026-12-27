# 地方版 2026-12-27 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 26／PAPER PFS 16.5%／正式推薦 PFS 64.0%
- 第一失敗：{'NONE': 4, 'PREDICTION_ROLE_P2': 7, 'PREDICTION_ROLE_W': 10, 'CAPITAL_EFFICIENCY': 5}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 5 | 51.6 | 160.4 | {'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 3.8 | 60.3 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| SAG | 9 | 14.1 | 15.3 | {'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 33R／PAPER発走前送信 30／正式試行 30・発走前送信 30（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 16.5%／正式推薦 64.0%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 26 | 23.1% | 61.5% | 23.1% | 15.4% | 15.4% | 3.8% | 7.7% | 1.38 |
| 正式推薦 | 26 | 42.3% | 61.5% | 61.5% | 57.7% | 100.0% | 65.4% | 26.9% | 1.46 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中23.1%（無作為9.4%、差+13.7）／P2 平均1.0頭 的中15.4%（無作為9.4%、差+6.0）／P3 平均1.0頭 的中15.4%（無作為9.4%、差+6.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.5%（無作為28.3%、差+33.3）／P2 平均6.0頭 的中57.7%（無作為56.5%、差+1.2）／P3 平均10.85頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.04/40（選択性補正込み）・能力順位 13.56/20（26R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.05/40（選択性補正込み）・能力順位 13.96/20（26R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（3.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 7.7倍／同じ点数を無作為に選んだ場合の期待PFS 52.2%（同じ26Rの実績 16.5%）／券種別 EXACTA 7点 PFS 47.1%／TRIFECTA 8点 PFS 0.0%／TRIO 136点 PFS 11.3%／WIDE 46点 PFS 27.6%／WIN 2点 PFS 70.0%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 14.7% 的中赤字 1/2／OPEN 2R PFS 13.8% 的中赤字 1/1／SOLID 8R PFS 22.0% 的中赤字 2/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 25R：実績 17.1% − ミラー 56.1% = Δ -39.0pt（95%区間 -99.4〜3.8、最高1R除き -38.5pt）／市場ミラー対象外 1/26R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）26R：PARTIAL 25R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 26R、NO_PRE_RACE_ODDS_WIDE 23R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 14,200円（9.1%）／保護層の資金比率 0.0（26R）／組だけ的中（三連単は外れ）5R・着順まで的中 7R／的中 10R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 37.0%（同じ26Rの実績 64.0%）／券種別 EXACTA 417点 PFS 48.8%／TRIFECTA 1083点 PFS 62.9%／TRIO 60点 PFS 188.8%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 21.4% 的中赤字 3/4／OPEN 2R PFS 51.7% 的中赤字 0/1／SOLID 8R PFS 153.0% 的中赤字 2/4／UNKNOWN 1R PFS 14.5% 的中赤字 1/1／市場ミラーとの差 25R：実績 66.0% − ミラー 125.6% = Δ -59.7pt（95%区間 -218.9〜70.0、最高1R除き -86.8pt）／市場ミラー対象外 1/26R（2026-12-27:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）26R：PARTIAL 20R・UNKNOWN 6R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 26R、NO_PRE_RACE_ODDS_TRIFECTA 26R、NO_PRE_RACE_ODDS_TRIO 5R）
- PAPER 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 3／予算で削除 0／予想で除外 27／未生成・券種なし 48／役割馬の行き先 {'PURCHASED': 78}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 19／予算で削除 6／予想で除外 33／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 190, 'BUDGET_COMPRESSED': 92}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 20R、2着が P2 役割 2R）：STATIC 2/6（平均5.67位）／STYLE_COND 2/6（平均5.5位） 救済0・喪失0／MARKET_COND 2/6（平均2.33位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 10R、2着が P2 役割 9R）：STATIC 9/16（平均4.94位）／STYLE_COND 10/16（平均4.88位） 救済1・喪失0／MARKET_COND 12/15（平均3.87位） 救済5・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 58,160 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 16,640 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 26 | 112,640 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
