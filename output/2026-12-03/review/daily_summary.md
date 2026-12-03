# 地方版 2026-12-03 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 16／PAPER PFS 80.8%／正式推薦 PFS 47.9%
- 第一失敗：{'NONE': 4, 'CAPITAL_EFFICIENCY': 4, 'PREDICTION_ROLE_P2': 4, 'PREDICTION_ROLE_W': 4}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| KSM | 8 | 131.8 | 77.5 | {'NONE': 4, 'CAPITAL_EFFICIENCY': 2, 'PREDICTION_ROLE_P2': 2} |
| SON | 8 | 29.1 | 18.3 | {'PREDICTION_ROLE_P2': 2, 'PREDICTION_ROLE_W': 4, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 36R／PAPER発走前送信 21／正式試行 21・発走前送信 21（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 21／Signed FINAL 21／KRS5000 21／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 80.8%／正式推薦 47.9%／実購入なし
5. Learning：RESULT署名検証 16／学習状態保存 16／前Raceの学習状態を結合した正式Race 21（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 16 | 50.0% | 75.0% | 50.0% | 25.0% | 18.8% | 18.8% | 31.2% | 1.62 |
| 正式推薦 | 16 | 62.5% | 75.0% | 75.0% | 75.0% | 100.0% | 93.8% | 43.8% | 1.56 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中50.0%（無作為10.3%、差+39.7）／P2 平均1.0頭 的中25.0%（無作為10.3%、差+14.7）／P3 平均1.0頭 的中18.8%（無作為10.3%、差+8.4）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中75.0%（無作為31.0%、差+44.0）／P2 平均6.0頭 的中75.0%（無作為62.1%、差+12.9）／P3 平均9.88頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 16.94/40（選択性補正込み）・能力順位 14.09/20（16R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.3/40（選択性補正込み）・能力順位 13.93/20（16R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（9.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）5R・着順まで的中 0R／的中 9R のうち的中赤字 5R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 47.1%（同じ16Rの実績 80.8%）／券種別 EXACTA 8点 PFS 173.8%／TRIFECTA 16点 PFS 0.0%／TRIO 80点 PFS 102.5%／WIDE 26点 PFS 32.3%／WIN 1点 PFS 160.0%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 57.2% 的中赤字 1/2／SOLID 8R PFS 108.1% 的中赤字 3/6／UNKNOWN 2R PFS 9.3% 的中赤字 1/1／市場ミラーとの差 12R：実績 79.9% − ミラー 92.5% = Δ -12.6pt（95%区間 -111.0〜131.0、最高1R除き -56.8pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（16R）／組だけ的中（三連単は外れ）2R・着順まで的中 7R／的中 11R のうち的中赤字 7R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 26.1%（同じ16Rの実績 47.9%）／券種別 EXACTA 291点 PFS 42.8%／TRIFECTA 669点 PFS 50.1%／荒れ度（発走前・1番人気オッズ）MID 6R PFS 30.5% 的中赤字 4/4／SOLID 8R PFS 58.0% 的中赤字 3/6／UNKNOWN 2R PFS 59.4% 的中赤字 0/1／市場ミラーとの差 12R：実績 46.0% − ミラー 36.6% = Δ 9.4pt（95%区間 -20.1〜44.2、最高1R除き -0.3pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 7／予算で削除 0／予想で除外 14／未生成・券種なし 27／役割馬の行き先 {'PURCHASED': 48}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、16R×3券種）：購入 17／予算で削除 3／予想で除外 13／未生成・券種なし 15／役割馬の行き先 {'PURCHASED': 125, 'BUDGET_COMPRESSED': 33}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 8R／W外 8R、2着が P2 役割 3R）：STATIC 3/8（平均2.62位）／STYLE_COND 3/8（平均2.75位） 救済0・喪失0／MARKET_COND 2/7（平均1.86位） 救済1・喪失2
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 4R、2着が P2 役割 8R）：STATIC 9/12（平均4.0位）／STYLE_COND 9/12（平均4.08位） 救済0・喪失0／MARKET_COND 9/9（平均2.67位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 7 | 27,830 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 4 | 24,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 18,710 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 16 | 57,830 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
