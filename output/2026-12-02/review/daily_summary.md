# 地方版 2026-12-02 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 13／PAPER PFS 101.5%／正式推薦 PFS 23.5%
- 第一失敗：{'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 7 | 45.1 | 30.3 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 2} |
| SON | 6 | 157.8 | 15.5 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 18／正式試行 18・発走前送信 18（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 18／Signed FINAL 18／KRS5000 18／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 101.5%／正式推薦 23.5%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 18（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '100R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 13 | 30.8% | 61.5% | 30.8% | 23.1% | 0.0% | 7.7% | 30.8% | 1.62 |
| 正式推薦 | 13 | 46.2% | 61.5% | 61.5% | 76.9% | 100.0% | 76.9% | 23.1% | 1.69 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.8%（無作為10.1%、差+20.6）／P2 平均1.0頭 的中23.1%（無作為10.1%、差+12.9）／P3 平均1.0頭 的中0.0%（無作為10.1%、差-10.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中61.5%（無作為30.4%、差+31.1）／P2 平均6.0頭 的中76.9%（無作為60.8%、差+16.1）／P3 平均10.15頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.23/40（選択性補正込み）・能力順位 13.69/20（13R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.03/40（選択性補正込み）・能力順位 13.8/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（5.9%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 1R／的中 8R のうち的中赤字 5R／損益分岐の倍率 平均 7.8倍／同じ点数を無作為に選んだ場合の期待PFS 18.6%（同じ13Rの実績 101.5%）／券種別 EXACTA 3点 PFS 150.0%／TRIFECTA 8点 PFS 250.0%／TRIO 67点 PFS 94.2%／WIDE 24点 PFS 66.2%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 114.1% 的中赤字 1/2／SOLID 6R PFS 111.6% 的中赤字 2/4／UNKNOWN 2R PFS 31.4% 的中赤字 2/2／市場ミラーとの差 10R：実績 122.3% − ミラー 24.9% = Δ 97.4pt（95%区間 -19.2〜209.1、最高1R除き 53.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）4R・着順まで的中 3R／的中 8R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 13.7%（同じ13Rの実績 23.5%）／券種別 EXACTA 249点 PFS 33.3%／TRIFECTA 531点 PFS 18.9%／荒れ度（発走前・1番人気オッズ）MID 5R PFS 20.7% 的中赤字 4/4／SOLID 6R PFS 21.2% 的中赤字 3/3／UNKNOWN 2R PFS 37.2% 的中赤字 1/1／市場ミラーとの差 10R：実績 23.1% − ミラー 24.6% = Δ -1.5pt（95%区間 -18.4〜17.2、最高1R除き -9.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 6／予算で削除 0／予想で除外 9／未生成・券種なし 24／役割馬の行き先 {'PURCHASED': 39}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 11／予算で削除 4／予想で除外 11／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 101, 'BUDGET_COMPRESSED': 31}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 9R、2着が P2 役割 1R）：STATIC 1/4（平均2.0位）／STYLE_COND 2/4（平均1.75位） 救済1・喪失0／MARKET_COND 1/4（平均3.5位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 5R、2着が P2 役割 6R）：STATIC 7/8（平均3.12位）／STYLE_COND 8/8（平均3.12位） 救済1・喪失0／MARKET_COND 5/6（平均3.5位） 救済0・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 8 | 29,690 | RECURRING |
| P1:ROLE_W_MISS | P1 | 5 | 22,880 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 13 | 59,690 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
