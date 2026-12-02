# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 26／PAPER PFS 64.4%／正式推薦 PFS 34.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 10, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 11 | 38.9 | 33.4 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4} |
| OHI | 4 | 52.3 | 36.0 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 11 | 95.0 | 35.2 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 30／正式試行 30・発走前送信 30（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 64.4%／正式推薦 34.6%／実購入なし
5. Learning：RESULT署名検証 26／学習状態保存 26／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 26 | 26.9% | 73.1% | 26.9% | 15.4% | 3.8% | 7.7% | 26.9% | 1.65 |
| 正式推薦 | 26 | 46.2% | 61.5% | 61.5% | 76.9% | 100.0% | 84.6% | 26.9% | 1.62 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.9%（無作為10.1%、差+16.9）／P2 平均1.0頭 的中15.4%（無作為10.1%、差+5.3）／P3 平均1.0頭 的中3.8%（無作為10.1%、差-6.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.5%（無作為30.2%、差+31.4）／P2 平均6.0頭 的中76.9%（無作為60.3%、差+16.6）／P3 平均10.19頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.88/40（選択性補正込み）・能力順位 14.29/20（26R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.09/40（選択性補正込み）・能力順位 13.88/20（26R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（8.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 1R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 38.4%（同じ26Rの実績 64.4%）／券種別 EXACTA 11点 PFS 40.9%／TRIFECTA 24点 PFS 83.3%／TRIO 134点 PFS 68.1%／WIDE 44点 PFS 50.0%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 86.6% 的中赤字 1/3／SOLID 15R PFS 56.7% 的中赤字 4/7／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 23R：実績 69.1% − ミラー 31.3% = Δ 37.8pt（95%区間 -17.4〜100.0、最高1R除き 18.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（26R）／組だけ的中（三連単は外れ）9R・着順まで的中 7R／的中 17R のうち的中赤字 15R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 30.7%（同じ26Rの実績 34.6%）／券種別 EXACTA 492点 PFS 58.9%／TRIFECTA 1068点 PFS 23.4%／荒れ度（発走前・1番人気オッズ）MID 9R PFS 60.0% 的中赤字 6/8／SOLID 15R PFS 19.0% 的中赤字 8/8／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 23R：実績 35.9% − ミラー 28.3% = Δ 7.5pt（95%区間 -12.6〜29.4、最高1R除き -1.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 9／予算で削除 0／予想で除外 24／未生成・券種なし 45／役割馬の行き先 {'PURCHASED': 78}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、26R×3券種）：購入 23／予算で削除 8／予想で除外 21／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 201, 'BUDGET_COMPRESSED': 64}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 19R、2着が P2 役割 2R）：STATIC 2/7（平均3.14位）／STYLE_COND 3/7（平均3.14位） 救済1・喪失0／MARKET_COND 2/7（平均3.43位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 16R／W外 10R、2着が P2 役割 11R）：STATIC 13/16（平均3.94位）／STYLE_COND 14/16（平均3.88位） 救済1・喪失0／MARKET_COND 12/14（平均3.57位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 15 | 54,280 | RECURRING |
| P1:ROLE_W_MISS | P1 | 10 | 37,730 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 26 | 108,280 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
