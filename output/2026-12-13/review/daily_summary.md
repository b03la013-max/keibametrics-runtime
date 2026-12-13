# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 30／PAPER PFS 50.2%／正式推薦 PFS 58.6%
- 第一失敗：{'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_W': 11, 'NONE': 7, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 61.8 | 75.6 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 2, 'NONE': 2} |
| KOC | 10 | 77.0 | 17.6 | {'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'NONE': 1} |
| SAG | 11 | 13.9 | 82.1 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 3, 'NONE': 4, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 32／正式試行 32・発走前送信 32（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 32／Signed FINAL 32／KRS5000 32／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 50.2%／正式推薦 58.6%／実購入なし
5. Learning：RESULT署名検証 30／学習状態保存 30／前Raceの学習状態を結合した正式Race 32（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 30 | 43.3% | 63.3% | 43.3% | 16.7% | 13.3% | 13.3% | 30.0% | 1.7 |
| 正式推薦 | 30 | 36.7% | 63.3% | 63.3% | 93.3% | 100.0% | 63.3% | 30.0% | 1.8 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中43.3%（無作為10.7%、差+32.6）／P2 平均1.0頭 的中16.7%（無作為10.7%、差+6.0）／P3 平均1.0頭 的中13.3%（無作為10.7%、差+2.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.3%（無作為32.1%、差+31.2）／P2 平均6.0頭 的中93.3%（無作為64.3%、差+29.1）／P3 平均9.63頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.13/40（選択性補正込み）・能力順位 14.58/20（30R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.24/40（選択性補正込み）・能力順位 14.57/20（30R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（11.6%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 4R／的中 13R のうち的中赤字 8R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 26.8%（同じ30Rの実績 50.2%）／券種別 EXACTA 17点 PFS 104.7%／TRIFECTA 40点 PFS 111.5%／TRIO 152点 PFS 32.4%／WIDE 48点 PFS 36.9%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 14.7% 的中赤字 1/2／SOLID 17R PFS 70.5% 的中赤字 7/11／市場ミラーとの差 30R：実績 50.2% − ミラー 49.0% = Δ 1.1pt（95%区間 -37.3〜42.1、最高1R除き -16.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（30R）／組だけ的中（三連単は外れ）3R・着順まで的中 9R／的中 17R のうち的中赤字 10R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 20.2%（同じ30Rの実績 58.6%）／券種別 EXACTA 388点 PFS 61.1%／TRIFECTA 512点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 13R PFS 39.9% 的中赤字 5/6／SOLID 17R PFS 72.9% 的中赤字 5/11／市場ミラーとの差 30R：実績 58.6% − ミラー 34.5% = Δ 24.1pt（95%区間 -9.5〜61.1、最高1R除き 13.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 17／予算で削除 0／予想で除外 24／未生成・券種なし 49／役割馬の行き先 {'PURCHASED': 90}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、30R×3券種）：購入 26／予算で削除 8／予想で除外 26／未生成・券種なし 30／役割馬の行き先 {'PURCHASED': 182, 'BUDGET_COMPRESSED': 107}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 17R、2着が P2 役割 4R）：STATIC 4/13（平均3.23位）／STYLE_COND 6/13（平均3.23位） 救済2・喪失0／MARKET_COND 4/13（平均2.62位） 救済3・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 19R／W外 11R、2着が P2 役割 17R）：STATIC 17/19（平均3.05位）／STYLE_COND 17/19（平均3.16位） 救済0・喪失0／MARKET_COND 17/19（平均2.53位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 11 | 33,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 10 | 17,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 30 | 56,000 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
