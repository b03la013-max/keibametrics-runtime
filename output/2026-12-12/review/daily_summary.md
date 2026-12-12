# 地方版 2026-12-12 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 4／PAPER PFS 10.4%／正式推薦 PFS 31.0%
- 第一失敗：{'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KOC | 2 | 20.0 | 8.3 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| SAG | 2 | 0.0 | 53.7 | {'PREDICTION_ROLE_W': 1, 'NONE': 1} |

## 日次自律監査

1. 配送：管理 24R／PAPER発走前送信 8／正式試行 8・発走前送信 8（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 8／Signed FINAL 8／KRS5000 8／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 10.4%／正式推薦 31.0%／実購入なし
5. Learning：RESULT署名検証 4／学習状態保存 4／前Raceの学習状態を結合した正式Race 8（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 4 | 25.0% | 25.0% | 25.0% | 25.0% | 25.0% | 25.0% | 0.0% | 1.5 |
| 正式推薦 | 4 | 25.0% | 50.0% | 50.0% | 75.0% | 100.0% | 50.0% | 25.0% | 1.75 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中25.0%（無作為11.7%、差+13.3）／P2 平均1.0頭 的中25.0%（無作為11.7%、差+13.3）／P3 平均1.0頭 的中25.0%（無作為11.7%、差+13.3）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為35.1%、差+14.9）／P2 平均6.0頭 的中75.0%（無作為70.2%、差+4.8）／P3 平均8.75頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.5/40（選択性補正込み）・能力順位 13.37/20（4R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.53/40（選択性補正込み）・能力順位 12.69/20（4R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（25.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）1R・着順まで的中 0R／的中 1R のうち的中赤字 1R／損益分岐の倍率 平均 12.0倍／同じ点数を無作為に選んだ場合の期待PFS 19.8%（同じ4Rの実績 10.4%）／券種別 EXACTA 6点 PFS 83.3%／TRIFECTA 16点 PFS 0.0%／TRIO 22点 PFS 0.0%／WIDE 4点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 0.0% 的中赤字 0/0／SOLID 2R PFS 15.6% 的中赤字 1/1／市場ミラーとの差 4R：実績 10.4% − ミラー 178.3% = Δ -167.9pt（95%区間 -334.3〜-14.8、最高1R除き -80.3pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（4R）／組だけ的中（三連単は外れ）0R・着順まで的中 1R／的中 2R のうち的中赤字 1R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 22.0%（同じ4Rの実績 31.0%）／券種別 EXACTA 48点 PFS 28.1%／TRIFECTA 72点 PFS 32.9%／荒れ度（発走前・1番人気オッズ）MID 2R PFS 0.0% 的中赤字 0/0／SOLID 2R PFS 62.0% 的中赤字 1/2／市場ミラーとの差 4R：実績 31.0% − ミラー 98.6% = Δ -67.6pt（95%区間 -135.2〜0.0、最高1R除き -90.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、4R×3券種）：購入 1／予算で削除 0／予想で除外 7／未生成・券種なし 4／役割馬の行き先 {'PURCHASED': 12}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、4R×3券種）：購入 3／予算で削除 1／予想で除外 4／未生成・券種なし 4／役割馬の行き先 {'PURCHASED': 24, 'BUDGET_COMPRESSED': 11}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 1R／W外 3R、2着が P2 役割 1R）：STATIC 1/1（平均1.0位）／STYLE_COND 1/1（平均1.0位） 救済0・喪失0／MARKET_COND 0/1（平均2.0位） 救済0・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 2R、2着が P2 役割 2R）：STATIC 2/2（平均1.5位）／STYLE_COND 2/2（平均1.5位） 救済0・喪失0／MARKET_COND 2/2（平均1.5位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P1:HIT_BUT_LOSS | P1 | 1 | 2,500 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 4 | 8,500 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
