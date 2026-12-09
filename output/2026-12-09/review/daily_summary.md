# 地方版 2026-12-09 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 14／PAPER PFS 7.6%／正式推薦 PFS 53.9%
- 第一失敗：{'PREDICTION_ROLE_W': 4, 'PREDICTION_ROLE_P2': 5, 'CAPITAL_EFFICIENCY': 3, 'NONE': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| MIZ | 7 | 0.0 | 73.2 | {'PREDICTION_ROLE_W': 2, 'PREDICTION_ROLE_P2': 3, 'CAPITAL_EFFICIENCY': 1, 'NONE': 1} |
| SON | 7 | 16.0 | 34.5 | {'PREDICTION_ROLE_P2': 2, 'NONE': 1, 'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 2} |

## 日次自律監査

1. 配送：管理 48R／PAPER発走前送信 20／正式試行 20・発走前送信 20（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 20／Signed FINAL 20／KRS5000 20／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 7.6%／正式推薦 53.9%／実購入なし
5. Learning：RESULT署名検証 14／学習状態保存 14／前Raceの学習状態を結合した正式Race 20（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 14 | 28.6% | 71.4% | 28.6% | 14.3% | 35.7% | 21.4% | 14.3% | 1.5 |
| 正式推薦 | 14 | 28.6% | 71.4% | 71.4% | 57.1% | 100.0% | 71.4% | 28.6% | 1.43 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中28.6%（無作為9.7%、差+18.9）／P2 平均1.0頭 的中14.3%（無作為9.7%、差+4.6）／P3 平均1.0頭 的中35.7%（無作為9.7%、差+26.0）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中71.4%（無作為29.1%、差+42.3）／P2 平均6.0頭 的中57.1%（無作為58.2%、差-1.1）／P3 平均10.5頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.07/40（選択性補正込み）・能力順位 13.14/20（14R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.97/40（選択性補正込み）・能力順位 12.88/20（14R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,800円（13.7%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）2R・着順まで的中 0R／的中 2R のうち的中赤字 2R／損益分岐の倍率 平均 9.4倍／同じ点数を無作為に選んだ場合の期待PFS 57.2%（同じ14Rの実績 7.6%）／券種別 EXACTA 13点 PFS 0.0%／TRIFECTA 24点 PFS 0.0%／TRIO 74点 PFS 11.1%／WIDE 18点 PFS 0.0%／WIN 2点 PFS 85.0%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 11.9% 的中赤字 2/2／SOLID 1R PFS 0.0% 的中赤字 0/0／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 12R：実績 10.0% − ミラー 33.6% = Δ -23.6pt（95%区間 -55.0〜-1.1、最高1R除き -25.9pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（14R）／組だけ的中（三連単は外れ）2R・着順まで的中 4R／的中 5R のうち的中赤字 3R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 35.8%（同じ14Rの実績 53.9%）／券種別 EXACTA 210点 PFS 39.8%／TRIFECTA 630点 PFS 58.5%／荒れ度（発走前・1番人気オッズ）MID 11R PFS 68.5% 的中赤字 3/5／SOLID 1R PFS 0.0% 的中赤字 0/0／UNKNOWN 2R PFS 0.0% 的中赤字 0/0／市場ミラーとの差 12R：実績 62.8% − ミラー 75.6% = Δ -12.7pt（95%区間 -130.3〜105.7、最高1R除き -55.2pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 2／予算で削除 0／予想で除外 20／未生成・券種なし 20／役割馬の行き先 {'PURCHASED': 42}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、14R×3券種）：購入 9／予算で削除 2／予想で除外 18／未生成・券種なし 13／役割馬の行き先 {'PURCHASED': 106, 'BUDGET_COMPRESSED': 41}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 4R／W外 10R、2着が P2 役割 0R）：STATIC 0/4（平均4.5位）／STYLE_COND 0/4（平均4.25位） 救済0・喪失0／MARKET_COND 1/3（平均3.67位） 救済1・喪失0
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 10R／W外 4R、2着が P2 役割 5R）：STATIC 8/10（平均4.6位）／STYLE_COND 8/10（平均4.6位） 救済0・喪失0／MARKET_COND 8/9（平均2.78位） 救済1・喪失0

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:ROLE_P2_MISS | P1 | 5 | 30,000 | RECURRING |
| P1:ROLE_W_MISS | P1 | 4 | 24,000 | RECURRING |
| P1:HIT_BUT_LOSS | P1 | 3 | 13,190 | RECURRING |
| P2:CALIBRATION_BACKLOG | P2 | 14 | 67,190 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
