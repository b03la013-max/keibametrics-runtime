# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 27／PAPER PFS 45.1%／正式推薦 PFS 86.5%
- 第一失敗：{'PREDICTION_ROLE_W': 9, 'CAPITAL_EFFICIENCY': 10, 'PREDICTION_ROLE_P2': 4, 'NONE': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 5 | 7.7 | 13.7 | {'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 2} |
| KNZ | 5 | 104.1 | 13.3 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 1} |
| MIZ | 12 | 51.3 | 162.6 | {'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_W': 5, 'NONE': 3} |
| NGY | 5 | 0.0 | 49.9 | {'NONE': 1, 'PREDICTION_ROLE_P2': 3, 'PREDICTION_ROLE_W': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 33／正式試行 33・発走前送信 33（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 33／Signed FINAL 33／KRS5000 33／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 45.1%／正式推薦 86.5%／実購入なし
5. Learning：RESULT署名検証 27／学習状態保存 27／前Raceの学習状態を結合した正式Race 33（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 27 | 33.3% | 63.0% | 33.3% | 18.5% | 18.5% | 18.5% | 25.9% | 1.41 |
| 正式推薦 | 27 | 29.6% | 66.7% | 66.7% | 77.8% | 100.0% | 85.2% | 51.9% | 1.74 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.0%、差+23.3）／P2 平均1.0頭 的中18.5%（無作為10.0%、差+8.5）／P3 平均1.0頭 的中18.5%（無作為10.0%、差+8.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為30.1%、差+36.5）／P2 平均6.0頭 的中77.8%（無作為60.3%、差+17.5）／P3 平均10.26頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.81/40（選択性補正込み）・能力順位 13.68/20（27R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.75/40（選択性補正込み）・能力順位 14.45/20（27R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（10.4%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 1R／的中 10R のうち的中赤字 8R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 48.5%（同じ27Rの実績 45.1%）／券種別 EXACTA 14点 PFS 42.9%／TRIFECTA 32点 PFS 39.7%／TRIO 139点 PFS 36.8%／WIDE 44点 PFS 72.3%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 46.0% 的中赤字 0/1／OPEN 1R PFS 344.4% 的中赤字 0/1／SOLID 15R PFS 25.3% 的中赤字 7/7／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 26R：実績 44.7% − ミラー 54.8% = Δ -10.1pt（95%区間 -52.5〜39.4、最高1R除き -24.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（27R）／組だけ的中（三連単は外れ）5R・着順まで的中 14R／的中 18R のうち的中赤字 13R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 40.1%（同じ27Rの実績 86.5%）／券種別 EXACTA 471点 PFS 71.8%／TRIFECTA 1149点 PFS 92.5%／荒れ度（発走前・1番人気オッズ）MID 10R PFS 75.9% 的中赤字 5/7／OPEN 1R PFS 450.2% 的中赤字 0/1／SOLID 15R PFS 74.3% 的中赤字 7/9／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 26R：実績 89.4% − ミラー 141.1% = Δ -51.8pt（95%区間 -171.7〜27.6、最高1R除き -53.8pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 9／予算で削除 0／予想で除外 27／未生成・券種なし 45／役割馬の行き先 {'PURCHASED': 81}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 31／予算で削除 5／予想で除外 20／未生成・券種なし 25／役割馬の行き先 {'PURCHASED': 203, 'BUDGET_COMPRESSED': 74}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 18R、2着が P2 役割 3R）：STATIC 3/9（平均3.78位）／STYLE_COND 2/9（平均3.78位） 救済0・喪失1／MARKET_COND 4/9（平均1.89位） 救済3・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 18R／W外 9R、2着が P2 役割 14R）：STATIC 15/18（平均3.67位）／STYLE_COND 15/18（平均3.67位） 救済0・喪失0／MARKET_COND 16/17（平均2.47位） 救済3・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 13 | 54,370 | RECURRING |
| P1:ROLE_W_MISS | P1 | 9 | 39,900 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 27 | 108,370 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
