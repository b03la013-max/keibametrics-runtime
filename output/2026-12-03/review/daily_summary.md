# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 26／PAPER PFS 123.0%／正式推薦 PFS 64.0%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 8}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 11 | 99.0 | 57.0 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 2} |
| OHI | 4 | 281.7 | 221.7 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 3} |
| SON | 11 | 94.9 | 13.8 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 30／正式試行 30・発走前送信 30（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 123.0%／正式推薦 64.0%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 26 | 42.3% | 65.4% | 42.3% | 26.9% | 11.5% | 11.5% | 38.5% | 1.62 |
| 正式推薦 | 26 | 50.0% | 69.2% | 69.2% | 73.1% | 100.0% | 88.5% | 38.5% | 1.54 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中42.3%（無作為10.4%、差+31.9）／P2 平均1.0頭 的中26.9%（無作為10.4%、差+16.5）／P3 平均1.0頭 的中11.5%（無作為10.4%、差+1.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中69.2%（無作為31.3%、差+37.9）／P2 平均5.96頭 的中73.1%（無作為61.9%、差+11.2）／P3 平均10.0頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.96/40（選択性補正込み）・能力順位 13.9/20（26R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.83/40（選択性補正込み）・能力順位 13.52/20（26R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（5.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）10R・着順まで的中 0R／的中 15R のうち的中赤字 8R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 37.6%（同じ26Rの実績 123.0%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 136点 PFS 154.6%／WIDE 45点 PFS 61.3%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 215.1% 的中赤字 1/4／OPEN 2R PFS 115.0% 的中赤字 0/1／SOLID 13R PFS 81.5% 的中赤字 6/9／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 22R：実績 129.3% − ミラー 65.5% = Δ 63.8pt（95%区間 -41.8〜189.1、最高1R除き 23.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（26R）／組だけ的中（三連単は外れ）5R・着順まで的中 10R／的中 17R のうち的中赤字 12R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 21.1%（同じ26Rの実績 64.0%）／券種別 EXACTA 468点 PFS 48.0%／TRIFECTA 1091点 PFS 70.8%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 112.5% 的中赤字 5/6／OPEN 2R PFS 3.0% 的中赤字 1/1／SOLID 13R PFS 40.4% 的中赤字 6/9／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 22R：実績 65.8% − ミラー 37.5% = Δ 28.4pt（95%区間 -16.4〜101.8、最高1R除き -3.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 12／予算で削除 0／予想で除外 19／未生成・券種なし 47／役割馬の行き先 {'PURCHASED': 78}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 26／予算で削除 7／予想で除外 22／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 198, 'BUDGET_COMPRESSED': 62}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 15R、2着が P2 役割 5R）：STATIC 5/11（平均2.64位）／STYLE_COND 5/11（平均2.64位） 救済0・喪失0／MARKET_COND 4/10（平均1.7位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 8R、2着が P2 役割 12R）：STATIC 14/18（平均3.94位）／STYLE_COND 14/18（平均4.0位） 救済0・喪失0／MARKET_COND 15/15（平均2.53位） 救済3・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 12 | 53,130 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 36,300 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 26 | 107,130 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 2 | 10,510 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
