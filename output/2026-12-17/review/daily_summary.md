# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 48.2%／正式推薦 PFS 28.2%
- 第一失敗：{'PREDICTION_ROLE_W': 7, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 7, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KSM | 9 | 19.7 | 31.2 | {'PREDICTION_ROLE_W': 3, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 3} |
| SON | 9 | 79.2 | 29.0 | {'CAPITAL_EFFICIENCY': 4, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 22／正式試行 22・発走前送信 22（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 22／Signed FINAL 22／KRS5000 22／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 48.2%／正式推薦 28.2%／実購入なし
5. Learning：RESULT署名検証 17／学習状態保存 17／前Raceの学習状態を結合した正式Race 22（Production変更なし）
6. 障害・改善：停止 {'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 42.1% | 63.2% | 42.1% | 5.3% | 5.3% | 15.8% | 26.3% | 1.32 |
| 正式推薦 | 16 | 43.8% | 56.2% | 56.2% | 87.5% | 100.0% | 56.2% | 18.8% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.1%（無作為10.5%、差+31.7）／P2 平均1.0頭 的中5.3%（無作為10.5%、差-5.2）／P3 平均1.0頭 的中5.3%（無作為10.5%、差-5.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中56.2%（無作為31.4%、差+24.8）／P2 平均6.0頭 的中87.5%（無作為62.8%、差+24.7）／P3 平均9.81頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.32/40（選択性補正込み）・能力順位 13.53/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.41/40（選択性補正込み）・能力順位 13.32/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,300円（13.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 7R のうち的中赤字 4R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 56.2%（同じ19Rの実績 47.3%）／券種別 EXACTA 16点 PFS 53.8%／TRIFECTA 32点 PFS 92.8%／TRIO 97点 PFS 34.7%（返還 300円・1R、返還後の有効投資 9,400円で PFS 35.9%）／WIDE 26点 PFS 38.1%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 15.8% 的中赤字 0/1／SOLID 10R PFS 15.7% 的中赤字 4/4／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 16R：実績 15.7% − ミラー 47.5% = Δ -31.7pt（95%区間 -97.5〜2.7、最高1R除き -33.5pt）／市場ミラー対象外 3/19R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）19R：PARTIAL 17R・UNKNOWN 2R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 6R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 19R、NO_PRE_RACE_ODDS_WIDE 13R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）0R・着順まで的中 3R／的中 8R のうち的中赤字 7R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 63.5%（同じ16Rの実績 28.2%）／券種別 EXACTA 192点 PFS 38.1%／TRIFECTA 288点 PFS 21.7%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 17.6% 的中赤字 2/2／SOLID 10R PFS 32.9% 的中赤字 4/5／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 15R：実績 27.8% − ミラー 50.9% = Δ -23.1pt（95%区間 -60.2〜9.0、最高1R除き -24.8pt）／市場ミラー対象外 1/16R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）16R：PARTIAL 16R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 16R、NO_PRE_RACE_ODDS_TRIFECTA 16R）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 8／予算で削除 0／予想で除外 21／未生成・券種なし 28／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 11／予算で削除 7／予想で除外 14／未生成・券種なし 16／役割馬の行き先 {'BUDGET_COMPRESSED': 61, 'PURCHASED': 96}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 11R、2着が P2 役割 1R）：STATIC 1/8（平均2.62位）／STYLE_COND 0/8（平均3.12位） 救済0・喪失1／MARKET_COND 5/7（平均2.43位） 救済4・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 7R、2着が P2 役割 9R）：STATIC 9/9（平均2.22位）／STYLE_COND 9/9（平均2.11位） 救済0・喪失0／MARKET_COND 7/8（平均3.12位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 21,400 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 13,520 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 0 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 37,920 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
