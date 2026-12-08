# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 8／PAPER PFS 14.1%／正式推薦 PFS 82.8%
- 第一失敗：{'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 7 | 16.1 | 68.3 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4} |
| NGY | 1 | 0.0 | 184.2 | {'NONE': 1} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 15／正式試行 15・発走前送信 15（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 15／Signed FINAL 15／KRS5000 15／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 14.1%／正式推薦 82.8%／実購入なし
5. Learning：RESULT署名検証 8／学習状態保存 8／前Raceの学習状態を結合した正式Race 15（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 8 | 25.0% | 62.5% | 25.0% | 25.0% | 12.5% | 0.0% | 25.0% | 1.38 |
| 正式推薦 | 8 | 0.0% | 50.0% | 50.0% | 100.0% | 100.0% | 75.0% | 75.0% | 1.75 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中25.0%（無作為9.4%、差+15.6）／P2 平均1.0頭 的中25.0%（無作為9.4%、差+15.6）／P3 平均1.0頭 的中12.5%（無作為9.4%、差+3.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為28.3%、差+21.7）／P2 平均6.0頭 的中100.0%（無作為56.7%、差+43.3）／P3 平均10.75頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.25/40（選択性補正込み）・能力順位 13.7/20（8R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.54/40（選択性補正込み）・能力順位 14.37/20（8R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 7.0倍／同じ点数を無作為に選んだ場合の期待PFS 54.0%（同じ8Rの実績 14.1%）／券種別 TRIO 40点 PFS 12.2%／WIDE 16点 PFS 18.8%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 0.0% 的中赤字 0/0／SOLID 3R PFS 18.1% 的中赤字 1/1／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 7R：実績 7.8% − ミラー 41.8% = Δ -34.1pt（95%区間 -76.7〜0.8、最高1R除き -40.2pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（8R）／組だけ的中（三連単は外れ）0R・着順まで的中 6R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 42.7%（同じ8Rの実績 82.8%）／券種別 EXACTA 138点 PFS 32.4%／TRIFECTA 342点 PFS 103.1%／荒れ度（発走前・1番人気オッズ）MID 4R PFS 108.0% 的中赤字 2/3／SOLID 3R PFS 72.7% 的中赤字 1/2／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 7R：実績 92.9% − ミラー 101.7% = Δ -8.8pt（95%区間 -26.4〜0.0、最高1R除き 0.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 2／予算で削除 0／予想で除外 6／未生成・券種なし 16／役割馬の行き先 {'PURCHASED': 24}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 11／予算で削除 0／予想で除外 5／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 62, 'BUDGET_COMPRESSED': 24}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 2R／W外 6R、2着が P2 役割 1R）：STATIC 1/2（平均2.5位）／STYLE_COND 1/2（平均2.0位） 救済0・喪失0／MARKET_COND 1/2（平均1.5位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 4R、2着が P2 役割 4R）：STATIC 4/4（平均2.25位）／STYLE_COND 4/4（平均2.0位） 救済0・喪失0／MARKET_COND 3/3（平均2.0位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 4 | 16,670 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 15,290 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 8 | 28,670 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
