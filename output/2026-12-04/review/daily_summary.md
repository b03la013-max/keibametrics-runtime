# 地方版 2026-12-04 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 20／PAPER PFS 40.7%／正式推薦 PFS 236.7%
- 第一失敗：{'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 8, 'NONE': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 9 | 61.6 | 134.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 3, 'NONE': 1} |
| OHI | 2 | 0.0 | 93.1 | {'PREDICTION_ROLE_W': 1, 'NONE': 1} |
| SON | 9 | 28.3 | 370.4 | {'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 3, 'NONE': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 26／正式試行 26・発走前送信 26（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 26／Signed FINAL 26／KRS5000 26／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 40.7%／正式推薦 236.7%／実購入なし
5. Learning：RESULT署名検証 20／学習状態保存 20／前Raceの学習状態を結合した正式Race 26（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 20 | 30.0% | 60.0% | 30.0% | 25.0% | 40.0% | 10.0% | 40.0% | 1.85 |
| 正式推薦 | 20 | 25.0% | 60.0% | 60.0% | 85.0% | 100.0% | 75.0% | 50.0% | 1.7 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.0%（無作為10.5%、差+19.5）／P2 平均1.0頭 的中25.0%（無作為10.5%、差+14.5）／P3 平均1.0頭 的中40.0%（無作為10.5%、差+29.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為31.4%、差+28.6）／P2 平均5.95頭 的中85.0%（無作為61.7%、差+23.3）／P3 平均9.9頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 17.2/40（選択性補正込み）・能力順位 14.16/20（20R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.04/40（選択性補正込み）・能力順位 13.61/20（20R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（10.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 0R／的中 10R のうち的中赤字 7R／損益分岐の倍率 平均 8.4倍／同じ点数を無作為に選んだ場合の期待PFS 65.4%（同じ20Rの実績 40.7%）／券種別 EXACTA 13点 PFS 53.1%／TRIFECTA 24点 PFS 0.0%／TRIO 100点 PFS 51.6%／WIDE 29点 PFS 33.8%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 65.8% 的中赤字 1/3／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 11R PFS 30.7% 的中赤字 5/6／UNKNOWN 2R PFS 47.0% 的中赤字 1/1／市場ミラーとの差 18R：実績 39.7% − ミラー 42.2% = Δ -2.6pt（95%区間 -61.6〜49.8、最高1R除き -15.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（20R）／組だけ的中（三連単は外れ）4R・着順まで的中 10R／的中 15R のうち的中赤字 10R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 96.7%（同じ20Rの実績 236.7%）／券種別 EXACTA 360点 PFS 171.1%／TRIFECTA 840点 PFS 264.8%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 59.6% 的中赤字 2/4／OPEN 1R PFS 3093.0% 的中赤字 0/1／SOLID 11R PFS 113.5% 的中赤字 7/9／UNKNOWN 2R PFS 17.5% 的中赤字 1/1／市場ミラーとの差 17R：実績 274.3% − ミラー 39.1% = Δ 235.2pt（95%区間 -1.0〜642.4、最高1R除き 56.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 10／予算で削除 0／予想で除外 18／未生成・券種なし 32／役割馬の行き先 {'PURCHASED': 60}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 23／予算で削除 4／予想で除外 13／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 149, 'BUDGET_COMPRESSED': 49}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 14R、2着が P2 役割 2R）：STATIC 2/6（平均2.33位）／STYLE_COND 3/6（平均2.17位） 救済1・喪失0／MARKET_COND 1/5（平均3.6位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 8R、2着が P2 役割 12R）：STATIC 12/12（平均2.5位）／STYLE_COND 12/12（平均2.5位） 救済0・喪失0／MARKET_COND 9/11（平均3.36位） 救済0・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 10 | 42,300 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 39,620 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 20 | 72,300 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 4,210 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
