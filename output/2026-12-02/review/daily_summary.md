# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 23／PAPER PFS 74.9%／正式推薦 PFS 37.3%
- 第一失敗：{'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 8, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 10 | 42.6 | 36.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3} |
| OHI | 3 | 79.4 | 47.9 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |
| SON | 10 | 103.4 | 34.6 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 74.9%／正式推薦 37.3%／実購入なし
5. Learning：RESULT署名検証 23／学習状態保存 23／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 23 | 26.1% | 69.6% | 26.1% | 17.4% | 4.3% | 4.3% | 30.4% | 1.65 |
| 正式推薦 | 23 | 47.8% | 65.2% | 65.2% | 78.3% | 100.0% | 87.0% | 26.1% | 1.61 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.1%（無作為10.2%、差+15.9）／P2 平均1.0頭 的中17.4%（無作為10.2%、差+7.2）／P3 平均1.0頭 的中4.3%（無作為10.2%、差-5.9）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中65.2%（無作為30.6%、差+34.6）／P2 平均6.0頭 的中78.3%（無作為61.2%、差+17.0）／P3 平均10.04頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.09/40（選択性補正込み）・能力順位 14.11/20（23R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.18/40（選択性補正込み）・能力順位 13.65/20（23R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（6.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 1R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 43.9%（同じ23Rの実績 74.9%）／券種別 EXACTA 8点 PFS 56.2%／TRIFECTA 16点 PFS 125.0%／TRIO 119点 PFS 76.7%／WIDE 40点 PFS 55.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 96.7% 的中赤字 1/3／SOLID 13R PFS 68.5% 的中赤字 4/7／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 20R：実績 81.8% − ミラー 23.6% = Δ 58.3pt（95%区間 -3.9〜120.2、最高1R除き 35.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（23R）／組だけ的中（三連単は外れ）7R・着順まで的中 6R／的中 16R のうち的中赤字 14R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 31.1%（同じ23Rの実績 37.3%）／券種別 EXACTA 438点 PFS 64.7%／TRIFECTA 942点 PFS 24.5%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 62.3% 的中赤字 5/7／SOLID 13R PFS 21.9% 的中赤字 8/8／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 20R：実績 39.1% − ミラー 29.6% = Δ 9.5pt（95%区間 -13.3〜34.4、最高1R除き -0.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 9／予算で削除 0／予想で除外 19／未生成・券種なし 41／役割馬の行き先 {'PURCHASED': 69}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、23R×3券種）：購入 21／予算で削除 8／予想で除外 17／未生成・券種なし 23／役割馬の行き先 {'PURCHASED': 178, 'BUDGET_COMPRESSED': 53}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 17R、2着が P2 役割 2R）：STATIC 2/6（平均2.83位）／STYLE_COND 3/6（平均2.67位） 救済1・喪失0／MARKET_COND 1/6（平均3.83位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 8R、2着が P2 役割 11R）：STATIC 13/15（平均3.73位）／STYLE_COND 14/15（平均3.67位） 救済1・喪失0／MARKET_COND 11/13（平均3.77位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 14 | 50,800 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 28,250 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 23 | 92,800 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
