# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 20／PAPER PFS 35.4%／正式推薦 PFS 114.6%
- 第一失敗：{'PREDICTION_ROLE_W': 10, 'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_W': 1} |
| KNZ | 2 | 255.7 | 161.3 | {'PREDICTION_ROLE_W': 1, 'NONE': 1} |
| KSM | 8 | 23.3 | 58.9 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 1} |
| MIZ | 9 | 2.9 | 166.4 | {'PREDICTION_ROLE_W': 4, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 29／正式試行 29・発走前送信 29（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 29／Signed FINAL 29／KRS5000 29／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 35.4%／正式推薦 114.6%／実購入なし
5. Learning：RESULT署名検証 21／学習状態保存 21／前Raceの学習状態を結合した正式Race 29（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 20 | 35.0% | 60.0% | 35.0% | 15.0% | 25.0% | 10.0% | 20.0% | 1.35 |
| 正式推薦 | 20 | 30.0% | 50.0% | 50.0% | 85.0% | 100.0% | 50.0% | 20.0% | 1.35 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中35.0%（無作為11.2%、差+23.8）／P2 平均1.0頭 的中15.0%（無作為11.2%、差+3.8）／P3 平均1.0頭 的中25.0%（無作為11.2%、差+13.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為33.5%、差+16.5）／P2 平均6.0頭 的中85.0%（無作為67.0%、差+18.0）／P3 平均9.15頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.7/40（選択性補正込み）・能力順位 13.04/20（20R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.2/40（選択性補正込み）・能力順位 12.5/20（20R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 8R のうち的中赤字 6R／損益分岐の倍率 平均 7.2倍／同じ点数を無作為に選んだ場合の期待PFS 33.8%（同じ20Rの実績 35.4%）／券種別 EXACTA 4点 PFS 0.0%／TRIO 102点 PFS 40.8%／WIDE 36点 PFS 16.4%／WIN 2点 PFS 175.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 45.6% 的中赤字 2/3／SOLID 11R PFS 30.9% 的中赤字 4/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 19R：実績 37.2% − ミラー 68.8% = Δ -31.5pt（95%区間 -75.5〜18.1、最高1R除き -46.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（20R）／組だけ的中（三連単は外れ）0R・着順まで的中 4R／的中 8R のうち的中赤字 4R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 25.1%（同じ20Rの実績 114.6%）／券種別 EXACTA 264点 PFS 70.8%／TRIFECTA 336点 PFS 149.0%／荒れ度（発走前・1番人気オッズ）MID 8R PFS 61.9% 的中赤字 1/3／SOLID 11R PFS 163.3% 的中赤字 3/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 19R：実績 120.6% − ミラー 110.4% = Δ 10.3pt（95%区間 -170.2〜206.4、最高1R除き -62.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 4／予算で削除 0／予想で除外 18／未生成・券種なし 38／役割馬の行き先 {'PURCHASED': 60}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、20R×3券種）：購入 12／予算で削除 4／予想で除外 24／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 120, 'BUDGET_COMPRESSED': 63}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 13R、2着が P2 役割 3R）：STATIC 3/7（平均3.29位）／STYLE_COND 3/7（平均3.29位） 救済0・喪失0／MARKET_COND 2/7（平均4.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 10R、2着が P2 役割 8R）：STATIC 9/10（平均3.4位）／STYLE_COND 9/10（平均3.5位） 救済0・喪失0／MARKET_COND 8/10（平均4.3位） 救済1・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 10 | 30,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 4 | 8,760 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 20 | 44,760 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
