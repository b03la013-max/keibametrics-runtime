# 地方版 2026-12-15 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 36／PAPER PFS 31.7%／正式推薦 PFS 87.5%
- 第一失敗：{'PREDICTION_ROLE_W': 16, 'NONE': 7, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_P2': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KAW | 7 | 19.8 | 40.4 | {'PREDICTION_ROLE_W': 2, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2} |
| KNZ | 7 | 113.1 | 100.7 | {'PREDICTION_ROLE_W': 2, 'NONE': 2, 'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2} |
| KSM | 10 | 20.4 | 47.1 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'NONE': 1} |
| MIZ | 12 | 5.2 | 140.8 | {'PREDICTION_ROLE_W': 6, 'NONE': 3, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 46R／PAPER発走前送信 40／正式試行 40・発走前送信 40（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 40／Signed FINAL 40／KRS5000 40／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 31.7%／正式推薦 87.5%／実購入なし
5. Learning：RESULT署名検証 36／学習状態保存 36／前Raceの学習状態を結合した正式Race 40（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 36 | 30.6% | 55.6% | 30.6% | 19.4% | 19.4% | 5.6% | 16.7% | 1.47 |
| 正式推薦 | 36 | 25.0% | 55.6% | 55.6% | 80.6% | 100.0% | 55.6% | 22.2% | 1.58 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.6%（無作為11.1%、差+19.5）／P2 平均1.0頭 的中19.4%（無作為11.1%、差+8.4）／P3 平均1.0頭 的中19.4%（無作為11.1%、差+8.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中55.6%（無作為33.3%、差+22.3）／P2 平均6.0頭 的中80.6%（無作為66.6%、差+14.0）／P3 平均9.33頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.78/40（選択性補正込み）・能力順位 13.21/20（36R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.13/40（選択性補正込み）・能力順位 13.1/20（36R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（2.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 17R のうち的中赤字 13R／損益分岐の倍率 平均 7.4倍／同じ点数を無作為に選んだ場合の期待PFS 31.8%（同じ36Rの実績 31.7%）／券種別 EXACTA 9点 PFS 0.0%／TRIFECTA 8点 PFS 0.0%／TRIO 184点 PFS 28.8%／WIDE 64点 PFS 44.5%／WIN 3点 PFS 116.7%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 44.7% 的中赤字 2/4／OPEN 2R PFS 45.0% 的中赤字 0/1／SOLID 22R PFS 25.3% 的中赤字 11/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 35R：実績 32.5% − ミラー 53.9% = Δ -21.4pt（95%区間 -48.7〜4.7、最高1R除き -28.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（36R）／組だけ的中（三連単は外れ）1R・着順まで的中 8R／的中 15R のうち的中赤字 8R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 29.8%（同じ36Rの実績 87.5%）／券種別 EXACTA 468点 PFS 73.3%／TRIFECTA 612点 PFS 98.3%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 45.0% 的中赤字 1/3／OPEN 2R PFS 0.0% 的中赤字 0/0／SOLID 22R PFS 120.6% 的中赤字 7/12／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 35R：実績 90.0% − ミラー 69.6% = Δ 20.4pt（95%区間 -89.1〜130.9、最高1R除き -18.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 6／予算で削除 0／予想で除外 35／未生成・券種なし 67／役割馬の行き先 {'PURCHASED': 108}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、36R×3券種）：購入 23／予算で削除 7／予想で除外 42／未生成・券種なし 36／役割馬の行き先 {'PURCHASED': 218, 'BUDGET_COMPRESSED': 118}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 11R／W外 25R、2着が P2 役割 4R）：STATIC 4/11（平均3.64位）／STYLE_COND 4/11（平均3.64位） 救済0・喪失0／MARKET_COND 4/11（平均3.18位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 16R、2着が P2 役割 15R）：STATIC 17/20（平均3.4位）／STYLE_COND 16/20（平均3.4位） 救済0・喪失1／MARKET_COND 18/20（平均3.05位） 救済3・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 16 | 48,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 8 | 14,800 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 5 | 15,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 36 | 77,800 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
