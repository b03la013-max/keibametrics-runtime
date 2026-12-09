# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 10／PAPER PFS 9.6%／正式推薦 PFS 71.2%
- 第一失敗：{'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 2, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 5 | 0.0 | 102.5 | {'PREDICTION_ROLE_W': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1} |
| SON | 5 | 20.6 | 39.8 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 13／正式試行 13・発走前送信 13（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 13／Signed FINAL 13／KRS5000 13／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 9.6%／正式推薦 71.2%／実購入なし
5. Learning：RESULT署名検証 10／学習状態保存 10／前Raceの学習状態を結合した正式Race 13（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 10 | 40.0% | 70.0% | 40.0% | 10.0% | 40.0% | 30.0% | 20.0% | 1.4 |
| 正式推薦 | 10 | 30.0% | 80.0% | 80.0% | 60.0% | 100.0% | 80.0% | 30.0% | 1.3 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中40.0%（無作為9.8%、差+30.2）／P2 平均1.0頭 的中10.0%（無作為9.8%、差+0.2）／P3 平均1.0頭 的中40.0%（無作為9.8%、差+30.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中80.0%（無作為29.5%、差+50.5）／P2 平均6.0頭 的中60.0%（無作為59.1%、差+0.9）／P3 平均10.4頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.7/40（選択性補正込み）・能力順位 13.16/20（10R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.94/40（選択性補正込み）・能力順位 12.9/20（10R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（17.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 10.3倍／同じ点数を無作為に選んだ場合の期待PFS 39.7%（同じ10Rの実績 9.6%）／券種別 EXACTA 13点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 54点 PFS 15.2%／WIDE 10点 PFS 0.0%／WIN 2点 PFS 85.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 18.0% 的中赤字 2/2／SOLID 1R PFS 0.0% 的中赤字 0/0／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 8R：実績 13.9% − ミラー 33.7% = Δ -19.7pt（95%区間 -60.9〜0.6、最高1R除き -22.5pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（10R）／組だけ的中（三連単は外れ）1R・着順まで的中 3R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 33.0%（同じ10Rの実績 71.2%）／券種別 EXACTA 150点 PFS 51.8%／TRIFECTA 450点 PFS 77.6%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 101.6% 的中赤字 2/4／SOLID 1R PFS 0.0% 的中赤字 0/0／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 8R：実績 88.9% − ミラー 47.0% = Δ 41.9pt（95%区間 -28.4〜165.6、最高1R除き -17.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 2／予算で削除 0／予想で除外 16／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 30}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、10R×3券種）：購入 7／予算で削除 2／予想で除外 12／未生成・券種なし 9／役割馬の行き先 {'PURCHASED': 76, 'BUDGET_COMPRESSED': 28}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 6R、2着が P2 役割 0R）：STATIC 0/4（平均4.5位）／STYLE_COND 0/4（平均4.25位） 救済0・喪失0／MARKET_COND 1/3（平均3.67位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 2R、2着が P2 役割 4R）：STATIC 6/8（平均4.75位）／STYLE_COND 6/8（平均4.62位） 救済0・喪失0／MARKET_COND 6/7（平均2.71位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 2 | 9,740 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 10 | 45,740 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
