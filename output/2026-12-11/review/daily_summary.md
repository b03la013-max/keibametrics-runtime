# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 27／PAPER PFS 21.2%／正式推薦 PFS 191.7%
- 第一失敗：{'PREDICTION_ROLE_W': 13, 'CAPITAL_EFFICIENCY': 7, 'NONE': 5, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 4 | 31.6 | 90.5 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1} |
| KNZ | 4 | 42.4 | 72.2 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 3} |
| NGY | 8 | 11.2 | 136.0 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 5} |
| SON | 11 | 16.4 | 312.6 | {'PREDICTION_ROLE_W': 6, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 33／正式試行 33・発走前送信 33（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 33／Signed FINAL 33／KRS5000 33／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 21.2%／正式推薦 191.7%／実購入なし
5. Learning：RESULT署名検証 27／学習状態保存 27／前Raceの学習状態を結合した正式Race 33（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 27 | 29.6% | 59.3% | 29.6% | 33.3% | 7.4% | 7.4% | 14.8% | 1.63 |
| 正式推薦 | 27 | 33.3% | 51.9% | 51.9% | 88.9% | 100.0% | 51.9% | 29.6% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.6%（無作為10.5%、差+19.2）／P2 平均1.0頭 的中33.3%（無作為10.5%、差+22.9）／P3 平均1.0頭 的中7.4%（無作為10.5%、差-3.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中51.9%（無作為31.4%、差+20.5）／P2 平均6.0頭 的中88.9%（無作為62.7%、差+26.2）／P3 平均9.81頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.63/40（選択性補正込み）・能力順位 14.23/20（27R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.03/40（選択性補正込み）・能力順位 14.02/20（27R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（10.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）4R・着順まで的中 0R／的中 12R のうち的中赤字 11R／損益分岐の倍率 平均 8.7倍／同じ点数を無作為に選んだ場合の期待PFS 37.4%（同じ27Rの実績 21.2%）／券種別 EXACTA 16点 PFS 25.6%／TRIFECTA 32点 PFS 0.0%／TRIO 142点 PFS 9.8%／WIDE 42点 PFS 75.5%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 7.1% 的中赤字 2/2／SOLID 14R PFS 34.3% 的中赤字 9/10／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 26R：実績 22.8% − ミラー 38.1% = Δ -15.3pt（95%区間 -45.8〜12.2、最高1R除き -21.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（27R）／組だけ的中（三連単は外れ）1R・着順まで的中 8R／的中 12R のうち的中赤字 7R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 60.8%（同じ27Rの実績 191.7%）／券種別 EXACTA 324点 PFS 153.1%／TRIFECTA 486点 PFS 217.5%／荒れ度（発走前・1番人気オッズ）MID 12R PFS 27.5% 的中赤字 2/3／SOLID 14R PFS 346.2% 的中赤字 5/9／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 26R：実績 199.1% − ミラー 61.2% = Δ 137.9pt（95%区間 -47.4〜456.1、最高1R除き 8.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 5／予算で削除 0／予想で除外 32／未生成・券種なし 44／役割馬の行き先 {'PURCHASED': 81}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 20／予算で削除 6／予想で除外 30／未生成・券種なし 25／役割馬の行き先 {'BUDGET_COMPRESSED': 103, 'PURCHASED': 162}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 19R、2着が P2 役割 4R）：STATIC 4/8（平均3.0位）／STYLE_COND 4/8（平均2.75位） 救済0・喪失0／MARKET_COND 4/8（平均3.12位） 救済2・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 14R／W外 13R、2着が P2 役割 12R）：STATIC 13/14（平均2.79位）／STYLE_COND 13/14（平均2.93位） 救済0・喪失0／MARKET_COND 13/14（平均3.21位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 13 | 39,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 7 | 13,760 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 27 | 58,760 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 3 | 5,810 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
