# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 10／PAPER PFS 85.1%／正式推薦 PFS 16.3%
- 第一失敗：{'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 5 | 51.3 | 22.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 1} |
| SON | 5 | 137.6 | 9.8 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 14／正式試行 14・発走前送信 14（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 14／Signed FINAL 14／KRS5000 14／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 85.1%／正式推薦 16.3%／実購入なし
5. Learning：RESULT署名検証 10／学習状態保存 10／前Raceの学習状態を結合した正式Race 14（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 10 | 40.0% | 60.0% | 40.0% | 40.0% | 20.0% | 20.0% | 60.0% | 2.0 |
| 正式推薦 | 10 | 20.0% | 50.0% | 50.0% | 90.0% | 100.0% | 50.0% | 40.0% | 1.7 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為13.1%、差+26.9）／P2 平均1.0頭 的中40.0%（無作為13.1%、差+26.9）／P3 平均1.0頭 的中20.0%（無作為13.1%、差+6.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為39.2%、差+10.8）／P2 平均5.9頭 的中90.0%（無作為76.5%、差+13.5）／P3 平均8.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.5/40（選択性補正込み）・能力順位 14.08/20（10R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.3/40（選択性補正込み）・能力順位 13.0/20（10R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（13.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 18.1%（同じ10Rの実績 85.1%）／券種別 EXACTA 6点 PFS 66.7%／TRIFECTA 16点 PFS 89.4%／TRIO 50点 PFS 99.0%／WIDE 15点 PFS 41.3%／荒れ度（発走前・1番人気オッズ）OPEN 1R PFS 481.4% 的中赤字 0/1／SOLID 2R PFS 24.3% 的中赤字 1/1／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 3R：実績 176.7% − ミラー 8.1% = Δ 168.6pt（95%区間 -24.3〜481.4、最高1R除き 12.1pt）／市場ミラー対象外 7/10R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）10R：PARTIAL 10R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 2R、NO_PRE_RACE_ODDS_TRIFECTA 2R、NO_PRE_RACE_ODDS_TRIO 10R、NO_PRE_RACE_ODDS_WIDE 8R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（10R）／組だけ的中（三連単は外れ）3R・着順まで的中 4R／的中 5R のうち的中赤字 5R／損益分岐の倍率 平均 58.8倍／同じ点数を無作為に選んだ場合の期待PFS 25.8%（同じ10Rの実績 16.3%）／券種別 EXACTA 147点 PFS 19.7%／TRIFECTA 441点 PFS 15.2%／荒れ度（発走前・1番人気オッズ）OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 2R PFS 57.7% 的中赤字 2/2／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 3R：実績 38.4% − ミラー 15.7% = Δ 22.8pt（95%区間 0.0〜68.3、最高1R除き 0.0pt）／市場ミラー対象外 7/10R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）10R：PARTIAL 10R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 10R、NO_PRE_RACE_ODDS_TRIFECTA 10R）
- PAPER 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 9／予算で削除 0／予想で除外 5／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 30}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 9／予算で削除 1／予想で除外 10／未生成・券種なし 10／役割馬の行き先 {'PURCHASED': 71, 'BUDGET_COMPRESSED': 9}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 6R、2着が P2 役割 2R）：STATIC 2/4（平均2.0位）／STYLE_COND 1/4（平均2.0位） 救済0・喪失1／MARKET_COND 1/1（平均1.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 5R、2着が P2 役割 5R）：STATIC 5/5（平均1.6位）／STYLE_COND 5/5（平均1.8位） 救済0・喪失0／MARKET_COND 2/2（平均2.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 5 | 28,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 5 | 20,400 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 10 | 49,200 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,800 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
