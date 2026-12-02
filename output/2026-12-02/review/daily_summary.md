# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 35／PAPER PFS 67.8%／正式推薦 PFS 37.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 14, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 13, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 35.0 | 37.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4} |
| OHI | 11 | 78.8 | 40.8 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 2, 'NONE': 1} |
| SON | 12 | 87.8 | 35.3 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 67.8%／正式推薦 37.6%／実購入なし
5. Learning：RESULT署名検証 35／学習状態保存 35／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 35 | 28.6% | 74.3% | 28.6% | 11.4% | 5.7% | 5.7% | 28.6% | 1.66 |
| 正式推薦 | 35 | 42.9% | 62.9% | 62.9% | 77.1% | 100.0% | 82.9% | 25.7% | 1.6 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.6%（無作為9.7%、差+18.9）／P2 平均1.0頭 的中11.4%（無作為9.7%、差+1.7）／P3 平均1.0頭 的中5.7%（無作為9.7%、差-4.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.9%（無作為29.1%、差+33.8）／P2 平均6.0頭 的中77.1%（無作為58.2%、差+19.0）／P3 平均10.66頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.83/40（選択性補正込み）・能力順位 14.31/20（35R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.68/40（選択性補正込み）・能力順位 14.03/20（35R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（6.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 15R のうち的中赤字 8R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 46.4%（同じ35Rの実績 67.8%）／券種別 EXACTA 13点 PFS 34.6%／TRIFECTA 24点 PFS 83.3%／TRIO 183点 PFS 76.6%／WIDE 60点 PFS 44.3%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 87.0% 的中赤字 2/6／SOLID 16R PFS 53.9% 的中赤字 4/7／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 32R：実績 71.6% − ミラー 34.3% = Δ 37.3pt（95%区間 -15.3〜90.4、最高1R除き 22.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（35R）／組だけ的中（三連単は外れ）12R・着順まで的中 9R／的中 23R のうち的中赤字 20R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 46.3%（同じ35Rの実績 37.6%）／券種別 EXACTA 663点 PFS 65.8%／TRIFECTA 1437点 PFS 24.6%／荒れ度（発走前・1番人気オッズ）MID 17R PFS 56.4% 的中赤字 11/14／SOLID 16R PFS 17.8% 的中赤字 8/8／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 32R：実績 38.8% − ミラー 23.3% = Δ 15.5pt（95%区間 -3.1〜37.0、最高1R除き 9.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 12／予算で削除 0／予想で除外 31／未生成・券種なし 62／役割馬の行き先 {'PURCHASED': 105}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、35R×3券種）：購入 31／予算で削除 12／予想で除外 28／未生成・券種なし 34／役割馬の行き先 {'PURCHASED': 272, 'BUDGET_COMPRESSED': 101}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 25R、2着が P2 役割 2R）：STATIC 2/10（平均3.4位）／STYLE_COND 4/10（平均3.2位） 救済2・喪失0／MARKET_COND 3/10（平均3.5位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 13R、2着が P2 役割 16R）：STATIC 19/22（平均3.95位）／STYLE_COND 20/22（平均3.77位） 救済1・喪失0／MARKET_COND 16/20（平均3.6位） 救済1・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 20 | 71,650 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 51,510 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 35 | 143,650 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
