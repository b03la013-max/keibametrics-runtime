# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 51.8%／正式推薦 PFS 30.5%
- 第一失敗：{'PREDICTION_ROLE_W': 5, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 6, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 8 | 14.2 | 35.6 | {'PREDICTION_ROLE_W': 2, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 3} |
| SON | 8 | 86.4 | 24.5 | {'CAPITAL_EFFICIENCY': 3, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 19／正式試行 19・発走前送信 19（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 19／Signed FINAL 19／KRS5000 19／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 51.8%／正式推薦 30.5%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 19（Production変更なし）
6. 障害・改善：停止 {'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 43.8% | 68.8% | 43.8% | 6.2% | 6.2% | 18.8% | 31.2% | 1.38 |
| 正式推薦 | 13 | 46.2% | 61.5% | 61.5% | 92.3% | 100.0% | 61.5% | 15.4% | 1.54 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中43.8%（無作為10.7%、差+33.1）／P2 平均1.0頭 的中6.2%（無作為10.7%、差-4.4）／P3 平均1.0頭 的中6.2%（無作為10.7%、差-4.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.5%（無作為32.2%、差+29.3）／P2 平均6.0頭 的中92.3%（無作為64.5%、差+27.8）／P3 平均9.54頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.94/40（選択性補正込み）・能力順位 13.82/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.3/40（選択性補正込み）・能力順位 13.9/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,300円（15.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 6R のうち的中赤字 3R／損益分岐の倍率 平均 9.2倍／同じ点数を無作為に選んだ場合の期待PFS 29.0%（同じ16Rの実績 50.7%）／券種別 EXACTA 14点 PFS 61.4%／TRIFECTA 32点 PFS 92.8%／TRIO 82点 PFS 41.1%（返還 300円・1R、返還後の有効投資 7,900円で PFS 42.7%）／WIDE 22点 PFS 20.9%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 23.7% 的中赤字 0/1／SOLID 9R PFS 11.1% 的中赤字 3/3／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 13R：実績 14.2% − ミラー 47.5% = Δ -33.3pt（95%区間 -116.5〜4.5、最高1R除き -35.4pt）／市場ミラー対象外 3/16R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）16R：PARTIAL 15R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 5R、NO_PRE_RACE_ODDS_TRIFECTA 4R、NO_PRE_RACE_ODDS_TRIO 16R、NO_PRE_RACE_ODDS_WIDE 11R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）0R・着順まで的中 2R／的中 7R のうち的中赤字 6R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 26.5%（同じ13Rの実績 30.5%）／券種別 EXACTA 156点 PFS 44.2%／TRIFECTA 234点 PFS 21.3%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 10.8% 的中赤字 1/1／SOLID 9R PFS 36.5% 的中赤字 4/5／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 12R：実績 30.1% − ミラー 59.0% = Δ -28.9pt（95%区間 -75.6〜11.5、最高1R除き -31.5pt）／市場ミラー対象外 1/13R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）13R：PARTIAL 13R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 13R、NO_PRE_RACE_ODDS_TRIFECTA 13R）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 8／予算で削除 0／予想で除外 17／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 9／予算で削除 7／予想で除外 10／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 78, 'BUDGET_COMPRESSED': 46}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 9R、2着が P2 役割 1R）：STATIC 1/7（平均2.71位）／STYLE_COND 0/7（平均3.29位） 救済0・喪失1／MARKET_COND 4/6（平均2.67位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 5R、2着が P2 役割 8R）：STATIC 8/8（平均2.38位）／STYLE_COND 8/8（平均2.25位） 救済0・喪失0／MARKET_COND 6/7（平均3.43位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 15,400 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 12,190 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 0 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 30,590 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
