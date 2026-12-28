# 地方版 2026-12-28 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 7／PAPER PFS 20.7%／正式推薦 PFS 55.9%
- 第一失敗：{'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2, 'NONE': 1}
- 役割では漏れたが券は当たった（第一失敗は役割で数える）：0R

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 7 | 20.7 | 55.9 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 22R／PAPER発走前送信 9／正式試行 9・発走前送信 9（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 9／Signed FINAL 9／KRS5000 9／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 20.7%／正式推薦 55.9%／実購入なし
5. Learning：RESULT署名検証 8／学習状態保存 8／前Raceの学習状態を結合した正式Race 9（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 7 | 42.9% | 57.1% | 42.9% | 28.6% | 28.6% | 28.6% | 14.3% | 1.57 |
| 正式推薦 | 7 | 42.9% | 42.9% | 42.9% | 85.7% | 100.0% | 42.9% | 42.9% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.9%（無作為12.6%、差+30.3）／P2 平均1.0頭 的中28.6%（無作為12.6%、差+16.0）／P3 平均1.0頭 的中28.6%（無作為12.6%、差+16.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中42.9%（無作為37.7%、差+5.2）／P2 平均6.0頭 的中85.7%（無作為75.3%、差+10.4）／P3 平均8.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.43/40（選択性補正込み）・能力順位 13.37/20（7R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.13/40（選択性補正込み）・能力順位 12.88/20（7R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（17.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）1R・着順まで的中 0R／的中 3R のうち的中赤字 2R／損益分岐の倍率 平均 9.7倍／同じ点数を無作為に選んだ場合の期待PFS 41.1%（同じ7Rの実績 20.7%）／券種別 EXACTA 8点 PFS 61.2%／TRIFECTA 16点 PFS 0.0%／TRIO 35点 PFS 7.1%／WIDE 8点 PFS 58.8%／WIN 1点 PFS 200.0%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 117.5% 的中赤字 0/1／SOLID 5R PFS 8.9% 的中赤字 2/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 6R：実績 23.1% − ミラー 55.2% = Δ -32.1pt（95%区間 -78.6〜-5.8、最高1R除き -37.0pt）／市場ミラー対象外 1/7R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 3R、NO_PRE_RACE_ODDS_TRIFECTA 1R、NO_PRE_RACE_ODDS_TRIO 6R、NO_PRE_RACE_ODDS_WIDE 4R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（7R）／組だけ的中（三連単は外れ）0R・着順まで的中 3R／的中 3R のうち的中赤字 2R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 32.3%（同じ7Rの実績 55.9%）／券種別 EXACTA 105点 PFS 42.8%／TRIFECTA 315点 PFS 60.3%／荒れ度（発走前・1番人気オッズ）MID 1R PFS 24.3% 的中赤字 1/1／SOLID 5R PFS 73.4% 的中赤字 1/2／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 6R：実績 65.2% − ミラー 19.9% = Δ 45.3pt（95%区間 -27.0〜162.8、最高1R除き -10.8pt）／市場ミラー対象外 1/7R（2026-12-28:KSM_01 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）7R：PARTIAL 7R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 6R）
- PAPER 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 2／予算で削除 0／予想で除外 10／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 21}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、7R×3券種）：購入 6／予算で削除 0／予想で除外 8／未生成・券種なし 7／役割馬の行き先 {'PURCHASED': 53, 'BUDGET_COMPRESSED': 3}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 4R、2着が P2 役割 2R）：STATIC 2/3（平均2.67位）／STYLE_COND 2/3（平均3.0位） 救済0・喪失0／MARKET_COND 1/3（平均3.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 3R／W外 4R、2着が P2 役割 3R）：STATIC 3/3（平均2.67位）／STYLE_COND 3/3（平均3.0位） 救済0・喪失0／MARKET_COND 3/3（平均3.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 24,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 2 | 8,060 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 7 | 32,060 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
