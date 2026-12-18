# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 14／PAPER PFS 60.9%／正式推薦 PFS 12.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 8}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 7 | 37.8 | 18.5 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 2} |
| SON | 7 | 97.5 | 6.9 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 18／正式試行 18・発走前送信 18（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 60.9%／正式推薦 12.8%／実購入なし
5. Learning：RESULT署名検証 14／学習状態保存 14／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 14 | 50.0% | 71.4% | 50.0% | 28.6% | 35.7% | 21.4% | 42.9% | 2.0 |
| 正式推薦 | 14 | 21.4% | 42.9% | 42.9% | 85.7% | 100.0% | 42.9% | 35.7% | 1.64 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為12.7%、差+37.3）／P2 平均1.0頭 的中28.6%（無作為12.7%、差+15.8）／P3 平均1.0頭 的中35.7%（無作為12.7%、差+23.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中42.9%（無作為38.2%、差+4.6）／P2 平均5.93頭 的中85.7%（無作為75.0%、差+10.7）／P3 平均8.21頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 20.0/40（選択性補正込み）・能力順位 14.21/20（14R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.17/40（選択性補正込み）・能力順位 13.1/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（14.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 29.0%（同じ14Rの実績 60.9%）／券種別 EXACTA 9点 PFS 44.4%／TRIFECTA 24点 PFS 59.6%／TRIO 70点 PFS 70.7%／WIDE 21点 PFS 36.7%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 481.4% 的中赤字 0/1／SOLID 4R PFS 13.2% 的中赤字 2/2／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 7R：実績 66.6% − ミラー 44.0% = Δ 22.6pt（95%区間 -71.3〜193.3、最高1R除き -40.4pt）／市場ミラー対象外 7/14R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）14R：PARTIAL 14R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 3R、NO_PRE_RACE_ODDS_TRIO 14R、NO_PRE_RACE_ODDS_WIDE 11R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）5R・着順まで的中 5R／的中 6R のうち的中赤字 6R／損益分岐の倍率 平均 59.1倍／同じ点数を無作為に選んだ場合の期待PFS 45.6%（同じ14Rの実績 12.8%）／券種別 EXACTA 207点 PFS 15.2%／TRIFECTA 621点 PFS 12.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 4R PFS 32.9% 的中赤字 3/3／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 7R：実績 18.8% − ミラー 17.0% = Δ 1.8pt（95%区間 -24.0〜29.3、最高1R除き -9.3pt）／市場ミラー対象外 7/14R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）14R：PARTIAL 14R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 14R、NO_PRE_RACE_ODDS_TRIFECTA 14R）
- PAPER 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 9／予算で削除 0／予想で除外 11／未生成・券種なし 22／役割馬の行き先 {'PURCHASED': 42}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 11／予算で削除 1／予想で除外 16／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 101, 'BUDGET_COMPRESSED': 14}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 7R、2着が P2 役割 2R）：STATIC 2/7（平均2.86位）／STYLE_COND 1/7（平均3.14位） 救済0・喪失1／MARKET_COND 1/4（平均2.5位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 8R、2着が P2 役割 6R）：STATIC 6/6（平均1.83位）／STYLE_COND 6/6（平均2.17位） 救済0・喪失0／MARKET_COND 3/3（平均2.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 8 | 46,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 25,430 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 14 | 72,230 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,800 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
