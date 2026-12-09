# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 27／PAPER PFS 27.8%／正式推薦 PFS 120.6%
- 第一失敗：{'NONE': 8, 'CAPITAL_EFFICIENCY': 6, 'PREDICTION_ROLE_W': 7, 'PREDICTION_ROLE_P2': 6}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 163.8 | 88.6 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 1} |
| MIZ | 10 | 15.9 | 168.0 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 4, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 4 | 0.0 | 53.8 | {'PREDICTION_ROLE_W': 1, 'NONE': 1, 'CAPITAL_EFFICIENCY': 2} |
| SON | 10 | 16.9 | 109.6 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 34／正式試行 34・発走前送信 34（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 34／Signed FINAL 34／KRS5000 34／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 27.8%／正式推薦 120.6%／実購入なし
5. Learning：RESULT署名検証 27／学習状態保存 27／前Raceの学習状態を結合した正式Race 34（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 27 | 29.6% | 59.3% | 29.6% | 18.5% | 25.9% | 11.1% | 22.2% | 1.56 |
| 正式推薦 | 27 | 25.9% | 74.1% | 74.1% | 74.1% | 100.0% | 74.1% | 44.4% | 1.67 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中29.6%（無作為9.6%、差+20.0）／P2 平均1.0頭 的中18.5%（無作為9.6%、差+8.9）／P3 平均1.0頭 的中25.9%（無作為9.6%、差+16.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中74.1%（無作為28.9%、差+45.2）／P2 平均6.0頭 的中74.1%（無作為57.8%、差+16.2）／P3 平均10.56頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.07/40（選択性補正込み）・能力順位 13.73/20（27R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.69/40（選択性補正込み）・能力順位 14.08/20（27R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（10.3%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 8.6倍／同じ点数を無作為に選んだ場合の期待PFS 44.6%（同じ27Rの実績 27.8%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 139点 PFS 38.8%／WIDE 40点 PFS 21.8%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 19.9% 的中赤字 3/4／SOLID 4R PFS 73.3% 的中赤字 1/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 25R：実績 32.2% − ミラー 33.5% = Δ -1.3pt（95%区間 -38.8〜39.3、最高1R除き -14.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（27R）／組だけ的中（三連単は外れ）3R・着順まで的中 12R／的中 14R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 33.4%（同じ27Rの実績 120.6%）／券種別 EXACTA 405点 PFS 126.4%／TRIFECTA 1215点 PFS 118.7%／荒れ度（発走前・1番人気オッズ）MID 21R PFS 108.8% 的中赤字 6/12／SOLID 4R PFS 243.1% 的中赤字 0/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 25R：実績 130.3% − ミラー 50.7% = Δ 79.6pt（95%区間 -14.9〜190.3、最高1R除き 47.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 6／予算で削除 0／予想で除外 32／未生成・券種なし 43／役割馬の行き先 {'PURCHASED': 81}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、27R×3券種）：購入 26／予算で削除 3／予想で除外 26／未生成・券種なし 26／役割馬の行き先 {'PURCHASED': 203, 'BUDGET_COMPRESSED': 82}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 19R、2着が P2 役割 1R）：STATIC 1/8（平均3.88位）／STYLE_COND 1/8（平均3.75位） 救済0・喪失0／MARKET_COND 3/7（平均3.43位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 20R／W外 7R、2着が P2 役割 14R）：STATIC 17/20（平均3.65位）／STYLE_COND 17/20（平均3.75位） 救済0・喪失0／MARKET_COND 17/19（平均2.68位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 7 | 42,000 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 6 | 36,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 6 | 22,980 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 27 | 100,980 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
