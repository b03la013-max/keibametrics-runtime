# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 76.9%／正式推薦 PFS 27.7%
- 第一失敗：{'PREDICTION_ROLE_P2': 11, 'NONE': 2, 'PREDICTION_ROLE_W': 8, 'CAPITAL_EFFICIENCY': 9}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 6 | 209.3 | 39.4 | {'PREDICTION_ROLE_P2': 3, 'NONE': 1, 'PREDICTION_ROLE_W': 2} |
| MIZ | 12 | 86.3 | 35.0 | {'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 4, 'NONE': 1} |
| NGY | 6 | 3.5 | 6.4 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 2} |
| SAG | 6 | 17.7 | 22.9 | {'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 35／正式試行 35・発走前送信 35（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 76.9%／正式推薦 27.7%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 33.3% | 63.3% | 33.3% | 10.0% | 16.7% | 10.0% | 26.7% | 1.67 |
| 正式推薦 | 30 | 33.3% | 73.3% | 73.3% | 60.0% | 100.0% | 83.3% | 26.7% | 1.57 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為9.4%、差+24.0）／P2 平均1.0頭 的中10.0%（無作為9.4%、差+0.6）／P3 平均1.0頭 的中16.7%（無作為9.4%、差+7.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中73.3%（無作為28.1%、差+45.2）／P2 平均6.0頭 的中60.0%（無作為56.2%、差+3.8）／P3 平均10.77頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.77/40（選択性補正込み）・能力順位 14.35/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.73/40（選択性補正込み）・能力順位 13.98/20（30R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（7.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）8R・着順まで的中 0R／的中 13R のうち的中赤字 7R／損益分岐の倍率 平均 8.1倍／同じ点数を無作為に選んだ場合の期待PFS 67.0%（同じ30Rの実績 76.9%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 152点 PFS 87.9%／WIDE 48点 PFS 102.5%／WIN 3点 PFS 113.3%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 99.8% 的中赤字 3/7／SOLID 13R PFS 55.8% 的中赤字 4/6／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 29R：実績 79.2% − ミラー 117.7% = Δ -38.5pt（95%区間 -183.6〜79.5、最高1R除き -73.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（30R）／組だけ的中（三連単は外れ）7R・着順まで的中 8R／的中 14R のうち的中赤字 12R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 50.4%（同じ30Rの実績 27.7%）／券種別 EXACTA 507点 PFS 29.9%／TRIFECTA 1293点 PFS 26.9%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 21.4% 的中赤字 5/6／SOLID 13R PFS 37.7% 的中赤字 7/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 29R：実績 28.7% − ミラー 57.9% = Δ -29.2pt（95%区間 -65.5〜0.4、最高1R除き -30.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 8／予算で削除 0／予想で除外 31／未生成・券種なし 51／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 20／予算で削除 6／予想で除外 35／未生成・券種なし 29／役割馬の行き先 {'PURCHASED': 229, 'BUDGET_COMPRESSED': 94}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 20R、2着が P2 役割 1R）：STATIC 1/10（平均3.8位）／STYLE_COND 1/10（平均4.0位） 救済0・喪失0／MARKET_COND 4/10（平均2.8位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 22R／W外 8R、2着が P2 役割 11R）：STATIC 16/22（平均4.41位）／STYLE_COND 15/22（平均4.36位） 救済1・喪失2／MARKET_COND 18/21（平均2.95位） 救済4・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 12 | 43,720 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 11 | 66,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 8 | 34,990 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 139,720 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
