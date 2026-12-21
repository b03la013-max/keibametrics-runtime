# 地方版 2026-12-21 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 5／PAPER PFS 3.4%／正式推薦 PFS 13.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 4 | 3.8 | 11.2 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 1} |
| URW | 1 | 0.0 | 43.7 | {'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 9／正式試行 9・発走前送信 9（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 9／Signed FINAL 9／KRS5000 9／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 3.4%／正式推薦 13.6%／実購入なし
5. Learning：RESULT署名検証 5／学習状態保存 5／前Raceの学習状態を結合した正式Race 9（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 5 | 40.0% | 100.0% | 40.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.4 |
| 正式推薦 | 5 | 40.0% | 80.0% | 80.0% | 80.0% | 100.0% | 80.0% | 20.0% | 1.4 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為9.2%、差+30.8）／P2 平均1.0頭 的中0.0%（無作為9.2%、差-9.2）／P3 平均1.0頭 的中0.0%（無作為9.2%、差-9.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中80.0%（無作為27.5%、差+52.5）／P2 平均6.0頭 的中80.0%（無作為54.9%、差+25.1）／P3 平均11.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.0/40（選択性補正込み）・能力順位 13.23/20（5R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.64/40（選択性補正込み）・能力順位 12.95/20（5R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 1R のうち的中赤字 1R／損益分岐の倍率 平均 6.4倍／同じ点数を無作為に選んだ場合の期待PFS 37.6%（同じ5Rの実績 3.1%）／券種別 EXACTA 2点 PFS 0.0%／TRIO 25点 PFS 0.0%（返還 300円・1R、返還後の有効投資 2,200円で PFS 0.0%）／WIDE 8点 PFS 13.8%（返還 100円・1R、返還後の有効投資 700円で PFS 15.7%）／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 0.0% 的中赤字 0/0／SOLID 2R PFS 0.0% 的中赤字 0/0／UNKNOWN 1R PFS 15.7% 的中赤字 1/1／市場ミラーとの差 4R：実績 0.0% − ミラー 0.0% = Δ 0.0pt（95%区間 0.0〜0.0、最高1R除き 0.0pt）／市場ミラー対象外 1/5R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）5R：PARTIAL 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 1R、NO_PRE_RACE_ODDS_TRIO 5R、NO_PRE_RACE_ODDS_WIDE 4R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（5R）／組だけ的中（三連単は外れ）1R・着順まで的中 1R／的中 4R のうち的中赤字 4R／損益分岐の倍率 平均 51.8倍／同じ点数を無作為に選んだ場合の期待PFS 27.4%（同じ5Rの実績 11.8%）／券種別 EXACTA 78点 PFS 40.0%（返還 700円・1R、返還後の有効投資 7,100円で PFS 43.9%）／TRIFECTA 222点 PFS 1.8%（返還 3,400円・1R、返還後の有効投資 18,800円で PFS 2.2%）／荒れ度（発走前・1番人気オッズ）MID 2R PFS 14.2% 的中赤字 1/1／SOLID 2R PFS 15.8% 的中赤字 2/2／UNKNOWN 1R PFS 9.5% 的中赤字 1/1／市場ミラーとの差 4R：実績 12.3% − ミラー 20.0% = Δ -7.7pt（95%区間 -23.1〜0.0、最高1R除き -10.3pt）／市場ミラー対象外 1/5R（2026-12-21:MIZ_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）5R：PARTIAL 5R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 5R）
- PAPER 実着順の組の行き先（B1・証拠のみ、5R×3券種）：購入 0／予算で削除 0／予想で除外 6／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 15}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、5R×3券種）：購入 5／予算で削除 3／予想で除外 2／未生成・券種なし 5／役割馬の行き先 {'PURCHASED': 38, 'BUDGET_COMPRESSED': 17}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 3R、2着が P2 役割 0R）：STATIC 0/2（平均7.5位）／STYLE_COND 0/2（平均7.0位） 救済0・喪失0／MARKET_COND 0/1（平均3.0位） 救済0・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 1R、2着が P2 役割 4R）：STATIC 4/4（平均2.5位）／STYLE_COND 4/4（平均2.5位） 救済0・喪失0／MARKET_COND 3/3（平均2.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 4 | 16,370 | RECURRING |
| P1:ROLE_W_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 5 | 22,370 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
