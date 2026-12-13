# 地方版 2026-12-13 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 8／PAPER PFS 49.2%／正式推薦 PFS 20.2%
- 第一失敗：{'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 1}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KNZ | 4 | 56.5 | 15.8 | {'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_W': 2} |
| KOC | 2 | 74.3 | 0.0 | {'PREDICTION_ROLE_W': 2} |
| SAG | 2 | 0.0 | 49.2 | {'PREDICTION_ROLE_P2': 1, 'CAPITAL_EFFICIENCY': 1} |

## 日次自律監査

1. 配送：管理 32R／PAPER発走前送信 13／正式試行 13・発走前送信 13（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 13／Signed FINAL 13／KRS5000 13／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 49.2%／正式推薦 20.2%／実購入なし
5. Learning：RESULT署名検証 8／学習状態保存 8／前Raceの学習状態を結合した正式Race 13（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 8 | 62.5% | 62.5% | 62.5% | 37.5% | 25.0% | 25.0% | 37.5% | 1.88 |
| 正式推薦 | 8 | 25.0% | 50.0% | 50.0% | 87.5% | 100.0% | 50.0% | 25.0% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中62.5%（無作為11.5%、差+51.0）／P2 平均1.0頭 的中37.5%（無作為11.5%、差+26.0）／P3 平均1.0頭 的中25.0%（無作為11.5%、差+13.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中50.0%（無作為34.6%、差+15.4）／P2 平均6.0頭 的中87.5%（無作為69.3%、差+18.2）／P3 平均8.88頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 21.12/40（選択性補正込み）・能力順位 14.74/20（8R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 11.96/40（選択性補正込み）・能力順位 12.97/20（8R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（16.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）1R・着順まで的中 2R／的中 3R のうち的中赤字 1R／損益分岐の倍率 平均 9.2倍／同じ点数を無作為に選んだ場合の期待PFS 44.8%（同じ8Rの実績 49.2%）／券種別 EXACTA 6点 PFS 93.3%／TRIFECTA 16点 PFS 83.8%／TRIO 40点 PFS 37.2%／WIDE 12点 PFS 20.8%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 49.5% 的中赤字 0/1／SOLID 5R PFS 49.1% 的中赤字 1/2／市場ミラーとの差 8R：実績 49.2% − ミラー 37.0% = Δ 12.2pt（95%区間 -15.8〜33.6、最高1R除き 0.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（8R）／組だけ的中（三連単は外れ）0R・着順まで的中 2R／的中 3R のうち的中赤字 3R／損益分岐の倍率 平均 30.0倍／同じ点数を無作為に選んだ場合の期待PFS 19.2%（同じ8Rの実績 20.2%）／券種別 EXACTA 103点 PFS 34.1%／TRIFECTA 137点 PFS 9.8%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 32.8% 的中赤字 1/1／SOLID 5R PFS 12.7% 的中赤字 2/2／市場ミラーとの差 8R：実績 20.2% − ミラー 37.0% = Δ -16.8pt（95%区間 -66.4〜26.4、最高1R除き -33.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 7／予算で削除 0／予想で除外 5／未生成・券種なし 12／役割馬の行き先 {'PURCHASED': 24}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 5／予算で削除 1／予想で除外 10／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 48, 'BUDGET_COMPRESSED': 23}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 3R、2着が P2 役割 3R）：STATIC 3/5（平均2.4位）／STYLE_COND 3/5（平均2.4位） 救済0・喪失0／MARKET_COND 0/5（平均3.0位） 救済0・喪失3
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 4R、2着が P2 役割 3R）：STATIC 3/4（平均3.5位）／STYLE_COND 3/4（平均3.75位） 救済0・喪失0／MARKET_COND 4/4（平均3.0位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 4 | 12,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 4,150 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 3,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 8 | 19,150 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
