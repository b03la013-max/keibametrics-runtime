# 地方版 2026-12-18 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 33／PAPER PFS 69.4%／正式推薦 PFS 39.5%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'CAPITAL_EFFICIENCY': 13, 'PREDICTION_ROLE_P2': 2, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 9 | 96.7 | 11.2 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| KSM | 12 | 62.2 | 64.2 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 4, 'NONE': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 56.6 | 36.0 | {'PREDICTION_ROLE_W': 7, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 34／正式試行 34・発走前送信 34（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 34／Signed FINAL 34／KRS5000 34／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 69.4%／正式推薦 39.5%／実購入なし
5. Learning：RESULT署名検証 33／学習状態保存 33／前Raceの学習状態を結合した正式Race 34（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '1000R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 33 | 33.3% | 60.6% | 33.3% | 21.2% | 18.2% | 15.2% | 30.3% | 1.67 |
| 正式推薦 | 33 | 27.3% | 51.5% | 51.5% | 78.8% | 100.0% | 51.5% | 33.3% | 1.64 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為11.3%、差+22.0）／P2 平均1.0頭 的中21.2%（無作為11.3%、差+9.9）／P3 平均1.0頭 的中18.2%（無作為11.3%、差+6.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中51.5%（無作為34.0%、差+17.5）／P2 平均5.97頭 的中78.8%（無作為67.4%、差+11.4）／P3 平均9.24頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.03/40（選択性補正込み）・能力順位 13.76/20（33R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.22/40（選択性補正込み）・能力順位 13.31/20（33R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,600円（12.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 2R／的中 14R のうち的中赤字 8R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 38.0%（同じ33Rの実績 69.4%）／券種別 EXACTA 20点 PFS 46.5%／TRIFECTA 48点 PFS 29.8%／TRIO 169点 PFS 96.6%／WIDE 51点 PFS 26.7%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 72.7% 的中赤字 0/2／OPEN 4R PFS 172.3% 的中赤字 0/2／SOLID 12R PFS 49.0% 的中赤字 4/5／UNKNOWN 7R PFS 55.9% 的中赤字 4/5／市場ミラーとの差 26R：実績 73.4% − ミラー 80.5% = Δ -7.2pt（95%区間 -59.1〜59.1、最高1R除き -7.4pt）／市場ミラー対象外 7/33R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）33R：PARTIAL 32R・UNKNOWN 1R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 7R、NO_PRE_RACE_ODDS_TRIFECTA 6R、NO_PRE_RACE_ODDS_TRIO 33R、NO_PRE_RACE_ODDS_WIDE 26R）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（33R）／組だけ的中（三連単は外れ）10R・着順まで的中 11R／的中 15R のうち的中赤字 13R／損益分岐の倍率 平均 59.6倍／同じ点数を無作為に選んだ場合の期待PFS 41.4%（同じ33Rの実績 39.5%）／券種別 EXACTA 492点 PFS 40.0%／TRIFECTA 1476点 PFS 39.3%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 29.6% 的中赤字 2/3／OPEN 4R PFS 0.0% 的中赤字 0/0／SOLID 12R PFS 79.5% 的中赤字 8/9／UNKNOWN 7R PFS 6.6% 的中赤字 3/3／市場ミラーとの差 26R：実績 48.1% − ミラー 110.4% = Δ -62.2pt（95%区間 -162.8〜-3.1、最高1R除き -64.7pt）／市場ミラー対象外 7/33R（2026-12-18:KSM_01 NO_PREPOST_POPULARITY、2026-12-18:KSM_02 NO_PREPOST_POPULARITY、2026-12-18:KSM_03 NO_PREPOST_POPULARITY、2026-12-18:KSM_04 NO_PREPOST_POPULARITY、2026-12-18:SON_01 NO_PREPOST_POPULARITY、2026-12-18:SON_02 NO_PREPOST_POPULARITY、2026-12-18:SON_03 NO_PREPOST_POPULARITY）／Recoverability Q（n52、上位4頭の着順24決着・発走前オッズ）33R：PARTIAL 33R（UNKNOWN の理由：NO_PRE_RACE_ODDS_EXACTA 33R、NO_PRE_RACE_ODDS_TRIFECTA 33R）
- PAPER 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 14／予算で削除 0／予想で除外 32／未生成・券種なし 53／役割馬の行き先 {'PURCHASED': 99}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、33R×3券種）：購入 26／予算で削除 4／予想で除外 36／未生成・券種なし 33／役割馬の行き先 {'PURCHASED': 246, 'BUDGET_COMPRESSED': 59}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 22R、2着が P2 役割 2R）：STATIC 2/11（平均3.09位）／STYLE_COND 1/11（平均3.36位） 救済0・喪失1／MARKET_COND 2/8（平均2.62位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 16R、2着が P2 役割 15R）：STATIC 16/17（平均2.94位）／STYLE_COND 16/17（平均3.12位） 救済0・喪失0／MARKET_COND 13/14（平均2.71位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 94,800 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 13 | 51,710 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 33 | 158,510 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 15,800 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
