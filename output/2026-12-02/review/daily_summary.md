# 地方版 2026-12-02 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 36／PAPER PFS 67.1%／正式推薦 PFS 38.7%
- 第一失敗：{'CAPITAL_EFFICIENCY': 15, 'PREDICTION_ROLE_P2': 6, 'PREDICTION_ROLE_W': 13, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 35.0 | 37.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4} |
| OHI | 12 | 76.1 | 43.8 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2, 'NONE': 1} |
| SON | 12 | 87.8 | 35.3 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 5, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 36／正式試行 36・発走前送信 36（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 36／Signed FINAL 36／KRS5000 36／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 67.1%／正式推薦 38.7%／実購入なし
5. Learning：RESULT署名検証 36／学習状態保存 36／前Raceの学習状態を結合した正式Race 36（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 36 | 30.6% | 75.0% | 30.6% | 13.9% | 5.6% | 5.6% | 27.8% | 1.67 |
| 正式推薦 | 36 | 44.4% | 63.9% | 63.9% | 77.8% | 100.0% | 83.3% | 27.8% | 1.61 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.6%（無作為9.7%、差+20.9）／P2 平均1.0頭 的中13.9%（無作為9.7%、差+4.2）／P3 平均1.0頭 的中5.6%（無作為9.7%、差-4.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.9%（無作為29.0%、差+34.9）／P2 平均6.0頭 的中77.8%（無作為57.9%、差+19.8）／P3 平均10.69頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.28/40（選択性補正込み）・能力順位 14.34/20（36R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.9/40（選択性補正込み）・能力順位 14.1/20（36R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（6.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 16R のうち的中赤字 9R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 45.4%（同じ36Rの実績 67.1%）／券種別 EXACTA 13点 PFS 34.6%／TRIFECTA 24点 PFS 83.3%／TRIO 188点 PFS 74.5%／WIDE 62点 PFS 47.3%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 84.5% 的中赤字 3/7／SOLID 16R PFS 53.9% 的中赤字 4/7／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 33R：実績 70.7% − ミラー 35.8% = Δ 34.9pt（95%区間 -12.5〜90.0、最高1R除き 20.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（36R）／組だけ的中（三連単は外れ）12R・着順まで的中 10R／的中 24R のうち的中赤字 21R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 45.2%（同じ36Rの実績 38.7%）／券種別 EXACTA 681点 PFS 65.9%／TRIFECTA 1479点 PFS 26.2%／荒れ度（発走前・1番人気オッズ）MID 18R PFS 57.5% 的中赤字 12/15／SOLID 16R PFS 17.8% 的中赤字 8/8／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 33R：実績 40.0% − ミラー 24.9% = Δ 15.1pt（95%区間 -3.2〜36.6、最高1R除き 9.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 12／予算で削除 0／予想で除外 32／未生成・券種なし 64／役割馬の行き先 {'PURCHASED': 108}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 33／予算で削除 12／予想で除外 28／未生成・券種なし 35／役割馬の行き先 {'PURCHASED': 280, 'BUDGET_COMPRESSED': 105}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 25R、2着が P2 役割 3R）：STATIC 3/11（平均3.18位）／STYLE_COND 5/11（平均3.0位） 救済2・喪失0／MARKET_COND 3/11（平均3.45位） 救済3・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 23R／W外 13R、2着が P2 役割 17R）：STATIC 20/23（平均3.87位）／STYLE_COND 21/23（平均3.65位） 救済1・喪失0／MARKET_COND 17/21（平均3.57位） 救済1・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 21 | 73,040 | RECURRING |
| P1:ROLE_W_MISS | P1 | 13 | 51,510 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 36 | 145,040 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
