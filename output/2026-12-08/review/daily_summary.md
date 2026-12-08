# 地方版 2026-12-08 日次総括（途中）（自動・推薦試算・実購入なし）

- 反省済みRace 18／PAPER PFS 56.6%／正式推薦 PFS 75.1%
- 第一失敗：{'PREDICTION_ROLE_W': 6, 'CAPITAL_EFFICIENCY': 7, 'NONE': 3, 'PREDICTION_ROLE_P2': 2}

| 場 | Race | PAPER PFS | 正式 PFS | 第一失敗 |
|---|---|---|---|---|
| FNB | 3 | 11.3 | 1.9 | {'PREDICTION_ROLE_W': 2, 'CAPITAL_EFFICIENCY': 1} |
| KNZ | 3 | 185.9 | 13.6 | {'CAPITAL_EFFICIENCY': 3} |
| MIZ | 9 | 59.8 | 124.5 | {'CAPITAL_EFFICIENCY': 3, 'PREDICTION_ROLE_W': 4, 'NONE': 2} |
| NGY | 3 | 0.0 | 61.4 | {'NONE': 1, 'PREDICTION_ROLE_P2': 2} |

## 日次自律監査

1. 配送：管理 47R／PAPER発走前送信 25／正式試行 25・発走前送信 25（本人の受領操作は不要＝Owner 11/20 方針、記録のみ・失敗に数えない）
2. 計算完走：Full29 25／Signed FINAL 25／KRS5000 25／NO-BET 0／HOLD なし
3. 精度：下表
4. PFS：PAPER 56.6%／正式推薦 75.1%／実購入なし
5. Learning：RESULT署名検証 18／学習状態保存 18／前Raceの学習状態を結合した正式Race 25（Production変更なし）
6. 障害・改善：停止 なし／正式停止 なし／OOS進捗 {'C1-FAV-AXIS-TRIO': '300R到達', 'C2-DANGER-FAV-RANK-A': '300R到達', 'C3-FAV-AS-W-WHEN-DIVERGED': '300R到達', 'C4-LOCAL-CAP-60': '300R到達', 'C5-SMALL-POINTS': '300R到達', 'C6-CHECK10-REVISION': '300R到達', 'C7-KAMETANI-BUY-MATCH': '100R到達', 'C8-ODDS-GAP-FAVORITE': '300R到達', 'C9-BENTER-COMBINATION': '300R到達', 'C10-HARVILLE-DISCOUNT': '300R到達', 'C11-FIXED-2-4-8-VS-AKI-FORM': '300R到達', 'C12-AKI-VS-MARKET-ROUGHNESS': '300R到達', 'C25-AKI-FORM-SAME-POINTS': '300R到達', 'C26-EXT-CONNECTION': '300R到達', 'C13-FORMAL-MIX-P2BOX20': '300R到達', 'C14-FORMAL-P2BOX20-ONLY': '300R到達', 'C15-FORMAL-MIX-WAXIS-TRIO': '300R到達', 'C22-KEEP-MEC-TRIO20': '300R到達', 'C23-THIRD3-BY-PAIR': '300R到達', 'C24-W-PLUS-TOP2POP-SAME-BUDGET': '300R到達', 'C16-W-INDEX-CONSENSUS': '300R到達', 'C17-P2-ZAI-PLACE': '300R到達', 'C18-W-PLUS-FAVORITE': '300R到達', 'C19-W-PLUS-TOP2-POP': '300R到達', 'C20-P2-PLUS-TOP3-POP': '300R到達', 'C21-BVI-L-R2-TERTILE': '300R到達'}

## 精度（回収とは別に測定）

| 系統 | Race | ◎1着率 | 1着が事前3位以内 | W的中 | P2的中 | P3的中 | 1着が買い目頭 | 3連複組合せ含有 | 平均Top3捕捉 |
|---|---|---|---|---|---|---|---|---|---|
| PAPER | 18 | 33.3% | 61.1% | 33.3% | 16.7% | 22.2% | 16.7% | 33.3% | 1.44 |
| 正式推薦 | 18 | 27.8% | 66.7% | 66.7% | 83.3% | 100.0% | 83.3% | 55.6% | 1.72 |
- PAPER 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均1.0頭 的中33.3%（無作為10.1%、差+23.2）／P2 平均1.0頭 的中16.7%（無作為10.1%、差+6.5）／P3 平均1.0頭 的中22.2%（無作為10.1%、差+12.1）
- 正式推薦 役割の頭数と的中（無作為＝頭数÷出走頭数）：W 平均3.0頭 的中66.7%（無作為30.4%、差+36.3）／P2 平均6.0頭 的中83.3%（無作為60.8%、差+22.5）／P3 平均10.22頭 的中100.0%（無作為100.0%、差+0.0）
- PAPER KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 14.11/40（選択性補正込み）・能力順位 13.8/20（18R平均）
- 正式推薦 KMS v1.2 第9・10条の式（参考値、KMX・PFSとは別）：役割捕捉 15.83/40（選択性補正込み）・能力順位 14.61/20（18R平均）
- PAPER 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 1,200円（8.2%）／保護層の資金比率 None（0R）／組だけ的中（三連単は外れ）6R・着順まで的中 0R／的中 7R のうち的中赤字 5R／損益分岐の倍率 平均 8.2倍／同じ点数を無作為に選んだ場合の期待PFS 37.1%（同じ18Rの実績 56.6%）／券種別 EXACTA 8点 PFS 42.5%／TRIFECTA 16点 PFS 0.0%／TRIO 92点 PFS 55.5%／WIDE 30点 PFS 88.7%／WIN 1点 PFS 210.0%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 65.7% 的中赤字 0/1／OPEN 1R PFS 344.4% 的中赤字 0/1／SOLID 9R PFS 19.4% 的中赤字 4/4／UNKNOWN 1R PFS 58.6% 的中赤字 1/1／市場ミラーとの差 17R：実績 56.5% − ミラー 41.9% = Δ 14.6pt（95%区間 -48.0〜87.1、最高1R除き -7.6pt）
- 正式推薦 回収の頑健性（B2・証拠のみ、券面は変えない）：券種をまたぐ同じ組への追加投資 0円（0.0%）／保護層の資金比率 0.0（18R）／組だけ的中（三連単は外れ）4R・着順まで的中 10R／的中 12R のうち的中赤字 8R／損益分岐の倍率 平均 60.0倍／同じ点数を無作為に選んだ場合の期待PFS 34.7%（同じ18Rの実績 75.1%）／券種別 EXACTA 309点 PFS 43.7%／TRIFECTA 771点 PFS 87.7%／荒れ度（発走前・1番人気オッズ）MID 7R PFS 90.1% 的中赤字 3/5／OPEN 1R PFS 450.2% 的中赤字 0/1／SOLID 9R PFS 28.7% 的中赤字 4/5／UNKNOWN 1R PFS 11.8% 的中赤字 1/1／市場ミラーとの差 17R：実績 78.8% − ミラー 136.1% = Δ -57.3pt（95%区間 -234.6〜68.5、最高1R除き -89.0pt）
- PAPER 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 7／予算で削除 0／予想で除外 16／未生成・券種なし 31／役割馬の行き先 {'PURCHASED': 54}
- 正式推薦 実着順の組の行き先（B1・証拠のみ、18R×3券種）：購入 21／予算で削除 3／予想で除外 13／未生成・券種なし 17／役割馬の行き先 {'PURCHASED': 135, 'BUDGET_COMPRESSED': 49}
- PAPER 頭別P2（B3 n92・影の計測、勝ち馬W内 6R／W外 12R、2着が P2 役割 2R）：STATIC 2/6（平均3.0位）／STYLE_COND 1/6（平均3.17位） 救済0・喪失1／MARKET_COND 4/6（平均1.33位） 救済3・喪失1
- 正式推薦 頭別P2（B3 n92・影の計測、勝ち馬W内 12R／W外 6R、2着が P2 役割 10R）：STATIC 11/12（平均3.25位）／STYLE_COND 11/12（平均3.25位） 救済0・喪失0／MARKET_COND 10/11（平均2.27位） 救済1・喪失1

## 改善優先順位（P0→P1→P2、件数・影響額順）

| ID | 区分 | 件数 | 影響額(円) | 証拠の強さ |
|---|---|---|---|---|
| P1:HIT_BUT_LOSS | P1 | 8 | 37,880 | RECURRING |
| P1:ROLE_W_MISS | P1 | 6 | 27,290 | RECURRING |
| P1:ROLE_P2_MISS | P1 | 2 | 12,000 | SINGLE_OR_FEW (過大評価しない) |
| P2:CALIBRATION_BACKLOG | P2 | 18 | 73,880 | RECURRING |

<sub>PROPOSED_ONLY (adoption requires genuine forward OOS + Owner review; no automatic Production change)</sub>
