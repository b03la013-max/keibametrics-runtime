# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 22／PAPER PFS 68.9%／正式推薦 PFS 34.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 7, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 10 | 42.6 | 36.8 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3} |
| OHI | 2 | 36.7 | 26.4 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| SON | 10 | 103.4 | 34.6 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 27／正式試行 27・発走前送信 27（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 27／Signed FINAL 27／KRS5000 27／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 68.9%／正式推薦 34.8%／実購入なし
5. Learning：RESULT署名検証 22／学習状態保存 22／前Raceの学習状態を結合した正式Race 27（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 22 | 27.3% | 68.2% | 27.3% | 18.2% | 4.5% | 4.5% | 27.3% | 1.64 |
| 正式推薦 | 22 | 50.0% | 68.2% | 68.2% | 77.3% | 100.0% | 86.4% | 22.7% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.3%（無作為10.1%、差+17.2）／P2 平均1.0頭 的中18.2%（無作為10.1%、差+8.1）／P3 平均1.0頭 的中4.5%（無作為10.1%、差-5.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中68.2%（無作為30.3%、差+37.9）／P2 平均6.0頭 的中77.3%（無作為60.6%、差+16.7）／P3 平均10.14頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.18/40（選択性補正込み）・能力順位 14.02/20（22R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.48/40（選択性補正込み）・能力順位 13.62/20（22R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（6.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 1R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 44.5%（同じ22Rの実績 68.9%）／券種別 EXACTA 8点 PFS 56.2%／TRIFECTA 16点 PFS 125.0%／TRIO 114点 PFS 68.7%／WIDE 38点 PFS 50.5%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 79.6% 的中赤字 1/2／SOLID 13R PFS 68.5% 的中赤字 4/7／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 19R：実績 75.4% − ミラー 24.6% = Δ 50.8pt（95%区間 -10.8〜120.7、最高1R除き 26.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（22R）／組だけ的中（三連単は外れ）7R・着順まで的中 5R／的中 15R のうち的中赤字 13R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 31.8%（同じ22Rの実績 34.8%）／券種別 EXACTA 417点 PFS 65.5%／TRIFECTA 903点 PFS 20.7%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 58.2% 的中赤字 4/6／SOLID 13R PFS 21.9% 的中赤字 8/8／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 19R：実績 36.4% − ミラー 26.4% = Δ 10.0pt（95%区間 -13.3〜36.6、最高1R除き -0.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 8／予算で削除 0／予想で除外 19／未生成・券種なし 39／役割馬の行き先 {'PURCHASED': 66}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、22R×3券種）：購入 19／予算で削除 8／予想で除外 17／未生成・券種なし 22／役割馬の行き先 {'PURCHASED': 170, 'BUDGET_COMPRESSED': 53}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 16R、2着が P2 役割 2R）：STATIC 2/6（平均2.83位）／STYLE_COND 3/6（平均2.67位） 救済1・喪失0／MARKET_COND 1/6（平均3.83位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 7R、2着が P2 役割 11R）：STATIC 13/15（平均3.73位）／STYLE_COND 14/15（平均3.67位） 救済1・喪失0／MARKET_COND 11/13（平均3.77位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 50,260 | RECURRING |
| P1:ROLE_W_MISS | P1 | 7 | 27,710 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 22 | 92,260 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
