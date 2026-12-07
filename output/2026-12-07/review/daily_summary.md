# 地方版 2026-12-07 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 13／PAPER PFS 55.1%／正式推薦 PFS 20.5%
- 第一失敗：{'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 5}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 1 | 0.0 | 0.0 | {'PREDICTION_ROLE_P2': 1} |
| MIZ | 8 | 77.3 | 25.1 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 3, 'CAPITAL_EFFICIENCY': 3} |
| NGY | 2 | 0.0 | 11.1 | {'PREDICTION_ROLE_W': 1, 'CAPITAL_EFFICIENCY': 1} |
| SAG | 2 | 40.9 | 21.5 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 21／正式試行 21・発走前送信 21（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 21／Signed FINAL 21／KRS5000 21／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 55.1%／正式推薦 20.5%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 21（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 13 | 30.8% | 69.2% | 30.8% | 7.7% | 23.1% | 7.7% | 23.1% | 1.69 |
| 正式推薦 | 13 | 38.5% | 69.2% | 69.2% | 69.2% | 100.0% | 76.9% | 30.8% | 1.46 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.8%（無作為9.6%、差+21.1）／P2 平均1.0頭 的中7.7%（無作為9.6%、差-1.9）／P3 平均1.0頭 的中23.1%（無作為9.6%、差+13.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中69.2%（無作為28.9%、差+40.4）／P2 平均6.0頭 的中69.2%（無作為57.7%、差+11.5）／P3 平均10.46頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 13.77/40（選択性補正込み）・能力順位 14.42/20（13R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.55/40（選択性補正込み）・能力順位 13.86/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（10.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 4R のうち的中赤字 2R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 87.2%（同じ13Rの実績 55.1%）／券種別 EXACTA 6点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 67点 PFS 72.4%／WIDE 22点 PFS 57.7%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 27.7% 的中赤字 1/1／SOLID 8R PFS 71.5% 的中赤字 1/3／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 12R：実績 58.8% − ミラー 167.9% = Δ -109.0pt（95%区間 -411.8〜75.4、最高1R除き -174.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）2R・着順まで的中 4R／的中 6R のうち的中赤字 6R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 70.2%（同じ13Rの実績 20.5%）／券種別 EXACTA 213点 PFS 12.1%／TRIFECTA 567点 PFS 23.6%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 21.6% 的中赤字 1/1／SOLID 8R PFS 22.5% 的中赤字 5/5／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 12R：実績 22.2% − ミラー 43.2% = Δ -21.0pt（95%区間 -96.9〜30.1、最高1R除き -31.7pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 3／予算で削除 0／予想で除外 14／未生成・券種なし 22／役割馬の行き先 {'PURCHASED': 39}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 9／予算で削除 2／予想で除外 15／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 96, 'BUDGET_COMPRESSED': 40}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 9R、2着が P2 役割 0R）：STATIC 0/4（平均3.0位）／STYLE_COND 0/4（平均3.0位） 救済0・喪失0／MARKET_COND 3/4（平均2.5位） 救済3・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 9R／W外 4R、2着が P2 役割 5R）：STATIC 7/9（平均3.89位）／STYLE_COND 6/9（平均3.89位） 救済0・喪失1／MARKET_COND 7/8（平均2.12位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 6 | 20,030 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 18,240 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 13 | 62,030 | RECURRING |
| P2:INDEX_OBSERVATION_COVERAGE | P2 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
