# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 8／PAPER PFS 63.0%／正式推薦 PFS 45.8%
- 第一失敗：{'NONE': 2, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 4 | 91.3 | 81.2 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 2} |
| SON | 4 | 24.6 | 10.3 | {'PREDICTION_ROLE_P2': 1, 'PREDICTION_ROLE_W': 3} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 12／正式試行 12・発走前送信 12（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 12／Signed FINAL 12／KRS5000 12／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 63.0%／正式推薦 45.8%／実購入なし
5. Learning：RESULT署名検証 8／学習状態保存 8／前Raceの学習状態を結合した正式Race 12（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 8 | 50.0% | 75.0% | 50.0% | 25.0% | 12.5% | 25.0% | 37.5% | 1.88 |
| 正式推薦 | 8 | 50.0% | 62.5% | 62.5% | 87.5% | 100.0% | 87.5% | 50.0% | 1.5 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為10.9%、差+39.1）／P2 平均1.0頭 的中25.0%（無作為10.9%、差+14.1）／P3 平均1.0頭 的中12.5%（無作為10.9%、差+1.6）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中62.5%（無作為32.6%、差+29.9）／P2 平均6.0頭 的中87.5%（無作為65.2%、差+22.3）／P3 平均9.38頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 18.12/40（選択性補正込み）・能力順位 14.86/20（8R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.81/40（選択性補正込み）・能力順位 14.08/20（8R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 600円（9.1%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）3R・着順まで的中 0R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 20.3%（同じ8Rの実績 63.0%）／券種別 EXACTA 5点 PFS 68.0%／TRIFECTA 8点 PFS 0.0%／TRIO 40点 PFS 85.5%／WIDE 12点 PFS 20.0%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 105.0% 的中赤字 0/1／SOLID 3R PFS 57.3% 的中赤字 2/3／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 4R：実績 46.5% − ミラー 118.4% = Δ -71.9pt（95%区間 -174.5〜57.9、最高1R除き -106.7pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（8R）／組だけ的中（三連単は外れ）1R・着順まで的中 4R／的中 6R のうち的中赤字 4R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 15.1%（同じ8Rの実績 45.8%）／券種別 EXACTA 147点 PFS 34.2%／TRIFECTA 333点 PFS 50.9%／荒れ度（発走前・1番人気オッズ）MID 3R PFS 31.8% 的中赤字 2/2／SOLID 3R PFS 50.6% 的中赤字 2/3／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 4R：実績 38.0% − ミラー 5.8% = Δ 32.1pt（95%区間 0.0〜87.1、最高1R除き 4.1pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 4／予算で削除 0／予想で除外 7／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 24}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、8R×3券種）：購入 9／予算で削除 1／予想で除外 6／未生成・券種なし 8／役割馬の行き先 {'PURCHASED': 63, 'BUDGET_COMPRESSED': 12}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 4R、2着が P2 役割 1R）：STATIC 1/4（平均2.25位）／STYLE_COND 1/4（平均2.25位） 救済0・喪失0／MARKET_COND 1/3（平均1.67位） 救済1・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 5R／W外 3R、2着が P2 役割 4R）：STATIC 4/5（平均3.2位）／STYLE_COND 4/5（平均3.2位） 救済0・喪失0／MARKET_COND 2/2（平均1.5位） 救済0・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 4 | 16,130 | RECURRING |
| P1:ROLE_W_MISS | P1 | 3 | 15,530 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 1 | 6,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 8 | 28,130 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
