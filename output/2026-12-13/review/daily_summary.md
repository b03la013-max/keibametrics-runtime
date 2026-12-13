# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 27／PAPER PFS 54.1%／正式推薦 PFS 64.4%
- 第一失敗：{'CAPITAL_EFFICIENCY': 9, 'PREDICTION_ROLE_W': 9, 'NONE': 7, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 9 | 61.8 | 75.6 | {'CAPITAL_EFFICIENCY': 5, 'PREDICTION_ROLE_W': 2, 'NONE': 2} |
| KOC | 9 | 81.2 | 19.5 | {'PREDICTION_ROLE_W': 5, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'NONE': 1} |
| SAG | 9 | 16.9 | 98.1 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 2, 'NONE': 4, 'PREDICTION_ROLE_W': 2} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 31／正式試行 31・発走前送信 31（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 31／Signed FINAL 31／KRS5000 31／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 54.1%／正式推薦 64.4%／実購入なし
5. Learning：RESULT署名検証 27／学習状態保存 27／前Raceの学習状態を結合した正式Race 31（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '300R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 27 | 48.1% | 66.7% | 48.1% | 18.5% | 11.1% | 14.8% | 33.3% | 1.74 |
| 正式推薦 | 27 | 40.7% | 66.7% | 66.7% | 92.6% | 100.0% | 66.7% | 33.3% | 1.78 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中48.1%（無作為10.9%、差+37.3）／P2 平均1.0頭 的中18.5%（無作為10.9%、差+7.6）／P3 平均1.0頭 的中11.1%（無作為10.9%、差+0.2）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為32.7%、差+34.0）／P2 平均6.0頭 的中92.6%（無作為65.3%、差+27.3）／P3 平均9.44頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.78/40（選択性補正込み）・能力順位 14.69/20（27R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.25/40（選択性補正込み）・能力順位 14.5/20（27R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 3,000円（12.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 4R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 27.9%（同じ27Rの実績 54.1%）／券種別 EXACTA 17点 PFS 104.7%／TRIFECTA 40点 PFS 111.5%／TRIO 135点 PFS 36.5%／WIDE 42点 PFS 36.7%／WIN 1点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 17.7% 的中赤字 1/2／SOLID 16R PFS 72.2% 的中赤字 6/10／市場ミラーとの差 27R：実績 54.1% − ミラー 53.8% = Δ 0.3pt（95%区間 -42.5〜44.4、最高1R除き -18.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（27R）／組だけ的中（三連単は外れ）2R・着順まで的中 9R／的中 16R のうち的中赤字 9R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 19.7%（同じ27Rの実績 64.4%）／券種別 EXACTA 351点 PFS 65.8%／TRIFECTA 459点 PFS 63.3%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 45.3% 的中赤字 4/5／SOLID 16R PFS 77.5% 的中赤字 5/11／市場ミラーとの差 27R：実績 64.4% − ミラー 37.5% = Δ 26.9pt（95%区間 -9.7〜66.7、最高1R除き 15.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 17／予算で削除 0／予想で除外 21／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 81}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 25／予算で削除 7／予想で除外 22／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 164, 'BUDGET_COMPRESSED': 91}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 13R／W外 14R、2着が P2 役割 4R）：STATIC 4/13（平均3.23位）／STYLE_COND 6/13（平均3.23位） 救済2・喪失0／MARKET_COND 4/13（平均2.62位） 救済3・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 9R、2着が P2 役割 16R）：STATIC 16/18（平均3.11位）／STYLE_COND 16/18（平均3.22位） 救済0・喪失0／MARKET_COND 16/18（平均2.61位） 救済2・喪失2

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 9 | 27,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 9 | 14,600 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 27 | 47,600 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
