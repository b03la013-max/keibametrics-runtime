# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 44／PAPER PFS 46.6%／正式推薦 PFS 83.4%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'NONE': 8, 'CAPITAL_EFFICIENCY': 11, 'PREDICTION_ROLE_P2': 9}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 11 | 12.4 | 63.0 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_P2': 4} |
| KNZ | 11 | 157.7 | 74.1 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 4} |
| KSM | 10 | 20.4 | 47.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |
| MIZ | 12 | 5.2 | 140.8 | {'PREDICTION_ROLE_W': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 46／正式試行 46・発走前送信 46（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 46／Signed FINAL 46／KRS5000 46／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 46.6%／正式推薦 83.4%／実購入なし
5. Learning：RESULT署名検証 44／学習状態保存 44／前Raceの学習状態を結合した正式Race 46（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 44 | 34.1% | 63.6% | 34.1% | 15.9% | 18.2% | 4.5% | 15.9% | 1.5 |
| 正式推薦 | 44 | 27.3% | 63.6% | 63.6% | 75.0% | 100.0% | 63.6% | 22.7% | 1.59 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中34.1%（無作為10.7%、差+23.4）／P2 平均1.0頭 的中15.9%（無作為10.7%、差+5.2）／P3 平均1.0頭 的中18.2%（無作為10.7%、差+7.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中63.6%（無作為32.1%、差+31.5）／P2 平均6.0頭 的中75.0%（無作為64.2%、差+10.8）／P3 平均9.73頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.09/40（選択性補正込み）・能力順位 13.45/20（44R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.03/40（選択性補正込み）・能力順位 13.42/20（44R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（1.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）7R・着順まで的中 0R／的中 18R のうち的中赤字 13R／損益分岐の倍率 平均 7.4倍／同じ点数を無作為に選んだ場合の期待PFS 30.9%（同じ44Rの実績 46.6%）／券種別 EXACTA 11点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 226点 PFS 45.0%／WIDE 78点 PFS 60.5%／WIN 4点 PFS 87.5%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 30.4% 的中赤字 2/4／OPEN 2R PFS 45.0% 的中赤字 0/1／SOLID 25R PFS 59.0% 的中赤字 11/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 43R：実績 47.7% − ミラー 59.1% = Δ -11.4pt（95%区間 -51.5〜43.8、最高1R除き -33.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（44R）／組だけ的中（三連単は外れ）1R・着順まで的中 10R／的中 19R のうち的中赤字 11R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 27.2%（同じ44Rの実績 83.4%）／券種別 EXACTA 568点 PFS 69.5%／TRIFECTA 752点 PFS 93.9%／荒れ度（発走前・1番人気オッズ）MID 16R PFS 58.5% 的中赤字 3/6／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 25R PFS 109.4% 的中赤字 8/13／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 43R：実績 85.3% − ミラー 83.7% = Δ 1.6pt（95%区間 -84.0〜90.4、最高1R除き -29.9pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、44R×3券種）：購入 7／予算で削除 0／予想で除外 43／未生成・券種なし 82／役割馬の行き先 {'PURCHASED': 132}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、44R×3券種）：購入 29／予算で削除 10／予想で除外 50／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 265, 'BUDGET_COMPRESSED': 163}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 29R、2着が P2 役割 4R）：STATIC 4/15（平均3.73位）／STYLE_COND 4/15（平均3.73位） 救済0・喪失0／MARKET_COND 6/15（平均3.07位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 28R／W外 16R、2着が P2 役割 19R）：STATIC 23/28（平均3.89位）／STYLE_COND 22/28（平均3.82位） 救済0・喪失1／MARKET_COND 25/28（平均2.89位） 救済5・喪失3

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 11 | 18,070 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 9 | 27,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 44 | 93,070 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
