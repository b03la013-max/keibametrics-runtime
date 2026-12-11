# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 45／PAPER PFS 34.8%／正式推薦 PFS 145.7%
- 第一失敗：{'PREDICTION_ROLE_W': 19, 'CAPITAL_EFFICIENCY': 12, 'NONE': 9, 'PREDICTION_ROLE_P2': 4, 'TICKET_SELECTION': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 11 | 26.1 | 39.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 2} |
| KNZ | 10 | 64.5 | 131.1 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 1} |
| NGY | 12 | 17.4 | 91.7 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 7, 'TICKET_SELECTION': 1} |
| SON | 12 | 26.6 | 309.4 | {'PREDICTION_ROLE_W': 6, 'NONE': 2, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 47／正式試行 47・発走前送信 47（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 47／Signed FINAL 47／KRS5000 47／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 34.8%／正式推薦 145.7%／実購入なし
5. Learning：RESULT署名検証 45／学習状態保存 45／前Raceの学習状態を結合した正式Race 47（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 45 | 33.3% | 66.7% | 33.3% | 26.7% | 13.3% | 13.3% | 24.4% | 1.71 |
| 正式推薦 | 45 | 37.8% | 57.8% | 57.8% | 86.7% | 100.0% | 57.8% | 31.1% | 1.71 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.2%、差+23.1）／P2 平均1.0頭 的中26.7%（無作為10.2%、差+16.5）／P3 平均1.0頭 的中13.3%（無作為10.2%、差+3.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中57.8%（無作為30.7%、差+27.1）／P2 平均6.0頭 的中86.7%（無作為61.4%、差+25.3）／P3 平均10.07頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.53/40（選択性補正込み）・能力順位 14.51/20（45R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.62/40（選択性補正込み）・能力順位 14.14/20（45R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 4,200円（10.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）9R・着順まで的中 2R／的中 20R のうち的中赤字 16R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 31.0%（同じ45Rの実績 34.2%）／券種別 EXACTA 27点 PFS 56.3%／TRIFECTA 56点 PFS 53.0%／TRIO 236点 PFS 20.7%（返還 500円・1R、返還後の有効投資 23,100円で PFS 21.1%）／WIDE 70点 PFS 56.0%（返還 200円・1R、返還後の有効投資 6,800円で PFS 57.6%）／WIN 3点 PFS 40.0%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 17.7% 的中赤字 4/5／SOLID 22R PFS 50.4% 的中赤字 12/15／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 44R：実績 35.7% − ミラー 68.3% = Δ -32.6pt（95%区間 -86.6〜15.1、最高1R除き -45.4pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（45R）／組だけ的中（三連単は外れ）1R・着順まで的中 14R／的中 21R のうち的中赤字 12R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 43.7%（同じ45Rの実績 145.7%）／券種別 EXACTA 544点 PFS 106.0%／TRIFECTA 806点 PFS 172.6%／荒れ度（発走前・1番人気オッズ）MID 22R PFS 46.1% 的中赤字 2/5／SOLID 22R PFS 252.0% 的中赤字 10/16／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 44R：実績 149.0% − ミラー 57.7% = Δ 91.3pt（95%区間 -30.8〜290.4、最高1R除き 15.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 18／予算で削除 0／予想で除外 44／未生成・券種なし 73／役割馬の行き先 {'PURCHASED': 135}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、45R×3券種）：購入 35／予算で削除 12／予想で除外 46／未生成・券種なし 42／役割馬の行き先 {'BUDGET_COMPRESSED': 183, 'PURCHASED': 270}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 15R／W外 30R、2着が P2 役割 5R）：STATIC 5/15（平均3.33位）／STYLE_COND 5/15（平均3.2位） 救済0・喪失0／MARKET_COND 8/15（平均3.27位） 救済5・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 26R／W外 19R、2着が P2 役割 22R）：STATIC 23/26（平均3.12位）／STYLE_COND 23/26（平均3.23位） 救済0・喪失0／MARKET_COND 24/26（平均3.04位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 19 | 57,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 12 | 25,170 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 12,000 | RECURRING |
| P1:HEAD_LOCAL_P2_CONVERSION | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 45 | 97,170 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
