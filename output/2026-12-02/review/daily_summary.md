# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 27／PAPER PFS 61.8%／正式推薦 PFS 36.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_P2': 5, 'PREDICTION_ROLE_W': 10, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 12 | 35.0 | 37.0 | {'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4} |
| OHI | 4 | 52.3 | 36.0 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_P2': 1} |
| SON | 11 | 95.0 | 35.2 | {'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 30／正式試行 30・発走前送信 30（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 30／Signed FINAL 30／KRS5000 30／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 61.8%／正式推薦 36.1%／実購入なし
5. Learning：RESULT署名検証 27／学習状態保存 27／前Raceの学習状態を結合した正式Race 30（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 27 | 29.6% | 74.1% | 29.6% | 14.8% | 3.7% | 7.4% | 25.9% | 1.67 |
| 正式推薦 | 27 | 48.1% | 63.0% | 63.0% | 77.8% | 100.0% | 85.2% | 25.9% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.6%（無作為10.0%、差+19.6）／P2 平均1.0頭 的中14.8%（無作為10.0%、差+4.8）／P3 平均1.0頭 的中3.7%（無作為10.0%、差-6.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.0%（無作為30.0%、差+33.0）／P2 平均6.0頭 的中77.8%（無作為59.9%、差+17.8）／P3 平均10.26頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.19/40（選択性補正込み）・能力順位 14.29/20（27R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.28/40（選択性補正込み）・能力順位 13.9/20（27R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（8.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 1R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 38.7%（同じ27Rの実績 61.8%）／券種別 EXACTA 11点 PFS 40.9%／TRIFECTA 24点 PFS 83.3%／TRIO 141点 PFS 64.8%／WIDE 46点 PFS 47.8%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 76.3% 的中赤字 1/3／SOLID 15R PFS 56.7% 的中赤字 4/7／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 24R：実績 66.0% − ミラー 29.9% = Δ 36.1pt（95%区間 -19.4〜98.0、最高1R除き 17.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（27R）／組だけ的中（三連単は外れ）9R・着順まで的中 7R／的中 18R のうち的中赤字 16R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 31.0%（同じ27Rの実績 36.1%）／券種別 EXACTA 513点 PFS 65.4%／TRIFECTA 1107点 PFS 22.6%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 61.7% 的中赤字 7/9／SOLID 15R PFS 19.0% 的中赤字 8/8／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 24R：実績 37.5% − ミラー 27.2% = Δ 10.4pt（95%区間 -9.3〜32.5、最高1R除き 2.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 9／予算で削除 0／予想で除外 25／未生成・券種なし 47／役割馬の行き先 {'PURCHASED': 81}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 24／予算で削除 9／予想で除外 21／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 210, 'BUDGET_COMPRESSED': 67}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 19R、2着が P2 役割 2R）：STATIC 2/8（平均3.0位）／STYLE_COND 4/8（平均2.88位） 救済2・喪失0／MARKET_COND 2/8（平均3.38位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 17R／W外 10R、2着が P2 役割 12R）：STATIC 14/17（平均3.88位）／STYLE_COND 15/17（平均3.76位） 救済1・喪失0／MARKET_COND 13/15（平均3.53位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 16 | 55,700 | RECURRING |
| P1:ROLE_W_MISS | P1 | 10 | 37,730 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 27 | 109,700 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
