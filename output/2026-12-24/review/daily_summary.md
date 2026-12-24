# 地方版 2026-12-24 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 47／PAPER PFS 45.5%／正式推薦 PFS 58.0%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 16, 'NONE': 7, 'PREDICTION_ROLE_P2': 7, 'TICKET_SELECTION': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：1R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| NGY | 12 | 77.6 | 83.6 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 6, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| OHI | 11 | 27.7 | 73.9 | {'PREDICTION_ROLE_W': 4, 'NONE': 3, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 3} |
| SON | 12 | 53.6 | 46.9 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'PREDICTION_ROLE_P2': 1, 'NONE': 2} |
| URW | 12 | 23.2 | 28.1 | {'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 45.5%／正式推薦 58.0%／実購入なし
5. Learning：RESULT署名検証 47／学習状態保存 47／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 47 | 27.7% | 61.7% | 27.7% | 19.1% | 14.9% | 4.3% | 34.0% | 1.7 |
| 正式推薦 | 47 | 27.7% | 66.0% | 66.0% | 80.9% | 100.0% | 66.0% | 23.4% | 1.81 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.7%（無作為9.6%、差+18.0）／P2 平均1.0頭 的中19.1%（無作為9.6%、差+9.5）／P3 平均1.0頭 的中14.9%（無作為9.6%、差+5.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.0%（無作為28.9%、差+37.0）／P2 平均6.0頭 的中80.9%（無作為57.9%、差+23.0）／P3 平均10.74頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.91/40（選択性補正込み）・能力順位 14.76/20（47R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.2/40（選択性補正込み）・能力順位 14.74/20（47R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（1.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）16R・着順まで的中 0R／的中 23R のうち的中赤字 16R／損益分岐の倍率 平均 7.3倍／同じ点数を無作為に選んだ場合の期待PFS 25.8%（同じ47Rの実績 44.2%）／券種別 EXACTA 7点 PFS 0.0%（返還 100円・1R、返還後の有効投資 600円で PFS 0.0%）／TRIFECTA 8点 PFS 0.0%／TRIO 247点 PFS 44.9%（返還 700円・2R、返還後の有効投資 24,000円で PFS 46.2%）／WIDE 88点 PFS 49.1%（返還 200円・1R、返還後の有効投資 8,600円で PFS 50.2%）／WIN 2点 PFS 65.0%／荒れ度（発走前・1番人気オッズ）MID 24R PFS 52.0% 的中赤字 8/10／OPEN 6R PFS 0.0% 的中赤字 0/0／SOLID 16R PFS 52.9% 的中赤字 8/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 46R：実績 45.1% − ミラー 63.2% = Δ -18.2pt（95%区間 -57.9〜23.0、最高1R除き -31.8pt）／市場ミラー対象外 1/47R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）47R：PARTIAL 46R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 47R、NO_PRE_RACE_ODDS_WIDE 44R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 13,000円（9.2%）／保護層の資金比率 0.0（47R）／組だけ的中（三連単は外れ）7R・着順まで的中 9R／的中 24R のうち的中赤字 17R／損益分岐の倍率 平均 29.7倍／同じ点数を無作為に選んだ場合の期待PFS 26.0%（同じ47Rの実績 57.5%）／券種別 EXACTA 580点 PFS 64.6%（返還 400円・2R、返還後の有効投資 57,600円で PFS 65.1%）／TRIFECTA 764点 PFS 52.9%（返還 800円・1R、返還後の有効投資 75,600円で PFS 53.4%）／TRIO 66点 PFS 49.4%／荒れ度（発走前・1番人気オッズ）MID 24R PFS 60.4% 的中赤字 6/9／OPEN 6R PFS 27.2% 的中赤字 3/3／SOLID 16R PFS 65.1% 的中赤字 7/11／UNKNOWN 1R PFS 61.7% 的中赤字 1/1／市場ミラーとの差 46R：実績 57.5% − ミラー 54.0% = Δ 3.5pt（95%区間 -34.3〜50.3、最高1R除き -13.4pt）／市場ミラー対象外 1/47R（2026-12-24:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）47R：PARTIAL 39R・UNKNOWN 8R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 47R、NO_PRE_RACE_ODDS_TRIFECTA 47R、NO_PRE_RACE_ODDS_TRIO 11R）
- PAPER 実着順の組の行き先（B1・証拠のみ、47R×3券種）：購入 16／予算で削除 0／予想で除外 35／未生成・券種なし 90／役割馬の行き先 {'PURCHASED': 141}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、47R×3券種）：購入 35／予算で削除 20／予想で除外 46／未生成・券種なし 40／役割馬の行き先 {'BUDGET_COMPRESSED': 222, 'PURCHASED': 283}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 34R、2着が P2 役割 4R）：STATIC 4/13（平均3.77位）／STYLE_COND 2/13（平均3.85位） 救済0・喪失2／MARKET_COND 3/13（平均3.23位） 救済2・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 31R／W外 16R、2着が P2 役割 24R）：STATIC 26/31（平均3.48位）／STYLE_COND 26/31（平均3.45位） 救済0・喪失0／MARKET_COND 27/30（平均2.67位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 17 | 32,300 | RECURRING |
| P1:ROLE_W_MISS | P1 | 16 | 45,990 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 20,900 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 2 | 5,060 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 47 | 100,100 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 3,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
