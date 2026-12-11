# 地方版 2026-12-11 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 13／PAPER PFS 18.3%／正式推薦 PFS 331.3%
- 第一失敗：{'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 6, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| NGY | 5 | 18.3 | 173.8 | {'NONE': 1, 'CAPITAL_EFFICIENCY': 1, 'PREDICTION_ROLE_W': 3} |
| SON | 8 | 18.3 | 429.8 | {'PREDICTION_ROLE_W': 3, 'NONE': 1, 'PREDICTION_ROLE_P2': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 20／正式試行 20・発走前送信 20（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 20／Signed FINAL 20／KRS5000 20／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 18.3%／正式推薦 331.3%／実購入なし
5. Learning：RESULT署名検証 13／学習状態保存 13／前Raceの学習状態を結合した正式Race 20（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 13 | 30.8% | 61.5% | 30.8% | 23.1% | 0.0% | 7.7% | 0.0% | 1.46 |
| 正式推薦 | 13 | 30.8% | 53.8% | 53.8% | 84.6% | 100.0% | 53.8% | 23.1% | 1.69 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中30.8%（無作為9.8%、差+20.9）／P2 平均1.0頭 的中23.1%（無作為9.8%、差+13.2）／P3 平均1.0頭 的中0.0%（無作為9.8%、差-9.8）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中53.8%（無作為29.5%、差+24.3）／P2 平均6.0頭 的中84.6%（無作為59.1%、差+25.5）／P3 平均10.31頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.69/40（選択性補正込み）・能力順位 14.19/20（13R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.7/40（選択性補正込み）・能力順位 14.4/20（13R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（10.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）0R・着順まで的中 0R／的中 4R のうち的中赤字 3R／損益分岐の倍率 平均 8.5倍／同じ点数を無作為に選んだ場合の期待PFS 27.4%（同じ13Rの実績 18.3%）／券種別 EXACTA 10点 PFS 0.0%／TRIFECTA 16点 PFS 0.0%／TRIO 65点 PFS 0.0%／WIDE 18点 PFS 112.8%／WIN 2点 PFS 0.0%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 0.0% 的中赤字 0/0／SOLID 8R PFS 30.8% 的中赤字 3/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 12R：実績 21.4% − ミラー 56.7% = Δ -35.4pt（95%区間 -88.9〜20.0、最高1R除き -51.1pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（13R）／組だけ的中（三連単は外れ）0R・着順まで的中 3R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 53.0%（同じ13Rの実績 331.3%）／券種別 EXACTA 156点 PFS 280.4%／TRIFECTA 234点 PFS 365.3%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 15.1% 的中赤字 1/1／SOLID 8R PFS 530.9% 的中赤字 2/4／UNKNOWN 1R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 12R：実績 358.9% − ミラー 89.1% = Δ 269.9pt（95%区間 -134.7〜910.0、最高1R除き -12.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 0／予算で削除 0／予想で除外 19／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 39}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、13R×3券種）：購入 8／予算で削除 3／予想で除外 16／未生成・券種なし 12／役割馬の行き先 {'BUDGET_COMPRESSED': 56, 'PURCHASED': 78}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 9R、2着が P2 役割 1R）：STATIC 1/4（平均4.5位）／STYLE_COND 1/4（平均4.0位） 救済0・喪失0／MARKET_COND 3/4（平均3.25位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 7R／W外 6R、2着が P2 役割 5R）：STATIC 6/7（平均3.57位）／STYLE_COND 6/7（平均3.57位） 救済0・喪失0／MARKET_COND 6/7（平均3.29位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 6 | 18,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 5,270 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 13 | 29,270 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
