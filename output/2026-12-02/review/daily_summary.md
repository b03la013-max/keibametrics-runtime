# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 14／PAPER PFS 96.1%／正式推薦 PFS 22.1%
- 第一失敗：{'CAPITAL_EFFICIENCY': 7, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 7 | 45.1 | 30.3 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |
| SON | 7 | 140.9 | 13.8 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 19／正式試行 19・発走前送信 19（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 19／Signed FINAL 19／KRS5000 19／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 96.1%／正式推薦 22.1%／実購入なし
5. Learning：RESULT署名検証 14／学習状態保存 14／前Raceの学習状態を結合した正式Race 19（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 14 | 35.7% | 64.3% | 35.7% | 28.6% | 0.0% | 7.1% | 28.6% | 1.64 |
| 正式推薦 | 14 | 50.0% | 64.3% | 64.3% | 78.6% | 100.0% | 78.6% | 21.4% | 1.64 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.7%（無作為10.2%、差+25.5）／P2 平均1.0頭 的中28.6%（無作為10.2%、差+18.4）／P3 平均1.0頭 的中0.0%（無作為10.2%、差-10.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.3%（無作為30.6%、差+33.7）／P2 平均6.0頭 的中78.6%（無作為61.2%、差+17.3）／P3 平均10.07頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.36/40（選択性補正込み）・能力順位 13.73/20（14R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.16/40（選択性補正込み）・能力順位 13.62/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（5.5%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 1R／的中 9R のうち的中赤字 6R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 24.0%（同じ14Rの実績 96.1%）／券種別 EXACTA 3点 PFS 150.0%／TRIFECTA 8点 PFS 250.0%／TRIO 72点 PFS 87.6%／WIDE 26点 PFS 65.8%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 114.1% 的中赤字 1/2／SOLID 7R PFS 100.2% 的中赤字 3/5／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 11R：実績 114.0% − ミラー 23.0% = Δ 91.0pt（95%区間 -14.1〜193.6、最高1R除き 50.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）4R・着順まで的中 3R／的中 9R のうち的中赤字 9R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 14.0%（同じ14Rの実績 22.1%）／券種別 EXACTA 267点 PFS 31.9%／TRIFECTA 573点 PFS 17.5%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 20.7% 的中赤字 4/4／SOLID 7R PFS 18.7% 的中赤字 4/4／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 11R：実績 21.3% − ミラー 22.7% = Δ -1.3pt（95%区間 -16.3〜17.2、最高1R除き -8.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 6／予算で削除 0／予想で除外 10／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 42}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 12／予算で削除 5／予想で除外 11／未生成・券種なし 14／役割馬の行き先 {'PURCHASED': 108, 'BUDGET_COMPRESSED': 33}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 9R、2着が P2 役割 2R）：STATIC 2/5（平均1.8位）／STYLE_COND 3/5（平均1.6位） 救済1・喪失0／MARKET_COND 1/5（平均3.2位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 5R、2着が P2 役割 7R）：STATIC 8/9（平均3.33位）／STYLE_COND 9/9（平均3.22位） 救済1・喪失0／MARKET_COND 6/7（平均3.29位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 9 | 35,470 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 22,880 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 14 | 65,470 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
