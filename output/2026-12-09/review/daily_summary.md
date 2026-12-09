# 地方版 2026-12-09 日次総括（自動・推薦試算・実購入なし）

- 反省済みRace 48／PAPER PFS 27.2%／正式推薦 PFS 76.9%
- 第一失敗：{'NONE': 10, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_W': 18, 'PREDICTION_ROLE_P2': 9}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 12 | 84.8 | 45.4 | {'NONE': 3, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 13.5 | 140.0 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 12 | 4.1 | 30.8 | {'PREDICTION_ROLE_W': 5, 'NONE': 2, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1} |
| SON | 12 | 14.4 | 91.3 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 48／正式試行 48・発走前送信 48（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 48／Signed FINAL 48／KRS5000 48／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 27.2%／正式推薦 76.9%／実購入なし
5. Learning：RESULT署名検証 48／学習状態保存 48／前Raceの学習状態を結合した正式Race 48（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 48 | 31.2% | 58.3% | 31.2% | 10.4% | 20.8% | 6.2% | 14.6% | 1.35 |
| 正式推薦 | 48 | 16.7% | 62.5% | 62.5% | 75.0% | 100.0% | 62.5% | 27.1% | 1.46 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.2%（無作為9.2%、差+22.1）／P2 平均1.0頭 的中10.4%（無作為9.2%、差+1.2）／P3 平均1.0頭 的中20.8%（無作為9.2%、差+11.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.5%（無作為27.6%、差+34.9）／P2 平均6.0頭 的中75.0%（無作為55.2%、差+19.8）／P3 平均11.06頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.5/40（選択性補正込み）・能力順位 13.26/20（48R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.62/40（選択性補正込み）・能力順位 13.5/20（48R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（6.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 8.0倍／同じ点数を無作為に選んだ場合の期待PFS 50.4%（同じ48Rの実績 27.2%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 250点 PFS 29.3%／WIDE 82点 PFS 36.2%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 34R PFS 26.9% 的中赤字 3/6／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 11R PFS 39.2% 的中赤字 2/3／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 46R：実績 29.7% − ミラー 49.5% = Δ -19.8pt（95%区間 -59.3〜13.8、最高1R除き -27.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（48R）／組だけ的中（三連単は外れ）5R・着順まで的中 13R／的中 21R のうち的中赤字 11R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 37.7%（同じ48Rの実績 76.9%）／券種別 EXACTA 720点 PFS 95.5%／TRIFECTA 2160点 PFS 70.7%／荒れ度（発走前・1番人気オッズ）MID 34R PFS 74.0% 的中赤字 8/15／OPEN 1R PFS 0.0% 的中赤字 0/0／SOLID 11R PFS 106.9% 的中赤字 3/6／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 46R：実績 80.2% − ミラー 45.0% = Δ 35.2pt（95%区間 -18.8〜102.0、最高1R除き 17.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、48R×3券種）：購入 7／予算で削除 0／予想で除外 52／未生成・券種なし 85／役割馬の行き先 {'PURCHASED': 144}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、48R×3券種）：購入 34／予算で削除 10／予想で除外 54／未生成・券種なし 46／役割馬の行き先 {'PURCHASED': 359, 'BUDGET_COMPRESSED': 172}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 33R、2着が P2 役割 1R）：STATIC 1/15（平均3.73位）／STYLE_COND 1/15（平均3.67位） 救済0・喪失0／MARKET_COND 4/14（平均3.64位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 30R／W外 18R、2着が P2 役割 21R）：STATIC 24/30（平均3.97位）／STYLE_COND 25/30（平均4.03位） 救済1・喪失0／MARKET_COND 26/29（平均3.03位） 救済4・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 18 | 108,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 11 | 44,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 9 | 54,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 48 | 206,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
