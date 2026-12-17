# 地方版 2026-12-17 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 11／PAPER PFS 70.5%／正式推薦 PFS 46.8%
- 第一失敗：{'PREDICTION_ROLE_W': 2, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 2, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 4, 'W_WIDTH_OR_ROLE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 5 | 14.9 | 56.9 | {'PREDICTION_ROLE_W': 1, 'WINNER_DISCOVERED_LOW': 1, 'NONE': 1, 'TICKET_SELECTION': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 6 | 107.3 | 36.8 | {'CAPITAL_EFFICIENCY': 3, 'W_WIDTH_OR_ROLE': 1, 'NONE': 1, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 35R／PAPER発走前送信 11／正式試行 11・発走前送信 11（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 11／Signed FINAL 11／KRS5000 11／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 70.5%／正式推薦 46.8%／実購入なし
5. Learning：RESULT署名検証 8／学習状態保存 8／前Raceの学習状態を結合した正式Race 11（Production変更なし）
6. 障害・改善：停止 {'KSM_02': 'DELIVERY_SUBMITTED', 'SON_02': 'DELIVERY_SUBMITTED', 'SON_03': 'DELIVERY_SUBMITTED'}／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 11 | 45.5% | 81.8% | 45.5% | 9.1% | 9.1% | 18.2% | 45.5% | 1.55 |
| 正式推薦 | 8 | 50.0% | 75.0% | 75.0% | 87.5% | 100.0% | 75.0% | 25.0% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中45.5%（無作為10.2%、差+35.3）／P2 平均1.0頭 的中9.1%（無作為10.2%、差-1.1）／P3 平均1.0頭 的中9.1%（無作為10.2%、差-1.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中75.0%（無作為30.4%、差+44.6）／P2 平均6.0頭 的中87.5%（無作為60.8%、差+26.7）／P3 平均10.12頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.27/40（選択性補正込み）・能力順位 14.19/20（11R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.04/40（選択性補正込み）・能力順位 14.63/20（8R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,700円（16.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 1R／的中 5R のうち的中赤字 2R／損益分岐の倍率 平均 9.4倍／同じ点数を無作為に選んだ場合の期待PFS 29.9%（同じ11Rの実績 68.5%）／券種別 EXACTA 9点 PFS 51.1%／TRIFECTA 24点 PFS 123.8%／TRIO 57点 PFS 59.1%（返還 300円・1R、返還後の有効投資 5,400円で PFS 62.4%）／WIDE 16点 PFS 28.8%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 23.7% 的中赤字 0/1／SOLID 4R PFS 13.3% 的中赤字 2/2／UNKNOWN 3R PFS 220.0% 的中赤字 0/2／市場ミラーとの差 8R：実績 17.4% − ミラー 17.4% = Δ 0.0pt（95%区間 -13.1〜11.2、最高1R除き -0.1pt）／市場ミラー対象外 3/11R（2026-12-17:KSM_02 NO_PREPOST_POPULARITY、2026-12-17:SON_01 NO_PREPOST_POPULARITY、2026-12-17:SON_02 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）11R：PARTIAL 10R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 3R、NO_PRE_RACE_ODDS_TRIO 11R、NO_PRE_RACE_ODDS_WIDE 8R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（8R）／組だけ的中（三連単は外れ）0R・着順まで的中 2R／的中 5R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 32.9%（同じ8Rの実績 46.8%）／券種別 EXACTA 96点 PFS 65.1%／TRIFECTA 144点 PFS 34.7%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 10.8% 的中赤字 1/1／SOLID 4R PFS 76.8% 的中赤字 2/3／UNKNOWN 1R PFS 35.3% 的中赤字 1/1／市場ミラーとの差 7R：実績 48.5% − ミラー 52.7% = Δ -4.2pt（95%区間 -56.0〜34.0、最高1R除き -4.9pt）／市場ミラー対象外 1/8R（2026-12-17:SON_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）8R：PARTIAL 8R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 8R、NO_PRE_RACE_ODDS_TRIFECTA 8R）
- PAPER 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 7／予算で削除 0／予想で除外 10／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 33}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 7／予算で削除 5／予想で除外 4／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 48, 'BUDGET_COMPRESSED': 33}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 6R、2着が P2 役割 1R）：STATIC 1/5（平均2.6位）／STYLE_COND 0/5（平均3.4位） 救済0・喪失1／MARKET_COND 3/4（平均3.0位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 2R、2着が P2 役割 6R）：STATIC 6/6（平均2.5位）／STYLE_COND 6/6（平均2.33位） 救済0・喪失0／MARKET_COND 4/5（平均4.0位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 4 | 6,840 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 6,400 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:ROLE_P2_MISS | P1 | 1 | 0 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 11 | 16,240 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
