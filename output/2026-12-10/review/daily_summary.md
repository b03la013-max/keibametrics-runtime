# 地方版 2026-12-10 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 32／PAPER PFS 64.6%／正式推薦 PFS 50.9%
- 第一失敗：{'PREDICTION_ROLE_W': 13, 'NONE': 5, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_P2': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 10 | 36.6 | 67.0 | {'PREDICTION_ROLE_W': 4, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 1} |
| NGY | 10 | 104.5 | 43.1 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'CAPITAL_EFFICIENCY': 6} |
| SON | 12 | 56.1 | 44.1 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 35／正式試行 35・発走前送信 35（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 35／Signed FINAL 35／KRS5000 35／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 64.6%／正式推薦 50.9%／実購入なし
5. Learning：RESULT署名検証 32／学習状態保存 32／前Raceの学習状態を結合した正式Race 35（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 32 | 31.2% | 56.2% | 31.2% | 25.0% | 15.6% | 9.4% | 31.2% | 1.53 |
| 正式推薦 | 32 | 34.4% | 59.4% | 59.4% | 81.2% | 100.0% | 59.4% | 21.9% | 1.44 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中31.2%（無作為9.4%、差+21.9）／P2 平均1.0頭 的中25.0%（無作為9.4%、差+15.6）／P3 平均1.0頭 的中15.6%（無作為9.4%、差+6.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中59.4%（無作為28.1%、差+31.3）／P2 平均6.0頭 的中81.2%（無作為56.1%、差+25.1）／P3 平均10.94頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.53/40（選択性補正込み）・能力順位 13.89/20（32R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.27/40（選択性補正込み）・能力順位 13.6/20（32R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,700円（6.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 1R／的中 11R のうち的中赤字 4R／損益分岐の倍率 平均 7.9倍／同じ点数を無作為に選んだ場合の期待PFS 62.1%（同じ32Rの実績 64.4%）／券種別 EXACTA 13点 PFS 20.0%／TRIFECTA 24点 PFS 25.4%／TRIO 162点 PFS 63.5%（返還 100円・1R、返還後の有効投資 16,100円で PFS 63.9%）／WIDE 54点 PFS 97.4%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 77.9% 的中赤字 0/5／OPEN 4R PFS 21.4% 的中赤字 1/1／SOLID 15R PFS 68.9% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 31R：実績 66.2% − ミラー 49.1% = Δ 17.1pt（95%区間 -29.2〜78.8、最高1R除き -6.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（32R）／組だけ的中（三連単は外れ）2R・着順まで的中 7R／的中 16R のうち的中赤字 11R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 62.5%（同じ32Rの実績 50.9%）／券種別 EXACTA 386点 PFS 64.5%／TRIFECTA 574点 PFS 41.8%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 72.3% 的中赤字 5/7／OPEN 4R PFS 14.7% 的中赤字 1/1／SOLID 15R PFS 47.0% 的中赤字 5/8／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 31R：実績 52.6% − ミラー 57.8% = Δ -5.2pt（95%区間 -45.1〜32.7、最高1R除き -5.4pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 12／予算で削除 0／予想で除外 28／未生成・券種なし 56／役割馬の行き先 {'PURCHASED': 96}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、32R×3券種）：購入 23／予算で削除 11／予想で除外 32／未生成・券種なし 30／役割馬の行き先 {'BUDGET_COMPRESSED': 158, 'PURCHASED': 192}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 22R、2着が P2 役割 3R）：STATIC 3/10（平均3.5位）／STYLE_COND 3/10（平均3.5位） 救済1・喪失1／MARKET_COND 5/10（平均2.2位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 13R、2着が P2 役割 16R）：STATIC 17/19（平均3.0位）／STYLE_COND 16/19（平均3.16位） 救済0・喪失1／MARKET_COND 17/19（平均2.84位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 13 | 39,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 11 | 21,020 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 3 | 9,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 32 | 69,020 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
