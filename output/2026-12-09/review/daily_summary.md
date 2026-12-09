# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 18／PAPER PFS 32.6%／正式推薦 PFS 65.9%
- 第一失敗：{'NONE': 4, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 1 | 398.6 | 117.8 | {'NONE': 1} |
| MIZ | 8 | 18.8 | 103.3 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2} |
| NGY | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| SON | 8 | 14.1 | 30.2 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 25／正式試行 25・発走前送信 25（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 25／Signed FINAL 25／KRS5000 25／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 32.6%／正式推薦 65.9%／実購入なし
5. Learning：RESULT署名検証 18／学習状態保存 18／前Raceの学習状態を結合した正式Race 25（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 27.8% | 66.7% | 27.8% | 16.7% | 33.3% | 16.7% | 22.2% | 1.56 |
| 正式推薦 | 18 | 22.2% | 66.7% | 66.7% | 66.7% | 100.0% | 66.7% | 33.3% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中27.8%（無作為9.7%、差+18.1）／P2 平均1.0頭 的中16.7%（無作為9.7%、差+7.0）／P3 平均1.0頭 的中33.3%（無作為9.7%、差+23.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為29.1%、差+37.5）／P2 平均6.0頭 的中66.7%（無作為58.3%、差+8.4）／P3 平均10.5頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.39/40（選択性補正込み）・能力順位 13.33/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.39/40（選択性補正込み）・能力順位 13.33/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（11.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 8.9倍／同じ点数を無作為に選んだ場合の期待PFS 50.9%（同じ18Rの実績 32.6%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 94点 PFS 46.4%／WIDE 24点 PFS 28.3%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 23.0% 的中赤字 2/3／SOLID 2R PFS 121.3% 的中赤字 0/1／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 16R：実績 40.7% − ミラー 27.6% = Δ 13.1pt（95%区間 -31.3〜71.5、最高1R除き -7.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）2R・着順まで的中 6R／的中 7R のうち的中赤字 3R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 32.4%（同じ18Rの実績 65.9%）／券種別 EXACTA 270点 PFS 59.0%／TRIFECTA 810点 PFS 68.2%／荒れ度（発走前・1番人気オッズ）MID 14R PFS 76.3% 的中赤字 3/6／SOLID 2R PFS 58.9% 的中赤字 0/1／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 16R：実績 74.1% − ミラー 64.0% = Δ 10.1pt（95%区間 -78.1〜100.3、最高1R除き -19.5pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 4／予算で削除 0／予想で除外 23／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 13／予算で削除 2／予想で除外 22／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 135, 'BUDGET_COMPRESSED': 54}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 13R、2着が P2 役割 1R）：STATIC 1/5（平均3.8位）／STYLE_COND 1/5（平均3.6位） 救済0・喪失0／MARKET_COND 2/4（平均3.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 6R、2着が P2 役割 7R）：STATIC 10/12（平均4.17位）／STYLE_COND 10/12（平均4.08位） 救済0・喪失0／MARKET_COND 10/11（平均2.73位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 13,190 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 79,190 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
