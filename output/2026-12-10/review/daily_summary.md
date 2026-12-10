# 地方版 2026-12-10 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 68.1%／正式推薦 PFS 53.6%
- 第一失敗：{'PREDICTION_ROLE_W': 12, 'NONE': 5, 'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 9 | 40.0 | 74.4 | {'PREDICTION_ROLE_W': 3, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| NGY | 9 | 113.2 | 45.3 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 5} |
| SON | 12 | 56.1 | 44.1 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 34／正式試行 34・発走前送信 34（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 34／Signed FINAL 34／KRS5000 34／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 68.1%／正式推薦 53.6%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 34（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 33.3% | 56.7% | 33.3% | 23.3% | 16.7% | 10.0% | 33.3% | 1.53 |
| 正式推薦 | 30 | 33.3% | 60.0% | 60.0% | 83.3% | 100.0% | 60.0% | 23.3% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.4%、差+23.9）／P2 平均1.0頭 的中23.3%（無作為9.4%、差+13.9）／P3 平均1.0頭 的中16.7%（無作為9.4%、差+7.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中60.0%（無作為28.2%、差+31.8）／P2 平均6.0頭 的中83.3%（無作為56.4%、差+26.9）／P3 平均10.87頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.8/40（選択性補正込み）・能力順位 14.12/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.43/40（選択性補正込み）・能力順位 13.69/20（30R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,700円（7.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 11R のうち的中赤字 4R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 58.7%（同じ30Rの実績 68.1%）／券種別 EXACTA 13点 PFS 20.0%／TRIFECTA 24点 PFS 25.4%／TRIO 152点 PFS 67.7%／WIDE 50点 PFS 105.2%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 83.8% 的中赤字 0/5／OPEN 3R PFS 28.2% 的中赤字 1/1／SOLID 15R PFS 68.9% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 29R：実績 70.2% − ミラー 48.9% = Δ 21.2pt（95%区間 -26.1〜88.8、最高1R除き -3.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（30R）／組だけ的中（三連単は外れ）2R・着順まで的中 7R／的中 15R のうち的中赤字 10R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 55.1%（同じ30Rの実績 53.6%）／券種別 EXACTA 362点 PFS 66.8%／TRIFECTA 538点 PFS 44.6%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 76.7% 的中赤字 4/6／OPEN 3R PFS 19.6% 的中赤字 1/1／SOLID 15R PFS 47.0% 的中赤字 5/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 29R：実績 55.4% − ミラー 61.0% = Δ -5.6pt（95%区間 -47.4〜30.9、最高1R除き -5.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 12／予算で削除 0／予想で除外 26／未生成・券種なし 52／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 22／予算で削除 10／予想で除外 30／未生成・券種なし 28／役割馬の行き先 {'BUDGET_COMPRESSED': 146, 'PURCHASED': 180}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 20R、2着が P2 役割 3R）：STATIC 3/10（平均3.5位）／STYLE_COND 3/10（平均3.5位） 救済1・喪失1／MARKET_COND 5/10（平均2.2位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 12R、2着が P2 役割 15R）：STATIC 16/18（平均2.89位）／STYLE_COND 15/18（平均3.0位） 救済0・喪失1／MARKET_COND 16/18（平均2.94位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 12 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 18,720 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 63,720 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
