# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 19／PAPER PFS 31.2%／正式推薦 PFS 68.7%
- 第一失敗：{'NONE': 5, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 1 | 398.6 | 117.8 | {'NONE': 1} |
| MIZ | 8 | 18.8 | 103.3 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 1, 'NONE': 2} |
| NGY | 2 | 0.0 | 60.1 | {'PREDICTION_ROLE_W': 1, 'NONE': 1} |
| SON | 8 | 14.1 | 30.2 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 26／正式試行 26・発走前送信 26（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 26／Signed FINAL 26／KRS5000 26／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 31.2%／正式推薦 68.7%／実購入なし
5. Learning：RESULT署名検証 19／学習状態保存 19／前Raceの学習状態を結合した正式Race 26（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 19 | 26.3% | 63.2% | 26.3% | 15.8% | 31.6% | 15.8% | 21.1% | 1.47 |
| 正式推薦 | 19 | 21.1% | 68.4% | 68.4% | 68.4% | 100.0% | 68.4% | 36.8% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中26.3%（無作為9.8%、差+16.5）／P2 平均1.0頭 的中15.8%（無作為9.8%、差+6.0）／P3 平均1.0頭 的中31.6%（無作為9.8%、差+21.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中68.4%（無作為29.4%、差+39.1）／P2 平均6.0頭 的中68.4%（無作為58.7%、差+9.7）／P3 平均10.42頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.63/40（選択性補正込み）・能力順位 13.13/20（19R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.47/40（選択性補正込み）・能力順位 13.43/20（19R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（10.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 8.8倍／同じ点数を無作為に選んだ場合の期待PFS 49.9%（同じ19Rの実績 31.2%）／券種別 EXACTA 15点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 99点 PFS 44.0%／WIDE 26点 PFS 26.2%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 21.6% 的中赤字 2/3／SOLID 2R PFS 121.3% 的中赤字 0/1／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 17R：実績 38.6% − ミラー 26.1% = Δ 12.4pt（95%区間 -28.4〜68.6、最高1R除き -7.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（19R）／組だけ的中（三連単は外れ）2R・着順まで的中 7R／的中 8R のうち的中赤字 3R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 31.3%（同じ19Rの実績 68.7%）／券種別 EXACTA 285点 PFS 59.6%／TRIFECTA 855点 PFS 71.8%／荒れ度（発走前・1番人気オッズ）MID 15R PFS 79.2% 的中赤字 3/7／SOLID 2R PFS 58.9% 的中赤字 0/1／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 17R：実績 76.8% − ミラー 60.3% = Δ 16.6pt（95%区間 -66.6〜100.7、最高1R除き -10.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 4／予算で削除 0／予想で除外 24／未生成・券種なし 29／役割馬の行き先 {'PURCHASED': 57}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、19R×3券種）：購入 15／予算で削除 2／予想で除外 22／未生成・券種なし 18／役割馬の行き先 {'PURCHASED': 142, 'BUDGET_COMPRESSED': 56}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 14R、2着が P2 役割 1R）：STATIC 1/5（平均3.8位）／STYLE_COND 1/5（平均3.6位） 救済0・喪失0／MARKET_COND 2/4（平均3.0位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 6R、2着が P2 役割 8R）：STATIC 11/13（平均3.92位）／STYLE_COND 11/13（平均3.85位） 救済0・喪失0／MARKET_COND 11/12（平均2.58位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 13,190 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 19 | 79,190 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
