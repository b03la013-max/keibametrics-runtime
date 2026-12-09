# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 37／PAPER PFS 24.4%／正式推薦 PFS 93.1%
- 第一失敗：{'NONE': 9, 'CAPITAL_EFFICIENCY': 8, 'PREDICTION_ROLE_W': 13, 'PREDICTION_ROLE_P2': 7}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 6 | 106.2 | 55.5 | {'NONE': 2, 'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 1} |
| MIZ | 12 | 13.5 | 140.0 | {'PREDICTION_ROLE_W': 3, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 1, 'NONE': 3} |
| NGY | 7 | 0.0 | 48.1 | {'PREDICTION_ROLE_W': 3, 'NONE': 2, 'CAPITAL_EFFICIENCY': 2} |
| SON | 12 | 14.4 | 91.3 | {'PREDICTION_ROLE_P2': 2, 'NONE': 2, 'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 41／正式試行 41・発走前送信 41（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 41／Signed FINAL 41／KRS5000 41／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 24.4%／正式推薦 93.1%／実購入なし
5. Learning：RESULT署名検証 37／学習状態保存 37／前Raceの学習状態を結合した正式Race 41（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 37 | 32.4% | 56.8% | 32.4% | 13.5% | 18.9% | 8.1% | 16.2% | 1.35 |
| 正式推薦 | 37 | 18.9% | 64.9% | 64.9% | 78.4% | 100.0% | 64.9% | 32.4% | 1.51 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中32.4%（無作為9.5%、差+23.0）／P2 平均1.0頭 的中13.5%（無作為9.5%、差+4.0）／P3 平均1.0頭 的中18.9%（無作為9.5%、差+9.5）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中64.9%（無作為28.4%、差+36.5）／P2 平均6.0頭 的中78.4%（無作為56.8%、差+21.6）／P3 平均10.73頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 12.54/40（選択性補正込み）・能力順位 13.1/20（37R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.87/40（選択性補正込み）・能力順位 13.62/20（37R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 2,400円（7.8%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 7R のうち的中赤字 4R／損益分岐の倍率 平均 8.3倍／同じ点数を無作為に選んだ場合の期待PFS 49.6%（同じ37Rの実績 24.4%）／券種別 EXACTA 18点 PFS 0.0%／TRIFECTA 32点 PFS 0.0%／TRIO 193点 PFS 28.0%／WIDE 60点 PFS 31.5%／WIN 3点 PFS 56.7%／荒れ度（発走前・1番人気オッズ）MID 28R PFS 19.8% 的中赤字 3/5／SOLID 7R PFS 50.3% 的中赤字 1/2／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 35R：実績 27.2% − ミラー 31.5% = Δ -4.2pt（95%区間 -32.6〜25.8、最高1R除き -14.0pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（37R）／組だけ的中（三連単は外れ）4R・着順まで的中 12R／的中 17R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 41.5%（同じ37Rの実績 93.1%）／券種別 EXACTA 555点 PFS 112.6%／TRIFECTA 1665点 PFS 86.6%／荒れ度（発走前・1番人気オッズ）MID 28R PFS 84.0% 的中赤字 8/14／SOLID 7R PFS 156.3% 的中赤字 0/3／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 35R：実績 98.5% − ミラー 39.4% = Δ 59.0pt（95%区間 -14.2〜139.2、最高1R除き 35.6pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、37R×3券種）：購入 6／予算で削除 0／予想で除外 42／未生成・券種なし 63／役割馬の行き先 {'PURCHASED': 111}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、37R×3券種）：購入 29／予算で削除 6／予想で除外 40／未生成・券種なし 36／役割馬の行き先 {'PURCHASED': 275, 'BUDGET_COMPRESSED': 122}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 25R、2着が P2 役割 1R）：STATIC 1/12（平均4.08位）／STYLE_COND 1/12（平均4.08位） 救済0・喪失0／MARKET_COND 3/11（平均3.27位） 救済2・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 24R／W外 13R、2着が P2 役割 17R）：STATIC 20/24（平均3.83位）／STYLE_COND 21/24（平均3.96位） 救済1・喪失0／MARKET_COND 21/23（平均2.74位） 救済2・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_W_MISS | P1 | 13 | 78,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 8 | 30,940 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 7 | 42,000 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 37 | 150,940 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
