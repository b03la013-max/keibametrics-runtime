# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 6／PAPER PFS 123.3%／正式推薦 PFS 79.3%
- 第一失敗：{'PREDICTION_ROLE_W': 1, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 3 | 14.1 | 101.3 | {'PREDICTION_ROLE_W': 1, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1} |
| SON | 3 | 221.7 | 35.3 | {'CAPITAL_EFFICIENCY': 1, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 7／正式試行 7・発走前送信 7（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 7／Signed FINAL 7／KRS5000 7／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 123.3%／正式推薦 79.3%／実購入なし
5. Learning：RESULT署名検証 3／学習状態保存 3／前Raceの学習状態を結合した正式Race 7（Production変更なし）
6. 障害・改善：停止 {'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 6 | 33.3% | 66.7% | 33.3% | 0.0% | 0.0% | 16.7% | 66.7% | 1.67 |
| 正式推薦 | 3 | 33.3% | 66.7% | 66.7% | 66.7% | 100.0% | 66.7% | 33.3% | 1.33 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.3%、差+23.0）／P2 平均1.0頭 的中0.0%（無作為10.3%、差-10.3）／P3 平均1.0頭 的中0.0%（無作為10.3%、差-10.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為30.8%、差+35.8）／P2 平均6.0頭 的中66.7%（無作為61.7%、差+5.0）／P3 平均10.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.33/40（選択性補正込み）・能力順位 14.54/20（6R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.65/40（選択性補正込み）・能力順位 13.93/20（3R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（20.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 1R／的中 4R のうち的中赤字 1R／損益分岐の倍率 平均 9.5倍／同じ点数を無作為に選んだ場合の期待PFS 23.2%（同じ6Rの実績 117.2%）／券種別 EXACTA 6点 PFS 76.7%／TRIFECTA 16点 PFS 185.6%／TRIO 30点 PFS 108.0%（返還 300円・1R、返還後の有効投資 2,700円で PFS 120.0%）／WIDE 8点 PFS 45.0%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 101.4% 的中赤字 0/1／SOLID 2R PFS 16.5% 的中赤字 1/1／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 3R：実績 36.3% − ミラー 29.7% = Δ 6.7pt（95%区間 -27.1〜23.8、最高1R除き 8.3pt）／市場ミラー対象外 3/6R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）6R：PARTIAL 5R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 6R、NO_PRE_RACE_ODDS_WIDE 4R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（3R）／組だけ的中（三連単は外れ）0R・着順まで的中 1R／的中 2R のうち的中赤字 1R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 11.7%（同じ3Rの実績 79.3%）／券種別 EXACTA 36点 PFS 73.6%／TRIFECTA 54点 PFS 83.1%／荒れ度（発走前・1番人気オッズ）SOLID 2R PFS 101.3% 的中赤字 0/1／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 2R：実績 101.3% − ミラー 172.0% = Δ -70.7pt（95%区間 -141.3〜0.0、最高1R除き -141.3pt）／市場ミラー対象外 1/3R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）3R：PARTIAL 3R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 3R）
- PAPER 実着順の組の行き先（B1・証拠のみ、6R×3券種）：購入 6／予算で削除 0／予想で除外 4／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 18}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、3R×3券種）：購入 3／予算で削除 1／予想で除外 2／未生成・券種なし 3／役割馬の行き先 {'PURCHASED': 18, 'BUDGET_COMPRESSED': 12}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 4R、2着が P2 役割 0R）：STATIC 0/2（平均2.0位）／STYLE_COND 0/2（平均2.5位） 救済0・喪失0／MARKET_COND 1/1（平均1.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 1R、2着が P2 役割 2R）：STATIC 2/2（平均2.5位）／STYLE_COND 2/2（平均2.0位） 救済0・喪失0／MARKET_COND 1/1（平均4.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 3 | 3,400 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 1 | 1,940 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 0 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 6 | 5,340 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
