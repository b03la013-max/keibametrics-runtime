# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 54.7%／正式推薦 PFS 12.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_W': 9}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 8 | 34.6 | 18.2 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 2} |
| SON | 8 | 85.1 | 6.0 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 21／正式試行 21・発走前送信 21（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 21／Signed FINAL 21／KRS5000 21／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 54.7%／正式推薦 12.2%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 21（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 50.0% | 68.8% | 50.0% | 25.0% | 31.2% | 18.8% | 37.5% | 1.88 |
| 正式推薦 | 16 | 25.0% | 43.8% | 43.8% | 81.2% | 100.0% | 43.8% | 37.5% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為12.7%、差+37.3）／P2 平均1.0頭 的中25.0%（無作為12.7%、差+12.3）／P3 平均1.0頭 的中31.2%（無作為12.7%、差+18.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中43.8%（無作為38.2%、差+5.5）／P2 平均5.94頭 的中81.2%（無作為75.2%、差+6.1）／P3 平均8.19頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.88/40（選択性補正込み）・能力順位 13.66/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 10.84/40（選択性補正込み）・能力順位 12.66/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（13.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 2R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 28.3%（同じ16Rの実績 54.7%）／券種別 EXACTA 9点 PFS 44.4%／TRIFECTA 24点 PFS 59.6%／TRIO 80点 PFS 61.9%／WIDE 25点 PFS 30.8%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 481.4% 的中赤字 0/1／SOLID 5R PFS 11.1% 的中赤字 2/2／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 9R：実績 53.6% − ミラー 67.6% = Δ -14.0pt（95%区間 -106.2〜122.9、最高1R除き -67.4pt）／市場ミラー対象外 7/16R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）16R：PARTIAL 16R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 3R、NO_PRE_RACE_ODDS_TRIO 16R、NO_PRE_RACE_ODDS_WIDE 13R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）5R・着順まで的中 6R／的中 7R のうち的中赤字 7R／損益分岐の倍率 平均 59.2倍／同じ点数を無作為に選んだ場合の期待PFS 40.5%（同じ16Rの実績 12.2%）／券種別 EXACTA 237点 PFS 14.5%／TRIFECTA 711点 PFS 11.4%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 0.0% 的中赤字 0/0／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 5R PFS 29.6% 的中赤字 4/4／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 9R：実績 16.5% − ミラー 22.0% = Δ -5.6pt（95%区間 -27.1〜16.6、最高1R除き -14.8pt）／市場ミラー対象外 7/16R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）16R：PARTIAL 16R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 16R、NO_PRE_RACE_ODDS_TRIFECTA 16R）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 9／予算で削除 0／予想で除外 13／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 13／予算で削除 1／予想で除外 18／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 115, 'BUDGET_COMPRESSED': 16}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 8R、2着が P2 役割 2R）：STATIC 2/8（平均3.0位）／STYLE_COND 1/8（平均3.25位） 救済0・喪失1／MARKET_COND 2/5（平均2.2位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 9R、2着が P2 役割 7R）：STATIC 7/7（平均2.29位）／STYLE_COND 7/7（平均2.57位） 救済0・喪失0／MARKET_COND 4/4（平均1.75位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 52,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 30,430 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 83,230 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,800 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
