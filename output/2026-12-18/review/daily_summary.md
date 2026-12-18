# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 11／PAPER PFS 80.3%／正式推薦 PFS 14.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 6 | 47.8 | 18.8 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 2} |
| SON | 5 | 137.6 | 9.8 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 15／正式試行 15・発走前送信 15（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 15／Signed FINAL 15／KRS5000 15／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 80.3%／正式推薦 14.8%／実購入なし
5. Learning：RESULT署名検証 11／学習状態保存 11／前Raceの学習状態を結合した正式Race 15（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 11 | 45.5% | 63.6% | 45.5% | 36.4% | 18.2% | 18.2% | 54.5% | 2.0 |
| 正式推薦 | 11 | 18.2% | 45.5% | 45.5% | 90.9% | 100.0% | 45.5% | 36.4% | 1.73 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中45.5%（無作為13.2%、差+32.3）／P2 平均1.0頭 的中36.4%（無作為13.2%、差+23.2）／P3 平均1.0頭 的中18.2%（無作為13.2%、差+5.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中45.5%（無作為39.6%、差+5.9）／P2 平均5.91頭 的中90.9%（無作為77.3%、差+13.6）／P3 平均7.91頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.82/40（選択性補正込み）・能力順位 14.18/20（11R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.94/40（選択性補正込み）・能力順位 13.05/20（11R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（12.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 20.7%（同じ11Rの実績 80.3%）／券種別 EXACTA 6点 PFS 66.7%／TRIFECTA 16点 PFS 89.4%／TRIO 55点 PFS 90.0%／WIDE 17点 PFS 45.3%／荒れ度（発走前・1番人気オッズ）OPEN 1R PFS 481.4% 的中赤字 0/1／SOLID 3R PFS 23.3% 的中赤字 2/2／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 4R：実績 137.9% − ミラー 6.1% = Δ 131.8pt（95%区間 -6.1〜366.4、最高1R除き 15.2pt）／市場ミラー対象外 7/11R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）11R：PARTIAL 11R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 11R、NO_PRE_RACE_ODDS_WIDE 9R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（11R）／組だけ的中（三連単は外れ）4R・着順まで的中 4R／的中 5R のうち的中赤字 5R／損益分岐の倍率 平均 58.9倍／同じ点数を無作為に選んだ場合の期待PFS 31.8%（同じ11Rの実績 14.8%）／券種別 EXACTA 162点 PFS 17.9%／TRIFECTA 486点 PFS 13.8%／荒れ度（発走前・1番人気オッズ）OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 3R PFS 38.4% 的中赤字 2/2／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 4R：実績 28.8% − ミラー 11.8% = Δ 17.1pt（95%区間 0.0〜51.2、最高1R除き 0.0pt）／市場ミラー対象外 7/11R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）11R：PARTIAL 11R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 11R、NO_PRE_RACE_ODDS_TRIFECTA 11R）
- PAPER 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 9／予算で削除 0／予想で除外 6／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 33}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、11R×3券種）：購入 9／予算で削除 1／予想で除外 12／未生成・券種なし 11／役割馬の行き先 {'PURCHASED': 78, 'BUDGET_COMPRESSED': 9}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 6R、2着が P2 役割 2R）：STATIC 2/5（平均2.4位）／STYLE_COND 1/5（平均2.6位） 救済0・喪失1／MARKET_COND 1/2（平均3.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 6R、2着が P2 役割 5R）：STATIC 5/5（平均1.6位）／STYLE_COND 5/5（平均1.8位） 救済0・喪失0／MARKET_COND 2/2（平均2.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 34,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 20,400 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 11 | 55,200 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,800 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
